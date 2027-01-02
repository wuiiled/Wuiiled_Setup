<div align="center">

# 📦 Loon 规则订阅

![规则总数](https://img.shields.io/badge/%E8%A7%84%E5%88%99%E6%80%BB%E6%95%B0-544,295-blue)
![规则集数](https://img.shields.io/badge/%E8%A7%84%E5%88%99%E9%9B%86%E6%95%B0-122-success)
![格式](https://img.shields.io/badge/%E6%A0%BC%E5%BC%8F-.list-informational)

<i>由 <a href="https://github.com/wuiiled/Wuiiled_Setup">Wuiiled_Setup</a> 规则自动化引擎实时构建分发</i><br>
<sub>🕐 最后更新：2027-01-02 10:43:56 (Asia/Shanghai)</sub>

</div>

---

## 💡 如何使用

在下方分类表格中 **右键点击** 对应链接，选择 **复制链接地址**，填入客户端订阅即可。

<details>
<summary><b>🛠️ Loon 配置示例</b>（点击展开）</summary>

在配置文件的 `[Remote Rule]` 中添加远程规则订阅（支持 `DOMAIN-WILDCARD` 需 Loon 3.5.3 build 1008+；`geoip-cn.list` 不含 `no-resolve` 可作国内兜底，其余 IP 规则均带 `no-resolve`）：

```ini
[Remote Rule]
https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-ad.list, policy=REJECT, tag=AdBlock, enabled=true
https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-cn.list, policy=DIRECT, tag=China, enabled=true
https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-cn.list, policy=DIRECT, tag=ChinaIP, enabled=true
```

</details>

## 📑 规则分类快速导航

[🤖](#ai) · [💬](#social) · [🎬](#media) · [🎮](#gaming) · [💰](#finance) · [🌐](#cloud) · [🇨🇳](#china) · [🛡️](#security) · [🛠️](#custom) · [🌍](#geoip)

---

<span id="ai"></span>

### 🤖 人工智能与开发 (AI & Dev)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-ai`** | 全球主流 AI 服务合集 (自研列表 ∪ dat 分类) | 上游: Loyalsoldier dat (category-ai-!cn) · ruleset.skk.moe · DustinWin/ruleset_geodata · dat 分类 category-ai-!cn | `263` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-ai.list) |
| **`geosite-openai`** | OpenAI / ChatGPT 官方服务与 API | dat 分类 openai · 含 OpenAI | `29` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-openai.list) |
| **`geosite-anthropic`** | Anthropic Claude 官方服务与 API | dat 分类 anthropic · 含 Anthropic | `21` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-anthropic.list) |
| **`geosite-gemini`** | Google Gemini / Bard 人工智能服务 | dat 分类 google-gemini · 含 Gemini | `64` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-gemini.list) |
| **`geosite-github`** | GitHub 代码托管平台与开发者资产 | dat 分类 github · 含 GitHub / npm | `44` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-github.list) |
| **`geosite-gitlab`** | GitLab 代码托管与 DevOps 云服务 | dat 分类 gitlab · 含 GitLab | `5` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-gitlab.list) |
| **`geosite-docker`** | Docker Hub 容器镜像与注册表 | dat 分类 docker · 含 Docker | `6` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-docker.list) |
| **`geosite-stackoverflow`** | Stack Overflow 与开发者技术社区 | dat 分类 stackexchange · 含 StackExchange | `25` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-stackoverflow.list) |
| **`geosite-npm`** | Node.js NPM 官方包管理器软件源 | dat 分类 npmjs · 含 npm | `3` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-npm.list) |

<span id="social"></span>

### 💬 社交与即时通讯 (Social & IM)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-communication`** | 全球即时通讯与在线会议聚合 | dat 分类 category-communication · 含 Discord / Telegram / WhatsApp / Signal / LINE | `161` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-communication.list) |
| **`geosite-social-media`** | 全球社交网络与媒体平台聚合 | dat 分类 category-social-media-!cn · 含 X/Twitter / Instagram / Bluesky / Facebook/Meta / Threads | `627` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-social-media.list) |
| **`geosite-telegram`** | Telegram 电报全系官方通讯服务 | dat 分类 telegram · 含 Telegram | `22` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-telegram.list) |
| **`geosite-discord`** | Discord 语音与社群即时通讯平台 | dat 分类 discord · 含 Discord | `28` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-discord.list) |
| **`geosite-whatsapp`** | WhatsApp 即时通讯与端到端加密 | dat 分类 whatsapp · 含 WhatsApp | `11` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-whatsapp.list) |
| **`geosite-signal`** | Signal 隐私加密即时通讯服务 | dat 分类 signal · 含 Signal | `8` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-signal.list) |
| **`geosite-line`** | LINE 亚洲流行即时通讯与生活服务 | dat 分类 line · 含 LINE | `20` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-line.list) |
| **`geosite-x`** | X (原 Twitter) 官方社交媒体平台 | dat 分类 x · 含 X/Twitter | `30` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-x.list) |
| **`geosite-instagram`** | Instagram 社交图像与短视频平台 | dat 分类 instagram · 含 Instagram | `74` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-instagram.list) |
| **`geosite-threads`** | Threads 文本社交互动媒体平台 | dat 分类 threads · 含 Threads | `2` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-threads.list) |
| **`geosite-reddit`** | Reddit 全球兴趣与新闻社区 | dat 分类 reddit · 含 Reddit | `13` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-reddit.list) |
| **`geosite-bluesky`** | Bluesky 去中心化社交网络平台 | dat 分类 bluesky · 含 Bluesky | `3` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-bluesky.list) |
| **`geosite-tiktok`** | TikTok 国际版短视频平台 | dat 分类 tiktok · 含 TikTok | `44` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-tiktok.list) |

<span id="media"></span>

### 🎬 影音流媒体与娱乐 (Media & Streaming)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-stream`** | 境外流媒体总集: dat 38 分类 (去 @cn) × skk non_ip/stream 合成 (域名+keyword+wildcard) | 上游: Loyalsoldier dat (38 分类) · ruleset.skk.moe | `1,165` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-stream.list) |
| **`geosite-media`** | 国际新闻媒体与区域电视台聚合 (新闻社/报媒/区域电视) | dat 分类 category-media · 含 半岛电视台 / 今日俄罗斯 / 澳大利亚九号台 / 法新社 / 台湾4GTV / 6park | `1,598` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-media.list) |
| **`geosite-entertainment`** | 全球影音娱乐与流媒体聚合 | dat 分类 category-entertainment · 含 YouTube / Netflix / Disney+ / HBO / TikTok / Spotify 等 30 项 | `2,203` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-entertainment.list) |
| **`geosite-youtube`** | YouTube 视频流媒体与 YouTube Music | dat 分类 youtube · 含 YouTube | `194` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-youtube.list) |
| **`geosite-netflix`** | Netflix 奈飞全球影音流媒体平台 | dat 分类 netflix · 含 Netflix | `24` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-netflix.list) |
| **`geosite-disney`** | Disney+ 迪士尼流媒体播放服务 | dat 分类 disney · 含 Disney+ / Hulu | `222` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-disney.list) |
| **`geosite-spotify`** | Spotify 全球最大音乐流媒体服务 | dat 分类 spotify · 含 Spotify | `28` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-spotify.list) |
| **`geosite-apple-tvplus`** | Apple TV+ 苹果原创影视流媒体 | dat 分类 apple-tvplus · 含 Apple TV+ | `8` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-apple-tvplus.list) |
| **`geosite-hbo`** | HBO Max / HBO 全球影视服务 | dat 分类 hbo · 含 HBO | `66` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-hbo.list) |
| **`geosite-hulu`** | Hulu 影视点播流媒体平台 | dat 分类 hulu · 含 Hulu | `48` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-hulu.list) |
| **`geosite-primevideo`** | Amazon Prime Video 亚马逊影音 | dat 分类 primevideo · 含 Prime Video | `24` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-primevideo.list) |
| **`geosite-twitch`** | Twitch 全球游戏与互动直播平台 | dat 分类 twitch · 含 Twitch | `35` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-twitch.list) |
| **`geosite-bahamut`** | 巴哈姆特动画疯 (台湾主流动漫平台) | dat 分类 bahamut · 含 巴哈姆特 | `5` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-bahamut.list) |
| **`geosite-abema`** | AbemaTV 日本网络电视流媒体 | dat 分类 abema · 含 Abema | `21` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-abema.list) |
| **`geosite-niconico`** | Niconico (N站) 日本弹幕视频网站 | dat 分类 niconico · 含 Niconico | `10` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-niconico.list) |
| **`geosite-dmm`** | DMM.com 日本综合数字内容娱乐 | dat 分类 dmm · 含 DMM | `18` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-dmm.list) |
| **`geosite-pixiv`** | Pixiv (P站) 日本插画二次元艺术社区 | dat 分类 pixiv · 含 Pixiv | `11` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-pixiv.list) |
| **`geosite-vimeo`** | Vimeo 高清原创视频创作分享平台 | dat 分类 vimeo · 含 Vimeo | `16` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-vimeo.list) |
| **`geosite-dailymotion`** | Dailymotion 国际视频共享服务 | dat 分类 dailymotion · 含 Dailymotion | `3` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-dailymotion.list) |
| **`geosite-deezer`** | Deezer 高保真音乐流媒体服务 | dat 分类 deezer · 含 Deezer | `2` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-deezer.list) |
| **`geosite-soundcloud`** | SoundCloud 原创音乐与音频分享 | dat 分类 soundcloud · 含 SoundCloud | `3` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-soundcloud.list) |
| **`geosite-tidal`** | TIDAL HiFi 无损高品质音乐流媒体 | dat 分类 tidal · 含 TIDAL | `3` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-tidal.list) |
| **`geosite-iptv-!cn`** | IPTV 境外直播与电视流媒体服务 | 上游: marcuccilli/gary · marcuccilli/Cathy | `576` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-iptv-!cn.list) |

<span id="gaming"></span>

### 🎮 游戏平台与联机服务 (Gaming)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-games`** | 全球游戏聚合: 厂商/平台 + 全部下载节点(CN+海外) + 加速器 | dat 分类 category-games · 含 Steam / Epic Games / PlayStation / Xbox / Nintendo / EA 等 12 项 | `1,280` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-games.list) |
| **`geosite-games-cn`** | 国内游戏 + 中国区下载节点(@cn) + 加速器域名 | dat 分类 category-games-cn · 含 米哈游 | `383` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-games-cn.list) |
| **`geosite-games-!cn`** | 境外游戏 + 海外下载/更新节点 (已剔除 @cn 中国区节点) | dat 分类 category-games-!cn · 含 Steam / Epic Games / PlayStation / Xbox / Nintendo / EA 等 11 项 | `873` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-games-!cn.list) |
| **`geosite-steam`** | Valve Steam 全球最大游戏平台 | dat 分类 steam · 含 Steam | `61` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-steam.list) |
| **`geosite-epicgames`** | Epic Games 游戏商城与虚幻联机 | dat 分类 epicgames · 含 Epic Games | `30` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-epicgames.list) |
| **`geosite-playstation`** | Sony PlayStation Network (PSN) | dat 分类 playstation · 含 PlayStation | `5` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-playstation.list) |
| **`geosite-xbox`** | Microsoft Xbox Live 游戏与 GamePass | dat 分类 xbox · 含 Xbox | `42` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-xbox.list) |
| **`geosite-nintendo`** | Nintendo 任天堂 Switch 联机与商城 | dat 分类 nintendo · 含 Nintendo | `124` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-nintendo.list) |
| **`geosite-ea`** | Electronic Arts (EA / Origin) 平台 | dat 分类 ea · 含 EA | `163` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-ea.list) |
| **`geosite-ubisoft`** | Ubisoft Connect 育碧游戏与联机 | dat 分类 ubisoft · 含 Ubisoft | `31` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-ubisoft.list) |
| **`geosite-rockstar`** | Rockstar Games 摇滚之星 (GTA/RDR) | dat 分类 rockstar · 含 Rockstar | `7` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-rockstar.list) |
| **`geosite-blizzard`** | Blizzard 暴雪战网国际服联机服务 | dat 分类 blizzard · 含 Blizzard | `26` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-blizzard.list) |
| **`geosite-riotgames`** | Riot Games 拳头游戏 (LOL/Valorant) | dat 分类 riot · 含 Riot Games | `76` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-riotgames.list) |
| **`geosite-mihoyo`** | 米哈游 (MiHoYo) 原神/星铁境外分流 | dat 分类 mihoyo · 含 HoYoverse / 米哈游 | `26` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-mihoyo.list) |
| **`geosite-hoyoverse`** | HoYoverse 米哈游海外发行平台 | dat 分类 hoyoverse · 含 HoYoverse | `10` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-hoyoverse.list) |

<span id="finance"></span>

### 💰 金融支付与加密货币 (Finance & Crypto)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-paypal`** | PayPal 全球主流跨境在线支付平台 | dat 分类 paypal · 含 PayPal | `245` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-paypal.list) |
| **`geosite-stripe`** | Stripe 国际在线支付结算网关 | dat 分类 stripe · 含 Stripe | `8` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-stripe.list) |
| **`geosite-wise`** | Wise (原 TransferWise) 跨境汇款 | dat 分类 wise · 含 Wise | `2` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-wise.list) |
| **`geosite-binance`** | 币安 (Binance) 全球最大加密货币交易 | dat 分类 binance · 含 Binance | `46` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-binance.list) |
| **`geosite-okx`** | 欧易 (OKX) 全球主流加密货币交易 | dat 分类 okx · 含 OKX | `10` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-okx.list) |

<span id="cloud"></span>

### 🌐 网络基建与协同办公 (Cloud & SaaS)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-cloudflare`** | Cloudflare 全球 CDN 与安全防护 | dat 分类 cloudflare · 含 Cloudflare | `76` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-cloudflare.list) |
| **`geosite-fastly`** | Fastly 边缘云计算与高性能 CDN | dat 分类 fastly · 含 Fastly | `9` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-fastly.list) |
| **`geosite-akamai`** | Akamai 全球核心 CDN 与边缘加速 | dat 分类 akamai · 含 Akamai | `81` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-akamai.list) |
| **`geosite-vercel`** | Vercel 前端云开发与部署托管平台 | dat 分类 vercel · 含 Vercel | `34` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-vercel.list) |
| **`geosite-netlify`** | Netlify 静态网站托管与 Serverless | dat 分类 netlify · 含 Netlify | `10` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-netlify.list) |
| **`geosite-microsoft`** | Microsoft 微软全球产品与 Office 365 | dat 分类 microsoft · 含 Microsoft / OneDrive / GitHub / npm / Xbox | `714` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-microsoft.list) |
| **`geosite-microsoft-cdn`** | Microsoft 微软全球资源分发 CDN | 上游: ruleset.skk.moe | `47` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-microsoft-cdn.list) |
| **`geosite-onedrive`** | Microsoft OneDrive 云端存储服务 | dat 分类 onedrive · 含 OneDrive | `11` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-onedrive.list) |
| **`geosite-google`** | Google 全球核心产品生态与服务 | dat 分类 google · 含 YouTube / Google / Gemini / Google Drive | `960` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-google.list) |
| **`geosite-apple-services`** | Apple 苹果全球核心云服务与 iCloud | 上游: ruleset.skk.moe | `16` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-apple-services.list) |
| **`geosite-apple-cdn`** | Apple 苹果官方资产与软件更新 CDN | 上游: ruleset.skk.moe | `159` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-apple-cdn.list) |
| **`geosite-notion`** | Notion 现代协同办公笔记与知识库 | dat 分类 notion · 含 Notion | `7` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-notion.list) |
| **`geosite-figma`** | Figma 云端协作界面设计平台 | dat 分类 figma · 含 Figma | `1` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-figma.list) |
| **`geosite-canva`** | Canva 可画全球在线平面设计平台 | dat 分类 canva · 含 Canva | `6` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-canva.list) |
| **`geosite-zoom`** | Zoom 全球主流企业在线视频会议 | dat 分类 zoom · 含 Zoom | `3` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-zoom.list) |
| **`geosite-netdisk-!cn`** | 海外网盘与云存储服务 (境外代理分流) | dat 分类 category-netdisk-!cn · 含 OneDrive / Dropbox / MEGA / TeraBox / PikPak | `59` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-netdisk-!cn.list) |

<span id="china"></span>

### 🇨🇳 国内直连与核心大厂 (China & Ecosystem)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-cn`** | 🇨🇳 中国大陆域名双源合并合集 (精编+自有) | 配方合成: 天灵配方精编 cn (geolocation-cn + category-*@cn + category-*-cn + .cn) ∪ SKK domestic ∪ SKK domestic_cdn | `9,979` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-cn.list) |
| **`geosite-cn-core`** | 🇨🇳 国内核心大厂/三大运营商/国内 CDN 精编合集 (已剔除海外与跨国 CDN) | 配方合成: dat 分类 alibaba ∪ dat 分类 tencent ∪ dat 分类 bytedance ∪ dat 分类 bilibili ∪ dat 分类 baidu ∪ dat 分类 xiaomi ∪ dat 分类 qihoo360 ∪ dat 分类 meituan ∪ dat 分类 jd ∪ dat 分类 pinduoduo ∪ dat 分类 xiaohongshu ∪ dat 分类 netease ∪ dat 分类 sina ∪ dat 分类 kuaishou ∪ dat 分类 iqiyi ∪ dat 分类 ctrip ∪ dat 分类 didi ∪ dat 分类 huawei ∪ dat 分类 oppo ∪ dat 分类 vivo ∪ dat 分类 kingsoft ∪ dat 分类 douyu ∪ dat 分类 huya ∪ dat 分类 category-cdn-cn ∪ dat 分类 chinamobile ∪ dat 分类 chinaunicom ∪ dat 分类 chinatelecom | `3,050` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-cn-core.list) |
| **`geosite-!cn`** | 🌐 非中国大陆节点域名合集 (境外代理) | dat 分类 geolocation-!cn · 含 Discord / X/Twitter / Reddit / YouTube / Netflix / Disney+ 等 79 项 | `27,069` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-!cn.list) |
| **`geosite-alibaba`** | 阿里巴巴系服务 (淘宝/天猫/阿里云/钉钉) | dat 分类 alibaba · 含 阿里巴巴 | `315` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-alibaba.list) |
| **`geosite-tencent`** | 腾讯系服务 (微信/QQ/腾讯云/腾讯视频) | dat 分类 tencent · 含 腾讯游戏 / 腾讯 | `553` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-tencent.list) |
| **`geosite-bilibili`** | 哔哩哔哩 (B站) 视频与直播核心资产 | dat 分类 bilibili · 含 哔哩哔哩 | `49` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-bilibili.list) |
| **`geosite-xiaomi`** | 小米系生态服务 (MIUI/米家/云服务) | dat 分类 xiaomi · 含 小米 | `52` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-xiaomi.list) |
| **`geosite-bytedance`** | 字节跳动系服务 (抖音/头条/飞书) | dat 分类 bytedance · 含 字节跳动 | `869` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-bytedance.list) |
| **`geosite-baidu`** | 百度系服务 (搜索/网盘/地图/文心一言) | dat 分类 baidu · 含 百度 | `86` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-baidu.list) |
| **`geosite-qihoo360`** | 奇虎 360 安全防护与搜索服务 | dat 分类 qihoo360 · 含 奇虎360 | `110` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-qihoo360.list) |
| **`geosite-domestic`** | 国内常用互联网服务合集 (SKK 维护) | 上游: ruleset.skk.moe | `930` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-domestic.list) |
| **`geosite-apple-cn`** | Apple 苹果中国大陆本地化加速域名 | 上游: ruleset.skk.moe | `9` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-apple-cn.list) |
| **`geosite-download`** | 应用商店、软件源与大文件下载直连分流 | 上游: ruleset.skk.moe | `1,975` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-download.list) |

<span id="security"></span>

### 🛡️ 安全防护与过滤拦截 (Security & Blocking)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-ad`** | 终极去广告 / 防追踪 (单集合保守版) | 上游: AdGuard DNS filter · isdumb/Pi-hole · AWAvenue (广告+隐私) · ruleset.skk.moe (reject) · ruleset.skk.moe (reject-drop) · 本地 reject-addon | `230,143` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-ad.list) |
| **`geosite-ad-precise`** | 去广告黑名单精确版 (双集合黑名单B) | 上游: 上游黑名单 ∪ 上游白名单 (黑加白差集) | `230,202` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-ad-precise.list) |
| **`geosite-ad-allow`** | 去广告防误杀白名单 (双集合白名单B) | 上游: 上游黑名单 ∪ 上游白名单 (黑加白差集) | `75` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-ad-allow.list) |
| **`geosite-gfw`** | GFW 封锁与污染域名列表 | dat 分类 gfw · 含 Discord / X/Twitter / Reddit / YouTube / Netflix / Google 等 49 项 | `4,515` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-gfw.list) |
| **`geosite-reject-drop`** | 高危威胁、挖矿与垃圾流量直接丢弃 | 上游: ruleset.skk.moe · 本地 Custom_Reject-drop | `34` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-reject-drop.list) |
| **`geosite-porn`** | 成人内容与不良网站拦截 (含本地补丁) | dat 分类 category-porn | `6,524` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-porn.list) |
| **`geosite-httpdns`** | 国内 APP 内置 HTTPDNS 解析防劫持 | dat 分类 category-httpdns-cn | `49` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-httpdns.list) |
| **`geosite-private`** | 局域网保留与私有/路由器后台域名 | dat 分类 private | `132` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-private.list) |
| **`geosite-pcdn`** | PCDN 边缘上传业务拦截过滤 | 上游: wuiiled/PCDN-mihomo-list · ruleset.skk.moe (reject-no-drop) | `82` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-pcdn.list) |

<span id="custom"></span>

### 🛠️ 本地自定义与特征分流 (Custom Routing)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geosite-custom-direct`** | 本地自定义直连域名与服务 | 用户本地规则: rules/Custom_Direct_DOMAIN.txt | `73` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-custom-direct.list) |
| **`geosite-custom-dns`** | 本地自定义 DNS 解析与重定向 | 用户本地规则: rules/Custom_DNS_DOMAIN.txt | `17` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-custom-dns.list) |
| **`geosite-custom-emby`** | 本地自定义 Emby / Jellyfin 媒体服 | 用户本地规则: rules/Custom_Emby.txt | `23` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-custom-emby.list) |
| **`geosite-custom-proxy`** | 本地自定义强制代理规则 | 用户本地规则: rules/Custom_Proxy.txt | `4` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-custom-proxy.list) |
| **`geosite-custom-download`** | 本地自定义强制直连下载 | 用户本地规则: rules/Custom_Download.txt | `3` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-custom-download.list) |
| **`geosite-location-dks`** | 抖音/快手/小红书 IP 归属地分流 | 用户本地规则: rules/LocationDKS.txt | `5` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geosite/geosite-location-dks.list) |

<span id="geoip"></span>

### 🌍 GeoIP 地址段网段集合 (IP Networks)

| 规则名称 | 描述 | 说明/包含 | 条数 | 订阅链接 (.list) |
| :--- | :--- | :--- | ---: | :---: |
| **`geoip-cn`** | 🇨🇳 中国大陆三大运营商 IPv4/IPv6 权威网段 | 上游: Loyalsoldier/geoip (Country.mmdb) | `5,576` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-cn.list) |
| **`geoip-google`** | 🔍 Google 官方全网 IPv4/IPv6 网段 | 上游: Loyalsoldier/geoip (Country.mmdb) | `6,733` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-google.list) |
| **`geoip-telegram`** | ✈️ Telegram 电报官方数据中心网段 | 上游: Loyalsoldier/geoip (Country.mmdb) | `12` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-telegram.list) |
| **`geoip-twitter`** | 🐦 Twitter / X 官方数据中心网段 | 上游: Loyalsoldier/geoip (Country.mmdb) | `20` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-twitter.list) |
| **`geoip-facebook`** | 📘 Meta / Facebook 官方数据中心网段 | 上游: Loyalsoldier/geoip (Country.mmdb) | `124` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-facebook.list) |
| **`geoip-gfw`** | 🧱 GFW 投毒 IP 与伪造靶心网段拦截 | 上游: pmkol/easymosdns | `302` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-gfw.list) |
| **`geoip-private`** | 🔒 局域网私有保留 IP 网段 | 上游: Loyalsoldier/geoip (Country.mmdb) | `35` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-private.list) |
| **`geoip-stream`** | 📻 流媒体服务 IP 网段 (skk ip/stream, 主体 Netflix Open Connect) | 上游: ruleset.skk.moe | `19` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-stream.list) |
| **`geoip-apple`** | 🍏 Apple 苹果服务官方 IP 网段 | 上游: ruleset.skk.moe | `10` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-apple.list) |
| **`geoip-ai`** | 🤖 全球主流 AI 服务 IP 与 ASN 网段合集 (skk ip/ai, 含 ChatGPT Voice + AS399358) | 上游: ruleset.skk.moe | `856` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-ai.list) |
| **`geoip-custom-direct`** | 📌 本地自定义直连 IP 地址网段 | 用户本地规则: rules/Custom_Direct_IP.txt | `4` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-custom-direct.list) |
| **`geoip-custom-dns`** | 📌 本地自定义 DNS 解析 IP 地址 | 用户本地规则: rules/Custom_DNS_IP.txt | `34` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-custom-dns.list) |
| **`geoip-iptv-!cn`** | IPTV 境外直播与流媒体 IP 节点 | 上游: marcuccilli/gary · marcuccilli/Cathy | `216` | [📥 LIST](https://raw.githubusercontent.com/wuiiled/Wuiiled_Setup/loon/rules/geoip/geoip-iptv-!cn.list) |

---

<div align="center">

[🏠 返回主仓库](https://github.com/wuiiled/Wuiiled_Setup) · [⭐ Star 支持](https://github.com/wuiiled/Wuiiled_Setup)

</div>
