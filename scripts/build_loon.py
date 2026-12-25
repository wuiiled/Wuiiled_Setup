# -*- coding: utf-8 -*-
"""
Loon [Remote Rule] (.list) Exporter.
Exports canonical RuleSet IR to Loon .list format (DOMAIN / DOMAIN-SUFFIX /
DOMAIN-KEYWORD / DOMAIN-WILDCARD / IP-CIDR / IP-CIDR6 / PROCESS-NAME).
"""

import os
from typing import Dict, Optional

from core.models import RuleSet

# Fake-IP filter is Mihomo/sing-box specific and not applicable to Loon [Remote Rule].
SKIP_RULESETS = frozenset({"geosite-fakeip-filter"})

# geoip-cn omits `,no-resolve` so it can serve as a DNS-resolved CN fallback rule;
# all other geoip / service IP sets keep `,no-resolve` to prevent DNS leaks.
NO_RESOLVE_EXEMPT = frozenset({"geoip-cn"})


def build_loon_rules(rules: Dict[str, RuleSet], output_dir: str = "output/loon") -> None:
    """Export all applicable RuleSets to Loon .list format."""
    geosite_out = os.path.join(output_dir, "geosite")
    geoip_out = os.path.join(output_dir, "geoip")
    os.makedirs(geosite_out, exist_ok=True)
    os.makedirs(geoip_out, exist_ok=True)

    print(f"\n📦 [Loon] 正在构建所有规则集并输出至 {output_dir}...")

    for name, rs in rules.items():
        if name in SKIP_RULESETS:
            continue
        if rs.total_count == 0:
            print(f"  ⚠️ [Loon] {name:<26} | 空集合, 跳过导出")
            continue

        no_resolve = name not in NO_RESOLVE_EXEMPT
        lines = rs.to_loon_lines(no_resolve=no_resolve)
        if rs.domain_regexes:
            print(f"  [Loon] {name:<26} | 剥离 {len(rs.domain_regexes)} 条 domain_regex 规则 (Loon 不支持 DOMAIN-REGEX)")
        if not lines:
            print(f"  ⚠️ [Loon] {name:<26} | 剥离后无剩余条目, 跳过导出")
            continue

        sub_dir = geoip_out if rs.is_geoip else geosite_out
        out_path = os.path.join(sub_dir, f"{name}.list")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    print("✅ [Loon] 全部规则集构建完成！")


def run_all(rules: Optional[Dict[str, RuleSet]] = None) -> None:
    if rules is None:
        from core.manager import load_all_rules
        rules = load_all_rules()
    build_loon_rules(rules)


if __name__ == "__main__":
    run_all()
