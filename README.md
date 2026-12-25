<div align="center">

# 🚀 Wuiiled Setup

### All-in-One 网络分流规则构建引擎

[![Build](https://github.com/wuiiled/Wuiiled_Setup/actions/workflows/merge.yaml/badge.svg)](https://github.com/wuiiled/Wuiiled_Setup/actions/workflows/merge.yaml)
[![Tests](https://github.com/wuiiled/Wuiiled_Setup/actions/workflows/test.yaml/badge.svg)](https://github.com/wuiiled/Wuiiled_Setup/actions/workflows/test.yaml)
![Rulesets](https://img.shields.io/badge/%E6%A0%87%E5%87%86%E8%A7%84%E5%88%99%E9%9B%86-113%2B-blue)
![0-Diff](https://img.shields.io/badge/0--Diff%20%E6%B5%8B%E8%AF%95-100%25%20PASS-brightgreen)
![Branches](https://img.shields.io/badge/%E8%AE%A2%E9%98%85%E5%88%86%E6%94%AF-6-blue)
![License](https://img.shields.io/badge/license-MIT-green)

一个高度自动化、零平台耦合、多客户端生态的无服务器（Serverless）网络分流规则构建与分发引擎。

基于 GitHub Actions 每日定时运行，自动从上游权威仓库与各大知名数据源拉取最新元数据，
经**深度清洗、白名单防误杀、前缀树去重与正则压缩**后，编译为五大平台专属格式并自动分发。

</div>

---

## 🎯 客户端订阅分支

各客户端规则维护在独立的孤儿分支（Orphan Branch）中，点击卡片进入对应分支获取订阅直链：

| 客户端 | 分支 | 提供格式 |
| :---: | :---: | :--- |
| 📦 **Sing-box** | [`singbox`](../../tree/singbox) | 高性能 `.srs` 二进制 + `.json`（Version 5，兼容 1.14.x） |
| 📦 **Mihomo (Clash Meta)** | [`mihomo`](../../tree/mihomo) | 高性能 `.mrs` 二进制 + `.txt` |
| 📦 **Loon** | [`loon`](../../tree/loon) | 原生 `[Remote Rule]` `.list`（含 `DOMAIN-WILDCARD` / `IP-CIDR6` / `PROCESS-NAME`） |
| 📦 **SmartDNS** | [`smartdns`](../../tree/smartdns) | OxiDNS/MosDNS 兼容语法（裸域名=后缀 + `full:` 精确 + `keyword:`/`regexp:`），供 OxiDNS 订阅 |
| 📦 **MosDNS** | [`mosdns-x`](../../tree/mosdns-x) | MosDNS-X 适配的 `domain:` / `full:` 语法 |
| 📦 **AdGuard Home** | [`adg`](../../tree/adg) | 标准 AdGuard 过滤语法（`\|\|拦截^` + `@@\|\|放行^`） |

---

## 🌐 规则生态全景体系

规则集统一采用 **`geosite/`**（域名集）与 **`geoip/`**（IP/CIDR 集）两级目录隔离，命名保留 `geosite-` / `geoip-` 标准前缀。
基于 **Loyalsoldier 官方源头 `geosite.dat`（v2ray Protobuf 原生解析）与 `Country.mmdb`（MaxMind DB 原生解析）** 与多源深度清洗构建，涵盖 **113+ 个标准规则集**，在 Sing-box 平台达成与 [天灵 sing-geosite](https://github.com/1715173329/sing-geosite) / [sing-geoip](https://github.com/1715173329/sing-geoip) 的 **100% 语义级/差集为 0 的权威对齐（70 集合 0-Diff 严格自动化验证）**。

<details open>
<summary><b>1️⃣ 官方权威提纯规则集</b>（原生 Protobuf / MMDB 源头构建，100% 0-Diff 对齐，点击展开）</summary>

GeoSite 规则直接拉取并解析 Loyalsoldier 官方最新 `geosite.dat` 二进制源文件（融合本地热补丁）；`geosite-cn` 以天灵 sing-geosite 配方本地合成精编 cn（`geolocation-cn` + `category-*@cn` + `category-*-cn` + `.cn`）为基座，再经 `rules/patches/geosite-cn.txt` 合并 SKK `domestic`；`geosite-cn-core` 及七大国内大厂集合直接基于 `geosite.dat` 剥离 `@!cn` / `geolocation-!cn` 及多区域云根域；`geosite-ai` 为自研多源清洗列表 ∪ dat `category-ai-!cn`；GeoIP 系列直接原生解析 `Loyalsoldier/geoip` 最新 `Country.mmdb`（与天灵 `SkipAliasedNetworks` 逐条同构）：

| 分类 | 包含规则名称 | 核心服务与特点 |
| :--- | :--- | :--- |
| 🤖 **AI 与开发者** | `geosite-openai` · `geosite-anthropic` · `geosite-gemini` · `geosite-github` · `geosite-gitlab` · `geosite-docker` · `geosite-stackoverflow` · `geosite-npm` | ChatGPT / Claude / Gemini / GitHub / Docker / StackOverflow 等官方接口与资产 |
| 💬 **社交与通讯** | `geosite-telegram` · `geosite-discord` · `geosite-whatsapp` · `geosite-signal` · `geosite-line` · `geosite-x` · `geosite-instagram` · `geosite-threads` · `geosite-reddit` · `geosite-bluesky` · `geosite-tiktok` · `geosite-communication` · `geosite-social-media` | 全球主流即时通讯与社媒平台全覆盖 |
| 🎬 **影音流媒体** | `geosite-youtube` · `geosite-netflix` · `geosite-disney` · `geosite-spotify` · `geosite-apple-tvplus` · `geosite-hbo` · `geosite-hulu` · `geosite-primevideo` · `geosite-twitch` · `geosite-bahamut` · `geosite-abema` · `geosite-niconico` · `geosite-dmm` · `geosite-pixiv` · `geosite-vimeo` · `geosite-dailymotion` · `geosite-deezer` · `geosite-soundcloud` · `geosite-tidal` · `geosite-media` · `geosite-entertainment` | 覆盖全球 20+ 顶级影音流媒体服务及动画疯/Abema等区域特色媒体 |
| 🎮 **游戏与联机** | `geosite-steam` · `geosite-epicgames` · `geosite-playstation` · `geosite-xbox` · `geosite-nintendo` · `geosite-ea` · `geosite-ubisoft` · `geosite-rockstar` · `geosite-blizzard` · `geosite-riotgames` · `geosite-mihoyo` · `geosite-hoyoverse` · `geosite-games` · `geosite-games-cn` · `geosite-games-!cn` | Steam/Epic/PSN/Xbox/Switch及各大游戏发行商官方联机服务加速 |
| 💰 **金融与支付** | `geosite-paypal` · `geosite-stripe` · `geosite-wise` · `geosite-binance` · `geosite-okx` | 全球主流跨国支付、结算网关与顶级加密货币交易所 |
| 🌐 **基建与办公** | `geosite-cloudflare` · `geosite-fastly` · `geosite-akamai` · `geosite-vercel` · `geosite-netlify` · `geosite-microsoft` · `geosite-microsoft-cdn` · `geosite-onedrive` · `geosite-google` · `geosite-apple-services` · `geosite-apple-cdn` · `geosite-notion` · `geosite-figma` · `geosite-canva` · `geosite-zoom` · `geosite-netdisk-!cn` | 全球顶级 CDN、云基础设施、前端云平台、现代协同办公软件与海外网盘 (Dropbox/MEGA 等) |
| 🇨🇳 **国内基础路由** | `geosite-cn` · `geosite-cn-core` · `geosite-alibaba` · `geosite-tencent` · `geosite-bilibili` · `geosite-xiaomi` · `geosite-bytedance` · `geosite-baidu` · `geosite-qihoo360` · `geosite-!cn` · `geosite-gfw` · `geosite-private` · `geosite-httpdns` · `geosite-porn` | 大陆直连 (天灵精编 + SKK domestic)、国内核心大厂/运营商/CDN 精编与七大厂独立集 (均从 dat 剥离非 CN)、境外分流、GFW 列表、私有局域网、防 HTTPDNS 劫持、成人内容过滤 |
| 🌍 **GeoIP 地址集** | `geoip-cn` · `geoip-google` · `geoip-telegram` · `geoip-twitter` · `geoip-facebook` · `geoip-private` | 国内运营商 IPv4/IPv6 网段 (9940+条)、Google官方网段 (8360+条)、各巨头官方数据中心网段 |

</details>

<details open>
<summary><b>2️⃣ 原创复合提纯规则集</b>（深度清洗与防误杀，点击展开）</summary>

由引擎动态汇聚多个业界知名数据源，经**前缀树自优化、终极正则压缩、多重白名单防误杀**生成：

| 规则名称 | 作用 | 上游数据源 |
| :--- | :--- | :--- |
| **`geosite-stream`** | **境外流媒体总集**<br>*(dat 39 分类 × sve1r 深度合成, 域名+keyword+wildcard)* | `Loyalsoldier dat` · `sve1r/Rules-For-Quantumult-X` |
| **`geoip-stream`** | **流媒体服务 IP 网段**<br>*(IPv4/IPv6 聚合, 主体 Netflix Open Connect)* | `sve1r/Rules-For-Quantumult-X` · `ruleset.skk.moe` |
| **`geosite-ad`** | **终极去广告 / 防追踪**<br>*(前缀树吸收去重，剔除误杀项)* | `AdGuard DNS filter` · Adobe Telemetry (`a.dove.isdumb.one`) · `TG-Twilight/AWAvenue-Ads-Rule` · `ruleset.skk.moe` (`reject` + `reject-drop`) · 本地补丁 |
| **`geosite-ai`** | **全球主流 AI 服务合集**<br>*(自研列表 ∪ dat category-ai-!cn，Sing-box 复合含域名/进程/IP)* | `MetaCubeX` · `skk.moe` · `DustinWin` · `VPSDance/ai-proxy-rules` · `dler-io/Rules` · dat `category-ai-!cn` |
| **`geoip-ai`** | **全球主流 AI 服务 IP 与 ASN 网段**<br>*(含 IP-ASN 自动转换 CIDR，供 Mihomo 独立订阅)* | `VPSDance/ai-proxy-rules` · `dler-io/Rules` · `ipverse/as-ip-blocks` · `RIPEstat` |
| **`geosite-fakeip-filter`** | **Fake-IP 排除名单**<br>*(正则压缩，消除冗余)* | `OpenClash` · `ShellCrash` · `ruleset.skk.moe` · 本地补丁 (`fake-ip-addon.txt`) |
| **`geosite-pcdn`** | **PCDN 与边缘计算节点拦截**<br>*(保护上行带宽，防运营商限速)* | `wuiiled/PCDN-mihomo-list` · `ruleset.skk.moe` (`reject-no-drop`) |
| **`geosite-reject-drop`** | **高危垃圾流量直接丢弃** | `skk.moe` · 本地名单 |
| **`geoip-gfw`** | **GFW 投毒 IP 与劫持靶心网段** | `pmkol/easymosdns` (`gfw_ip_list`) |

> [!TIP]
> **🛡️ 智能白名单防误杀**：`geosite-ad` 与 `geosite-reject-drop` 统一消费 [`wuiiled/ad-whitelist-bot`](https://github.com/wuiiled/ad-whitelist-bot) 合成的双档误报白名单（后缀档 + 精确档 eTLD+1，整合了 `AdGuard DNS filter` / `AWAvenue` / `anti-AD` 溯源裁决及人工兜底）及本地 `exclude-keyword.txt`、`Custom_Direct_DOMAIN.txt`，在阻止同族广告规则连坐漏放的同时杜绝正常业务断流。

</details>

<details>
<summary><b>🔀 去广告规则三套产物选型指南</b>（按需选择单集合 / 双集合 / AdGuard 混合，点击展开）</summary>

上游黑名单经清洗去重后与上游白名单做差集。**凡与上游白名单同名或为其后代的拦截项一律剔除（方向1）**。在此基础上提供三套产物形态供不同客户端选型：

| 形态方案 | 核心过滤逻辑 | 对应规则集文件 | 适用分支与客户端配置方式 |
| :--- | :--- | :--- | :--- |
| **黑名单A<br>*(单集合保守版)*** | 额外剔除白名单子域的父域（方向2，宁放过勿错杀） | `geosite-ad` | **mihomo / smartdns / mosdns-x**：单规则集直接配置 REJECT/drop，向后兼容 |
| **黑加白双集合<br>*(精确推荐版)*** | 保留含白名单子域的父域；白名单B 仅收录被黑名单B命中且不在上游黑名单的项 | `geosite-ad-precise`（黑B）<br>`geosite-ad-allow`（白B） | **smartdns / mosdns-x**（供 OxiDNS）：先 `qname $allow → return` 再 `qname $precise → drop`<br>**mihomo**：将 `RULE-SET,geosite-ad-allow,DIRECT` 置于 `precise` 拦截前短路 |
| **黑加白混合单文件<br>*(内置例外语法)*** | `@@` 放行例外内嵌于同一文件，单规则集同时表达拦截与放行 | `geosite-ad`（AdGuard 语法源） | **adg**：直接输出 `\|\|黑名单B^` + `@@\|\|白名单B^`<br>**sing-box**：经 `rule-set convert --type adguard` 编译为 adguard 型 srs，内核原生处理例外 |

</details>

<details>
<summary><b>3️⃣ 知名生态服务与本地自定义规则</b>（SKK 权威分类 + 本地个性化分流，点击展开）</summary>

由 [`ruleset.skk.moe`](https://ruleset.skk.moe) 权威提供的大厂基础设施细分，及 `rules/` 目录下的个性化分流规则：

- **生态服务与细分**：`geosite-apple-services` / `geosite-apple-cn` / `geosite-apple-cdn`（Apple 细分）· `geosite-microsoft-cdn`（微软 CDN）· `geosite-domestic`（国内常用）· `geosite-download`（应用商店/大文件下载）· `geoip-stream`（流媒体 IP）· `geoip-apple`（Apple 服务 IP）

| 源文件 | 生成规则集 | 说明 |
| :--- | :--- | :--- |
| `Custom_Direct_DOMAIN.txt` / `Custom_Direct_IP.txt` | `geosite-custom-direct` | 自定义直连（Sing-box 智能合并域名+IP） |
| `Custom_DNS_DOMAIN.txt` / `Custom_DNS_IP.txt` | `geosite-custom-dns` | 自定义 DNS（Sing-box 智能合并） |
| `Custom_Proxy.txt` | `geosite-custom-proxy` | 自定义代理分流 |
| `Custom_Download.txt` | `geosite-custom-download` | 自定义下载分流 |
| `Custom_Emby.txt` | `geosite-custom-emby` | 自定义 Emby / Jellyfin 媒体服 |
| `LocationDKS.txt` | `geosite-location-dks` | 抖音/快手/小红书 IP 归属地 |

</details>

---

## 📁 仓库结构

```
Wuiiled_Setup/
├── .github/workflows/      # GitHub Actions：定时构建 + 测试 + 分发
├── rules/                  # 规则源文件与静态补丁（代码与数据物理隔离）
│   ├── addons/             # 白名单关键字 / Fake-IP / 广告 补丁
│   ├── patches/            # 热补丁: 手动域名 + include 列表/分类合并 (geosite-porn / geosite-cn / geosite-ai ...)
│   └── Custom_*.txt        # 各类自定义分流名单
├── scripts/                # 构建引擎源码（分层解耦架构）
│   ├── core/               # 核心：models / cleaner / fetcher / loaders/* / manager / geosite_source / geoip_source / patcher / compiler / validators / catalog / readme_gen / proto
│   ├── build_*.py          # 五平台独立导出器 (singbox / mihomo / smartdns / mosdns / adg)
│   ├── diff_tianling.py    # 天灵 0-Diff 独立比对与门禁校验 (GeoSite + GeoIP)
│   ├── lint_artifacts.py   # 产物行级语法门禁校验
│   ├── main.py             # 统一主入口
│   └── providers.py        # 上游源 URL 配置清单与目标分支常量
├── tests/                  # 自动化测试套件（含 0-Diff 对齐校验）
└── README.md               # 本文档
```

---

## 🛠️ 本地运行与测试

**环境依赖**：Python 3.9+ · [mihomo](https://github.com/MetaCubeX/mihomo/releases) · [sing-box](https://github.com/SagerNet/sing-box/releases) 1.14.x（均放入 PATH 或通过 WSL）

```bash
# 一键构建完整流水线并生成各平台 README (跨平台通用，无需指定 PYTHONPATH)
python scripts/main.py

# 日常开发: 快速层单元/契约测试 (秒级, 不含 0-Diff)
python -m pytest -m "not e2e"

# 发版前: 全量测试 (含 0-Diff e2e, 需先构建) + 0-Diff 独立校验
python -m pytest
python scripts/diff_tianling.py --fail-on-diff

# 产物语法门禁 (CI 部署前自动执行, 也可手动)
python scripts/lint_artifacts.py output
```

> [!NOTE]
> 在 Linux / macOS 环境下亦可使用 `python3` 前缀；各脚本已内置环境自适配与模块搜索路径，无需手动声明 `PYTHONPATH`。

---

<div align="center">

**⭐ 如果觉得有用，欢迎 Star 支持**

</div>
