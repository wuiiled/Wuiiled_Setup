# -*- coding: utf-8 -*-
"""
Local patch manager for Tianling rulesets.
Reads per-ruleset patch files from rules/patches/ and applies them after upstream fetch.
Patch files are READ-ONLY during the build: entries that upstream already includes are
skipped at runtime and reported in the log (上游已收录), never rewritten on disk.

补丁文件格式 (rules/patches/<规则集名>.txt):
  纯文本        -> domain_suffix (如 example.com)
  full:         -> domain       (如 full:www.example.com)
  keyword:      -> domain_keyword
  regexp:       -> domain_regex
  include:dat:<分类码>      合并 dat 解析出的其他分类 (如 include:dat:category-ai-!cn)
                            属性视图同样可用 (如 include:dat:category-game-platforms-download@cn)
  exclude:dat:<分类码>      从当前集合差集移除该 dat 分类 (配合 include 实现
                            "合并全量再剔除属性子集", 如 platforms-download 剔除 @cn 中国区)
  exclude:url:<URL>         下载外部列表并从当前集合差集移除
  exclude:local:<相对路径>  读取本地文件并从当前集合差集移除
  exclude:<域名>            按后缀层级剔除该域名及其全部子域 (domains 与 domain_suffixes)
  exclude:full:<域名>       仅从 domains 精确剔除该主机名
  include:url:<URL>         下载外部列表并清洗后合并
  include:local:<相对路径>  合并本地文件 (相对仓库根)
  以 # 开头为注释

执行顺序: 先执行所有普通规则与 include 构建正集，最后统一执行所有 exclude 做集合减法。
差集语义: 负集中的 domain_suffix e 会从正集的 domains 与 domain_suffixes 中同时移除
等于 e 或以 .e 结尾的条目；负集中的 domain e 仅精确移除正集 domains 中的 e。
include 合并的清洗规则 (与 04699e9 版本 gen_cn 语义一致):
  裸域名 -> domain_suffix; '+.'/'.' 前缀 -> domain_suffix;
  'domain-suffix,'/'domain,' -> 原语义 (suffix/domain); 'full:' -> domain;
  'keyword:'/'regexp:' -> 对应类型; 空行/#注释/含 skk.moe 水印的行跳过。
include/exclude 属于"整表操作", 上游随其自行更新; 解析失败 (下载失败/分类不存在/
include 合并 0 条 / exclude 目标不存在) 会在 apply_patches 的调用方处中止构建,
防止规则集静默缩水。exclude 移除 0 条视为合法 (目标子集本就不在集合中)。
"""

import os
import re
from typing import Dict, List, Optional, Tuple
from core.cleaner import clean_mihomo_domain_line, domain_ancestors
from core.fetcher import fetch_text_cached, read_local_file
from core.models import RuleSet


PATCH_DIR = "rules/patches"

_INCLUDE_RE = re.compile(r"^(include|exclude):(dat|url|local):(\S+)\s*$")


def _clean_list_line(line: str) -> Optional[Tuple[str, str]]:
    """
    清洗外部列表的一行, 返回 (rule_type, value); 无法识别/应跳过返回 None。
    """
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    if "skk.moe" in line.lower():
        return None
    line = line.split("#")[0].strip()
    if not line:
        return None

    lower = line.lower()
    if lower.startswith("full:"):
        return "domain", line[5:]
    if lower.startswith("keyword:"):
        return "domain_keyword", line[8:]
    if lower.startswith("regexp:"):
        return "domain_regex", line[7:]
    if lower.startswith("domain-suffix,") or lower.startswith("domain,"):
        cleaned = clean_mihomo_domain_line(line)
        if cleaned:
            if cleaned.startswith("+."):
                return "domain_suffix", cleaned[2:].lstrip(".")
            return "domain", cleaned
        return None
    if "," in line:
        # 其它带逗号前缀的规则行 (IP-CIDR / PROCESS-NAME 等) 不适用于域名集合
        return None
    if line.lower().startswith("include:"):
        return None
    return "domain_suffix", line.lstrip("+.").lstrip(".").rstrip(".").lower()


def _parse_patch_line(line: str):
    """
    Parse one patch line.
    返回 ('rule', rule_type, value) / ('include', kind, target) /
          ('exclude', kind, target) / (None, None, None)。
    11-17 审计加固: 默认域名行剥行内注释并接受 `+.` 前缀(此前 `+.foo.com`
    会带着字面 `+` 入库、`foo.com # 注释` 会带着注释入库, 均由 lint 拦截
    构建失败); regexp:/keyword:/full: 值保持原样(可能合法含 #)。
    """
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return None, None, None

    if stripped.startswith(("include:", "exclude:")):
        directive = re.sub(r"\s+#.*$", "", stripped).strip()
        m = _INCLUDE_RE.match(directive)
        if m:
            return m.group(1), m.group(2), m.group(3)
        if directive.startswith("exclude:"):
            body = directive[8:].strip()
            if not body:
                return None, None, None
            if body.lower().startswith("full:"):
                val = body[5:].strip().rstrip(".").lower()
                return ("exclude", "domain", val) if val else (None, None, None)
            if ":" in body:
                return "exclude", "invalid", body
            val = body[2:] if body.startswith("+.") else body
            val = val.lstrip(".").rstrip(".").lower()
            return ("exclude", "suffix", val) if val else (None, None, None)

    if stripped.startswith("full:"):
        return "rule", "domain", stripped[5:]
    if stripped.startswith("keyword:"):
        return "rule", "domain_keyword", stripped[8:]
    if stripped.startswith("regexp:"):
        return "rule", "domain_regex", stripped[7:]

    # 默认: domain_suffix (剥行内注释; `+.`/`.` 前缀归一为裸值)
    stripped = stripped.split("#", 1)[0].strip()
    if not stripped:
        return None, None, None
    if stripped.startswith("+."):
        return "rule", "domain_suffix", stripped[2:]
    return "rule", "domain_suffix", stripped.lstrip(".")


def load_patch_file(ruleset_name: str) -> List[tuple]:
    """
    Load a patch file for a ruleset.
    返回 ('rule', rule_type, value, raw_line) 与 ('include', kind, target, raw_line) 列表。
    """
    path = os.path.join(PATCH_DIR, f"{ruleset_name}.txt")
    if not os.path.exists(path):
        return []

    results = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            kind, a, b = _parse_patch_line(raw)
            if kind == "rule" and a and b:
                results.append(("rule", a, b, raw.rstrip("\n")))
            elif kind in ("include", "exclude") and b:
                results.append((kind, a, b, raw.rstrip("\n")))
    return results


def has_patch_includes(ruleset_name: str) -> bool:
    """补丁文件中是否含有 include 指令 (用于 0-Diff 测试的期望值判定)。"""
    return any(kind == "include" for kind, *_ in load_patch_file(ruleset_name))


def get_active_patch_count(ruleset_name: str) -> int:
    """统计补丁文件中的普通规则行数 (不含 include, 与 0-Diff 测试期望一致)。"""
    return sum(1 for kind, *_ in load_patch_file(ruleset_name) if kind == "rule")


def _add_to_ruleset(rs: RuleSet, rtype: str, value: str) -> None:
    """Add a rule to a RuleSet."""
    value = value.strip()
    if rtype == "domain":
        rs.domains.add(value)
    elif rtype == "domain_suffix":
        rs.domain_suffixes.add(value.lstrip("."))
    elif rtype == "domain_keyword":
        rs.domain_keywords.add(value)
    elif rtype == "domain_regex":
        rs.domain_regexes.add(value)


def _merge_ruleset(src: RuleSet, dst: RuleSet) -> None:
    dst.domains |= src.domains
    dst.domain_suffixes |= src.domain_suffixes
    dst.domain_keywords |= src.domain_keywords
    dst.domain_regexes |= src.domain_regexes


def _subtract_ruleset(rs: RuleSet, neg: RuleSet) -> int:
    """从 rs 中差集移除 neg（后缀按层级覆盖 domains 与 domain_suffixes，精确域仅匹配 domains）。"""
    before = rs.total_count
    neg_suf = {s.lstrip(".").lower() for s in neg.domain_suffixes if s.lstrip(".")}
    neg_dom = {d.lower() for d in neg.domains}
    neg_kw = {k.lower() for k in neg.domain_keywords}

    def _covered_by_suf(val: str) -> bool:
        if not neg_suf:
            return False
        low = val.lstrip(".").lower()
        return any(anc in neg_suf for anc in domain_ancestors(low))

    if neg_dom or neg_suf:
        rs.domains = {
            d for d in rs.domains
            if d.lower() not in neg_dom and not _covered_by_suf(d)
        }
    if neg_suf:
        rs.domain_suffixes = {
            s for s in rs.domain_suffixes
            if not _covered_by_suf(s)
        }
    if neg_kw:
        rs.domain_keywords = {
            k for k in rs.domain_keywords
            if k.lower() not in neg_kw
        }
    if neg.domain_regexes:
        rs.domain_regexes -= neg.domain_regexes
    return before - rs.total_count


def _resolve_include(
    kind: str,
    target: str,
    dat_map: Optional[Dict[str, RuleSet]],
    op: str = "include",
) -> Optional[RuleSet]:
    """解析 include/exclude 指令的外部来源, 返回 RuleSet (或 None)。"""
    if kind == "dat":
        if dat_map is None:
            print(f"    ⚠️ {op}:dat:{target} 被跳过 (当前上下文无 dat 源)")
            return None
        rs = dat_map.get(target.lower())
        if rs is None:
            print(f"    ⚠️ {op}:dat:{target} 被跳过 (dat 中不存在该分类)")
        return rs
    if kind == "url":
        try:
            content = fetch_text_cached(target)
        except RuntimeError as e:
            # 拉取失败且无"上一次完整拉取"缓存: 返回 None 由 -1 守卫聚合报错中止构建
            print(f"    ❌ {op}:url 拉取失败: {e}")
            return None
        if not content:
            print(f"    ⚠️ {op}:url 内容为空, 已跳过: {target}")
            return None
        rs = RuleSet(name=f"{op}:{target}", category="geosite")
        for line in content.splitlines():
            parsed = _clean_list_line(line)
            if parsed:
                _add_to_ruleset(rs, parsed[0], parsed[1])
        return rs
    if kind == "local":
        content = read_local_file(target)
        if not content:
            print(f"    ⚠️ {op}:local 文件不存在或为空, 已跳过: {target}")
            return None
        rs = RuleSet(name=f"{op}:{target}", category="geosite")
        for line in content.splitlines():
            parsed = _clean_list_line(line)
            if parsed:
                _add_to_ruleset(rs, parsed[0], parsed[1])
        return rs
    print(f"    ⚠️ 未知 {op} 类型 '{kind}', 已跳过: {target}")
    return None


def apply_patches(rs: RuleSet, dat_map: Optional[Dict[str, RuleSet]] = None):
    """
    Apply local patches to a ruleset.
    Returns (ruleset, active_patch_count, upstream_included_domains, include_stats).
    include_stats: [(kind, target, merged_count), ...]
    """
    entries = load_patch_file(rs.name)
    if not entries:
        return rs, 0, [], []

    active = 0
    upstream_included = []
    include_stats = []
    pending_excludes: List[Tuple[str, str]] = []

    dom_low = {d.lower() for d in rs.domains}
    suf_low = {s.lstrip(".").lower() for s in rs.domain_suffixes}
    kw_low = {k.lower() for k in rs.domain_keywords}

    # 第一阶段: 统一执行所有普通规则与 include 构建正集
    for kind, a, b, _raw in entries:
        if kind == "rule":
            rtype, value = a, b.strip()
            low_val = value.lower()
            is_dup = (
                (rtype == "domain" and low_val in dom_low)
                or (rtype == "domain_suffix" and low_val.lstrip(".") in suf_low)
                or (rtype == "domain_keyword" and low_val in kw_low)
                or (rtype == "domain_regex" and value in rs.domain_regexes)
            )
            if is_dup:
                upstream_included.append(value)
                continue
            _add_to_ruleset(rs, rtype, value)
            if rtype == "domain":
                dom_low.add(low_val)
            elif rtype == "domain_suffix":
                suf_low.add(low_val.lstrip("."))
            elif rtype == "domain_keyword":
                kw_low.add(low_val)
            active += 1
        elif kind == "include":
            src = _resolve_include(a, b, dat_map, op="include")
            if src is None or src.total_count == 0:
                include_stats.append((a, b, -1))
                continue
            before = rs.total_count
            _merge_ruleset(src, rs)
            dom_low.update(d.lower() for d in src.domains)
            suf_low.update(s.lstrip(".").lower() for s in src.domain_suffixes)
            kw_low.update(k.lower() for k in src.domain_keywords)
            include_stats.append((a, b, rs.total_count - before))
        elif kind == "exclude":
            pending_excludes.append((a, b))

    # 第二阶段: 统一执行所有 exclude 做集合减法 (目标不存在/拉取失败计 -1 中止构建, 移除 0 条合法)
    for a, b in pending_excludes:
        if a == "invalid":
            print(f"    ⚠️ exclude:{b} 语法不受支持, 已计为失败")
            include_stats.append(("exclude", b, -1))
            continue
        if a == "suffix":
            neg = RuleSet(name=f"exclude:{b}", category="geosite", domain_suffixes={b})
            include_stats.append(("exclude", b, _subtract_ruleset(rs, neg)))
            continue
        if a == "domain":
            neg = RuleSet(name=f"exclude:full:{b}", category="geosite", domains={b})
            include_stats.append(("exclude:full", b, _subtract_ruleset(rs, neg)))
            continue
        src = _resolve_include(a, b, dat_map, op="exclude")
        if src is None or (a in ("url", "local") and src.total_count == 0):
            include_stats.append((f"exclude:{a}", b, -1))
            continue
        include_stats.append((f"exclude:{a}", b, _subtract_ruleset(rs, src)))

    return rs, active, upstream_included, include_stats
