# -*- coding: utf-8 -*-
"""白名单双档语义测试: exact 档只精确放行, 后缀档保持双向连坐语义。"""
from core.cleaner import build_blocklist_b, build_whitelist_b, subtract_whitelist


def test_exact_tier_does_not_collateralize():
    """exact 档裸域只救自身规则; 后缀档保持双向连坐(历史语义不变)。"""
    block = {
        "tanx.com",            # exact 档裸域自身 -> 被救
        "a.tanx.com",          # 子域 -> 不被 exact 档救(重新拦截)
        "ads.fwmrm.net",       # 无关域 -> 保留
        "cloudfront.net",      # 后缀档裸域自身 -> 被救
    }
    kept = subtract_whitelist(block, {"cloudfront.net"}, {"tanx.com"})
    assert kept == {"a.tanx.com", "ads.fwmrm.net"}

    # 不传 exact 档时仅按后缀档过滤
    kept_old = subtract_whitelist(block, {"cloudfront.net"})
    assert kept_old == {"a.tanx.com", "ads.fwmrm.net", "tanx.com"}


def test_exact_tier_rescues_self_only():
    """exact 档深条目只救等值规则, 不连坐其子域(与后缀档的本质区别)。"""
    kept = subtract_whitelist({"ad.tanx.com", "x.ad.tanx.com"}, set(), {"ad.tanx.com"})
    assert kept == {"x.ad.tanx.com"}


def test_blocklist_b_exact_param():
    """黑名单B: exact 档只救等值规则; 白名单B 两档并集共用同一谓词。"""
    block = {"tanx.com", "a.tanx.com", "dun.163.com"}
    bl_b = build_blocklist_b(block, {"ac.dun.163.com"}, {"tanx.com"})
    assert bl_b == {"a.tanx.com", "dun.163.com"}

    wl_b = build_whitelist_b({"ac.dun.163.com"} | {"tanx.com"}, block, bl_b)
    assert wl_b == {"ac.dun.163.com"}
