# -*- coding: utf-8 -*-
"""Loon [Remote Rule] (.list) 导出与语法门禁测试。"""
import build_loon
import lint_artifacts
import providers
from core.models import RuleSet


def test_to_loon_lines_all_supported_types():
    rs = RuleSet(
        name="geosite-ai",
        category="geosite",
        domains={"api.openai.com", "openai.com"},
        domain_suffixes={"openai.com", ".anthropic.com"},
        domain_keywords={"chatgpt"},
        domain_wildcards={"*.cdn.example.com", "api?.example.org"},
        domain_regexes={r"^ad\d+\.example\.com$"},
        ip_cidrs={"1.1.1.1/32", "2001:db8::/32"},
        process_names={"curl", "My,App"},
    )
    lines = rs.to_loon_lines(no_resolve=True)
    assert lines == [
        "DOMAIN,api.openai.com",
        "DOMAIN-SUFFIX,anthropic.com",
        "DOMAIN-SUFFIX,openai.com",
        "DOMAIN-KEYWORD,chatgpt",
        "DOMAIN-WILDCARD,*.cdn.example.com",
        "DOMAIN-WILDCARD,api?.example.org",
        "IP-CIDR,1.1.1.1/32,no-resolve",
        "IP-CIDR6,2001:db8::/32,no-resolve",
        'PROCESS-NAME,"My,App"',
        "PROCESS-NAME,curl",
    ]


def test_build_loon_no_resolve_policy_and_skip_fakeip(tmp_path):
    rules = {
        "geoip-cn": RuleSet(
            name="geoip-cn", category="geoip",
            ip_cidrs={"1.0.1.0/24", "240e::/20"},
        ),
        "geoip-ai": RuleSet(
            name="geoip-ai", category="geoip",
            ip_cidrs={"104.18.0.0/16", "2606:4700::/32"},
        ),
        "geosite-fakeip-filter": RuleSet(
            name="geosite-fakeip-filter", category="geosite",
            domain_suffixes={"lan"},
        ),
        "geosite-regex-only": RuleSet(
            name="geosite-regex-only", category="geosite",
            domain_regexes={r"^foo\d+\.bar$"},
        ),
    }
    build_loon.build_loon_rules(rules, output_dir=str(tmp_path))

    # geoip-cn 不带 no-resolve
    cn_lines = (tmp_path / "geoip" / "geoip-cn.list").read_text(encoding="utf-8").splitlines()
    assert cn_lines == ["IP-CIDR,1.0.1.0/24", "IP-CIDR6,240e::/20"]

    # 其余 geoip 带 no-resolve
    ai_lines = (tmp_path / "geoip" / "geoip-ai.list").read_text(encoding="utf-8").splitlines()
    assert ai_lines == ["IP-CIDR,104.18.0.0/16,no-resolve", "IP-CIDR6,2606:4700::/32,no-resolve"]

    # fakeip-filter 与纯正则集合跳过
    assert not (tmp_path / "geosite" / "geosite-fakeip-filter.list").exists()
    assert not (tmp_path / "geosite" / "geosite-regex-only.list").exists()


def test_lint_artifacts_loon_grammar(tmp_path):
    for br in providers.TARGET_BRANCHES:
        (tmp_path / br).mkdir()
    good = tmp_path / "loon" / "geosite"
    good.mkdir(parents=True)
    good_ip = tmp_path / "loon" / "geoip"
    good_ip.mkdir(parents=True)
    (good_ip / "geoip-ai.list").write_text(
        "IP-CIDR,1.2.3.0/24,no-resolve\nIP-CIDR6,2001:db8::/32,no-resolve\n",
        encoding="utf-8",
    )
    (good / "geosite-ok.list").write_text(
        "\n".join([
            "DOMAIN,api.example.com",
            "DOMAIN-SUFFIX,example.org",
            "DOMAIN-KEYWORD,openai",
            "DOMAIN-WILDCARD,*.cdn.example.com",
            "IP-CIDR,1.2.3.0/24,no-resolve",
            "IP-CIDR6,2001:db8::/32",
            "PROCESS-NAME,curl",
        ]) + "\n",
        encoding="utf-8",
    )
    assert lint_artifacts.lint(str(tmp_path)) == []

    # 非法规则必须被拦截 (DOMAIN-REGEX / IPv6 用 IP-CIDR / 带策略列)
    (good / "geosite-bad.list").write_text(
        "\n".join([
            "DOMAIN-REGEX,^ad\\.example\\.com$",
            "IP-CIDR,2001:db8::/32,no-resolve",
            "DOMAIN-SUFFIX,example.com,PROXY",
        ]) + "\n",
        encoding="utf-8",
    )
    issues = lint_artifacts.lint(str(tmp_path))
    assert len(issues) == 3
