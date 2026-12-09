# -*- coding: utf-8 -*-
"""Patcher exclude 指令 (dat / url / local / 裸域名 / full) 与 geosite-cn-core 配方单测。"""
import core.patcher as patcher
from core.models import RuleSet


def _mk(name, domains=(), suffixes=(), keywords=(), regexes=()):
    return RuleSet(
        name=name,
        category="geosite",
        domains=set(domains),
        domain_suffixes=set(suffixes),
        domain_keywords=set(keywords),
        domain_regexes=set(regexes),
    )


def test_parse_exclude_variants():
    assert patcher._parse_patch_line("exclude:dat:tencent@!cn") == ("exclude", "dat", "tencent@!cn")
    assert patcher._parse_patch_line("exclude:dat:tencent@!cn # 注释") == ("exclude", "dat", "tencent@!cn")
    assert patcher._parse_patch_line("exclude:url:https://example.com/a.txt") == (
        "exclude", "url", "https://example.com/a.txt"
    )
    assert patcher._parse_patch_line("exclude:local:rules/a.txt") == ("exclude", "local", "rules/a.txt")
    assert patcher._parse_patch_line("exclude:aliyuncs.com") == ("exclude", "suffix", "aliyuncs.com")
    assert patcher._parse_patch_line("exclude:+.MyQCloud.com. # 注释") == ("exclude", "suffix", "myqcloud.com")
    assert patcher._parse_patch_line("exclude:full:API.Example.com") == ("exclude", "domain", "api.example.com")
    # 拼写错误的未知前缀必须标记 invalid (fail-closed), 绝不静默当成裸域名
    assert patcher._parse_patch_line("exclude:datt:foo") == ("exclude", "invalid", "datt:foo")


def test_two_phase_execution_and_hierarchical_suffix_exclude(monkeypatch, tmp_path):
    patch_file = tmp_path / "geosite-demo.txt"
    # 故意把 exclude 写在 include 之前, 验证两阶段执行 (先构正集, 后统一减法)
    patch_file.write_text(
        "\n".join([
            "exclude:aliyuncs.com",
            "exclude:full:exact.example.com",
            "exclude:dat:brand@!cn",
            "include:dat:brand",
            "12306.cn",
        ]),
        encoding="utf-8",
    )
    monkeypatch.setattr(patcher, "PATCH_DIR", str(tmp_path))

    dat_map = {
        "brand": _mk(
            "brand",
            domains={"exact.example.com", "keep.example.com", "sub.aliyuncs.com", "intl.brand.com"},
            suffixes={
                "brand.cn",
                "aliyuncs.com",
                "cn-hangzhou.aliyuncs.com",
                "myaliyuncs.com",  # 边界: 不应被 aliyuncs.com 误伤
                "intl.brand.org",
                "sub.intl.brand.org",
            },
        ),
        "brand@!cn": _mk(
            "brand@!cn",
            domains={"intl.brand.com"},
            suffixes={"intl.brand.org"},
        ),
    }

    rs = _mk("geosite-demo")
    rs, active, _up, stats = patcher.apply_patches(rs, dat_map=dat_map)

    assert active == 1
    assert "12306.cn" in rs.domain_suffixes
    assert "brand.cn" in rs.domain_suffixes
    assert "myaliyuncs.com" in rs.domain_suffixes
    assert "keep.example.com" in rs.domains

    # 层级后缀剔除 + 精确域剔除 + dat 差集剔除均生效
    assert "aliyuncs.com" not in rs.domain_suffixes
    assert "cn-hangzhou.aliyuncs.com" not in rs.domain_suffixes
    assert "sub.aliyuncs.com" not in rs.domains
    assert "exact.example.com" not in rs.domains
    assert "intl.brand.com" not in rs.domains
    assert "intl.brand.org" not in rs.domain_suffixes
    assert "sub.intl.brand.org" not in rs.domain_suffixes

    stat_map = {(k, t): n for k, t, n in stats}
    assert stat_map[("exclude", "aliyuncs.com")] == 3
    assert stat_map[("exclude:full", "exact.example.com")] == 1
    assert stat_map[("exclude:dat", "brand@!cn")] == 3


def test_exclude_url_and_local_and_fail_closed(monkeypatch, tmp_path):
    local_neg = tmp_path / "neg.txt"
    local_neg.write_text("bad-local.com\nDOMAIN,exact-bad.com\n", encoding="utf-8")

    patch_file = tmp_path / "geosite-u.txt"
    patch_file.write_text(
        "\n".join([
            "keep.cn",
            "bad-local.com",
            "sub.bad-local.com",
            "full:exact-bad.com",
            "cdn.apple-test.com",
            "exclude:local:neg.txt",
            "exclude:url:https://mock.test/cdn.txt",
        ]),
        encoding="utf-8",
    )
    monkeypatch.setattr(patcher, "PATCH_DIR", str(tmp_path))
    monkeypatch.setattr(patcher, "read_local_file", lambda p: local_neg.read_text(encoding="utf-8") if p == "neg.txt" else "")
    monkeypatch.setattr(patcher, "fetch_text_cached", lambda url: "DOMAIN-SUFFIX,apple-test.com\n")

    rs = _mk("geosite-u")
    rs, _active, _up, stats = patcher.apply_patches(rs, dat_map={})
    assert rs.domain_suffixes == {"keep.cn"}
    assert rs.domains == set()
    assert all(n >= 0 for _k, _t, n in stats)

    # url 拉取失败 -> 计 -1 (fail-closed)
    def _boom(_url):
        raise RuntimeError("network down")

    monkeypatch.setattr(patcher, "fetch_text_cached", _boom)
    rs2, _a, _u, stats2 = patcher.apply_patches(_mk("geosite-u"), dat_map={})
    assert any(k == "exclude:url" and n == -1 for k, _t, n in stats2)


def test_exclude_invalid_directive_fails_closed(monkeypatch, tmp_path):
    (tmp_path / "geosite-bad.txt").write_text("example.com\nexclude:datt:foo\n", encoding="utf-8")
    monkeypatch.setattr(patcher, "PATCH_DIR", str(tmp_path))
    _rs, _a, _u, stats = patcher.apply_patches(_mk("geosite-bad"), dat_map={})
    assert any(k == "exclude" and t == "datt:foo" and n == -1 for k, t, n in stats)


def test_cn_core_patch_recipe_sanity():
    entries = patcher.load_patch_file("geosite-cn-core")
    assert entries, "rules/patches/geosite-cn-core.txt 缺失或为空"
    directives = {(k, a, b) for k, a, b, _raw in entries}
    # 回归防线: alibaba@cn 仅含 4 条 alibabacloud 子域, 必须使用 alibaba + exclude alibaba@!cn
    assert ("include", "dat", "alibaba") in directives
    assert ("exclude", "dat", "alibaba@!cn") in directives
    assert ("include", "dat", "alibaba@cn") not in directives
    assert ("exclude", "suffix", "aliyuncs.com") in directives
    assert ("exclude", "suffix", "myqcloud.com") in directives
    for overseas in ("lazada.com", "alipayplus.com", "larksuite.com", "tenpayglobal.com"):
        assert ("exclude", "suffix", overseas) in directives


def test_cn_brand_rulesets_migrated_to_dat_and_strip_non_cn():
    import providers
    from core.loaders.geo import CN_BRAND_GEOSITES, build_cn_brand_ruleset

    # 7 大厂不再走 SKK, 统一由 geo.py 从 geosite.dat 生成
    for name in CN_BRAND_GEOSITES:
        assert name not in providers.MIHOMO_SKK
    assert {"aliyuncs.com", "lazada.com", "alipayplus.com"} <= set(CN_BRAND_GEOSITES["geosite-alibaba"][1])
    assert {"myqcloud.com", "tenpayglobal.com"} <= set(CN_BRAND_GEOSITES["geosite-tencent"][1])
    assert "larksuite.com" in CN_BRAND_GEOSITES["geosite-bytedance"][1]

    source_map = {
        "alibaba": _mk(
            "alibaba",
            domains={"api.alibabacloud.com"},
            suffixes={"taobao.com", "sub.taobao.com", "aliyuncs.com", "cn-hz.aliyuncs.com", "alibabacloud.com"},
        ),
        "alibaba@!cn": _mk("alibaba@!cn", suffixes={"alibabacloud.com"}),
        "geolocation-!cn": _mk("geolocation-!cn", suffixes={"alibabacloud.com"}),
    }
    rs = build_cn_brand_ruleset("geosite-alibaba", "alibaba", source_map, extra_excludes=("aliyuncs.com",))
    assert rs.domain_suffixes == {"taobao.com"}
    assert rs.domains == set()


def test_geosite_cn_patch_excludes_cn_additional_list():
    entries = patcher.load_patch_file("geosite-cn")
    urls = [b for k, a, b, _raw in entries if k == "include" and a == "url"]
    assert not any("cn-additional-list.txt" in u for u in urls)
    assert any("skk.moe" in u and "domestic.txt" in u for u in urls)
    directives = {(k, a, b) for k, a, b, _raw in entries}
    for code in ("alibaba@!cn", "tencent@!cn", "bytedance@!cn", "bilibili@!cn", "xiaomi@!cn"):
        assert ("exclude", "dat", code) in directives
    assert ("exclude", "dat", "geolocation-!cn") not in directives
    assert ("exclude", "suffix", "aliyuncs.com") in directives
    assert ("exclude", "suffix", "myqcloud.com") in directives
    for overseas in ("lazada.com", "alipayplus.com", "larksuite.com", "tenpayglobal.com"):
        assert ("exclude", "suffix", overseas) in directives
