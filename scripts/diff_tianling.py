#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
全量 0-Diff 验证工具: 将本地生成的 sing-box 规则 (GeoSite + GeoIP) 与天灵上游逐条语义比对。
"""

import argparse
import ipaddress
import json
import os
import sys
import urllib.request

_SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import utils
from core.cleaner import domain_ancestors
from core.loaders.geo import TIANLING_GEOIPS, TIANLING_GEOSITES
from core.patcher import load_patch_file

CACHE_DIR = os.path.join(os.path.expanduser("~"), ".cache", "wuiiled_setup", "tianling_diff")
GEOSITE_FIELDS = ("domain", "domain_suffix", "domain_keyword", "domain_regex")
GEOIP_FIELDS = ("ip_cidr",)
UPSTREAM_SOURCE_REPOS = {
    "sing-geosite": "Loyalsoldier/v2ray-rules-dat",
    "sing-geoip": "Loyalsoldier/geoip",
}


def _fetch_latest_release_tag(repo: str) -> str:
    """查询 GitHub 仓库最新 Release tag; 失败返回空串 (不影响原有严格校验)。"""
    headers = {"User-Agent": "Wuiiled-Diff/1.0", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}/releases/latest", headers=headers
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            return str(json.loads(resp.read().decode("utf-8")).get("tag_name") or "").strip()
    except Exception:
        return ""


def _is_tianling_lagging(tianling_repo: str) -> tuple:
    """检查天灵仓库最新 tag 是否滞后于对应的 Loyalsoldier 源头仓库。"""
    source_repo = UPSTREAM_SOURCE_REPOS.get(tianling_repo)
    if not source_repo:
        return False, "", ""
    loyal_tag = _fetch_latest_release_tag(source_repo)
    tl_tag = _fetch_latest_release_tag(f"1715173329/{tianling_repo}")
    return bool(loyal_tag and tl_tag and tl_tag < loyal_tag), loyal_tag, tl_tag


def fetch_upstream_srs(repo: str, tag: str, no_cache: bool = False) -> str:
    """拉取天灵官方上游最新 srs; 失败/离线时降级复用已有缓存保底。"""
    os.makedirs(CACHE_DIR, exist_ok=True)
    cache_file = os.path.join(CACHE_DIR, f"{repo}_{tag}.srs")
    url = f"https://raw.githubusercontent.com/1715173329/{repo}/rule-set/{tag}.srs"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Wuiiled-Diff/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
        with open(cache_file, "wb") as f:
            f.write(data)
        return cache_file
    except Exception as e:
        bypass = no_cache or os.environ.get("WUIILED_NO_CACHE") == "1"
        if not bypass and os.path.exists(cache_file) and os.path.getsize(cache_file) > 0:
            print(f"  ⚠️ 下载上游 {repo}/{tag}.srs 失败 ({e})，降级复用已有缓存")
            return cache_file
        print(f"  ⚠️ 下载上游 {repo}/{tag}.srs 失败: {e}")
        return ""


def load_rule_fields(srs_path: str = "", json_path: str = "", fields=GEOSITE_FIELDS) -> dict:
    """读取规则字段: 优先给反编译好的 json, 否则用 sing-box 反编译 srs。"""
    work_dir = utils.get_work_dir()
    if not json_path:
        json_path = os.path.join(work_dir, f"diff_{os.path.basename(srs_path)}.json")
        utils.decompile_srs(srs_path, json_path)
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    out = {}
    for r in data.get("rules", []):
        for key in fields:
            v = r.get(key)
            if isinstance(v, str):
                v = [v]
            if v:
                if key == "ip_cidr":
                    out.setdefault(key, set()).update(
                        str(ipaddress.ip_network(x.strip(), strict=False)) for x in v
                    )
                else:
                    out.setdefault(key, set()).update(x.lower() for x in v)
    return out


def _active_patch_rules(local_name: str) -> tuple:
    entries = set()
    suffixes = set()
    for kind, rtype, value, _raw in load_patch_file(local_name):
        if kind == "rule":
            norm = utils._idna_domain(value.lower().lstrip("."))
            entries.add(norm)
            if rtype == "domain_suffix":
                suffixes.add(norm)
    return entries, suffixes


def _is_covered_by_patch_suffixes(item: str, patches: set) -> bool:
    clean = item.lstrip(".")
    return any(anc in patches for anc in domain_ancestors(clean))


def _is_minor_upstream_drift(
    up_fields: dict,
    missing_diffs: list,
    max_ratio: float = 0.01,
    max_count: int = 20,
) -> bool:
    """判断缺失差异是否属于上游发布时间差导致的极小漂移 (<=1% 且 <=20 条)。"""
    if not missing_diffs or max_ratio <= 0 or max_count <= 0:
        return False
    for key, _kind, items in missing_diffs:
        up_total = len(up_fields.get(key, set()))
        if up_total == 0 or len(items) > max_count or (len(items) / up_total) > max_ratio:
            return False
    return True


def _compare_group(
    repo: str,
    mapping: dict,
    local_dir: str,
    fields: tuple,
    args,
    total_pairs: int,
    skipped_pairs: int,
    diff_pairs: list,
    extra_only_pairs: list,
):
    is_lagging, loyal_tag, tl_tag = (
        (False, "", "") if args.strict_extra else _is_tianling_lagging(repo)
    )
    if is_lagging:
        print(
            f"  ⚠️  [{repo}] 天灵上游版本滞后 (Loyalsoldier={loyal_tag} > "
            f"1715173329/{repo}={tl_tag}), 本组差异降级为告警不拦截"
        )

    for upstream_tag, local_name in sorted(mapping.items()):
        local_srs = os.path.join(local_dir, f"{local_name}.srs")
        if not os.path.exists(local_srs):
            print(f"  ⏭️  {local_name:<28} 本地未构建, 跳过")
            continue
        up_srs = fetch_upstream_srs(repo, upstream_tag, no_cache=args.no_cache)
        if not up_srs:
            print(f"  ⚠️  {local_name:<28} 上游 srs 下载失败, 本轮跳过")
            skipped_pairs += 1
            continue
        total_pairs += 1

        up_fields = load_rule_fields(srs_path=up_srs, fields=fields)
        loc_fields = load_rule_fields(srs_path=local_srs, fields=fields)
        patches, patch_suffixes = _active_patch_rules(local_name)

        set_diffs = []
        for key in fields:
            up_set = up_fields.get(key, set())
            loc_set = loc_fields.get(key, set())
            missing = up_set - loc_set
            if missing and patch_suffixes and key in ("domain", "domain_suffix"):
                missing = {m for m in missing if not _is_covered_by_patch_suffixes(m, patch_suffixes)}
            extra = loc_set - up_set
            if patches:
                extra = {e for e in extra if e.lstrip(".") not in patches}
            if missing:
                set_diffs.append((key, "missing", sorted(missing)))
            if extra:
                set_diffs.append((key, "extra", sorted(extra)))

        missing_diffs = [d for d in set_diffs if d[1] == "missing"]
        extra_only = [d for d in set_diffs if d[1] != "missing"]
        is_minor_drift = (
            bool(missing_diffs)
            and not args.strict_extra
            and _is_minor_upstream_drift(
                up_fields, missing_diffs, args.max_drift_ratio, args.max_drift_count
            )
        )
        if is_lagging and set_diffs:
            extra_only_pairs.append((local_name, set_diffs))
            detail = "; ".join(f"{k} {kind} {len(items)} 条 如{items[:3]}" for k, kind, items in set_diffs)
            print(f"  ⚠️  {local_name:<28} 上游版本滞后 ({tl_tag} < {loyal_tag}, 不拦截): {detail}")
        elif is_minor_drift:
            extra_only_pairs.append((local_name, set_diffs))
            detail = "; ".join(f"{k} {kind} {len(items)} 条 如{items[:3]}" for k, kind, items in set_diffs)
            print(f"  ⚠️  {local_name:<28} 轻微上游发布漂移 (<=1%, 不拦截): {detail}")
        elif missing_diffs or (extra_only and args.strict_extra):
            fatal = missing_diffs + extra_only
            diff_pairs.append((local_name, fatal))
            detail = "; ".join(f"{k} {kind} {len(items)} 条 如{items[:3]}" for k, kind, items in fatal)
            print(f"  ❌ {local_name:<28} {detail}")
        elif extra_only:
            extra_only_pairs.append((local_name, extra_only))
            detail = "; ".join(f"{k} {kind} {len(items)} 条 如{items[:3]}" for k, kind, items in extra_only)
            print(f"  ⚠️  {local_name:<28} 仅额外 (上游发布滞后, 不拦截): {detail}")
        else:
            print(f"  ✅ {local_name:<28} 0-Diff")

    return total_pairs, skipped_pairs


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="output/singbox")
    parser.add_argument("--fail-on-diff", action="store_true")
    parser.add_argument("--strict-extra", action="store_true")
    parser.add_argument("--no-cache", action="store_true")
    parser.add_argument("--max-drift-ratio", type=float, default=0.01)
    parser.add_argument("--max-drift-count", type=int, default=20)
    args = parser.parse_args()

    geosite_dir = os.path.join(args.output, "geosite")
    geoip_dir = os.path.join(args.output, "geoip")
    if not os.path.isdir(geosite_dir):
        print(f"❌ 本地产物目录不存在: {geosite_dir} (请先构建)")
        return 1

    total_pairs = 0
    skipped_pairs = 0
    diff_pairs = []
    extra_only_pairs = []

    total_pairs, skipped_pairs = _compare_group(
        "sing-geosite", TIANLING_GEOSITES, geosite_dir, GEOSITE_FIELDS,
        args, total_pairs, skipped_pairs, diff_pairs, extra_only_pairs,
    )
    if os.path.isdir(geoip_dir):
        total_pairs, skipped_pairs = _compare_group(
            "sing-geoip", TIANLING_GEOIPS, geoip_dir, GEOIP_FIELDS,
            args, total_pairs, skipped_pairs, diff_pairs, extra_only_pairs,
        )

    print(
        f"\n📊 比对完成: {total_pairs} 个集合, 0-Diff: {total_pairs - len(diff_pairs)}, "
        f"缺失差异: {len(diff_pairs)}, 仅额外(上游滞后): {len(extra_only_pairs)}, 跳过(上游下载失败): {skipped_pairs}"
    )
    if total_pairs == 0 and args.fail_on_diff:
        print("❌ 0-Diff 比对失败: 未成功比对任何规则集")
        return 1
    if diff_pairs and args.fail_on_diff:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
