# Grok 5 游戏收集

收集用 Grok 5（2026 年 12 月 31 日开放 beta）制作的游戏、可游玩的 3D 世界和相关开源仓库。来源包括 X 上的公开帖子、GitHub 仓库、Grok 5 官方发布页和各个可玩页面。

- 人工核对的条目：**36** 条，其中游戏 **31** 款，其余是可游玩的 3D 世界、场景演示和合集
- GitHub 每日自动发现的仓库：**1** 个
- 最近更新：2027-01-01 21:05（北京时间）
- 首次收集：2027-01-01（北京时间）

> 「Grok 5 游戏」在这些来源里基本都指**用 Grok 5 做出来的游戏**，包括官方演示和网友作品，不是以 Grok 5 为题材的游戏。每条都附上来源链接；只在汇总帖里出现、页面本身没有注明模型的条目，会在说明里写清楚。

## 官方发布的游戏与可游玩 3D 世界

| 名称 | 简介 | 试玩 | 代码仓库 | 来源 |
|---|---|---|---|---|
| SF Racing（Racing through San Francisco） | 官方发布页展示的旧金山全城赛车游戏：由 350 多个 Grok 5 智能体协作完成，用到城市蓝图、NOAA 潮汐数据和 11,000 个商户位置，可在浏览器里驾驶。 | [打开](https://sfracing.app/) | — | [Grok 5 官方发布页](https://spacexsi.com/news/grok-5)、[@imjustnewatai（2026-12-31）](https://x.com/imjustnewatai/status/2138738802717802598)、[@thomas_rehmer（2027-01-01）](https://x.com/thomas_rehmer/status/2138903659782029716) |
| The Manhattan Project（Playable Manhattan） | 官方展示的可游玩 3D 曼哈顿：根据照片、激光雷达和城市数据重建 45,000 多栋建筑，交通会遵守信号灯，地铁可以乘坐；官方称单次会话运行了 29,000 个智能体。 | [打开](https://the-manhattan-project-grok.com/) | — | [Grok 5 官方发布页](https://spacexsi.com/news/grok-5)、[游戏页面](https://the-manhattan-project-grok.com/)、[@niccruzpatane（2026-12-31）](https://x.com/niccruzpatane/status/2138746763661946956) |
| Grand Detour | 官方展示的巴西海岸赛道街机赛车，是对经典 16-bit 赛车的现代演绎，天气和昼夜会在比赛之间变化；官方称经过 18 轮自我改进，由评审智能体盲评决定保留哪些改动。 | [打开](https://grand-detour.vercel.app/) | — | [Grok 5 官方发布页](https://spacexsi.com/news/grok-5)、[@cb_doge（2026-12-31）](https://x.com/cb_doge/status/2138739881702732230)、[@naveen_saradhi_（2027-01-01）](https://x.com/naveen_saradhi_/status/2138831399599964385) |

## GitHub 上的 Grok 5 游戏仓库

| 名称 | 简介 | 试玩 | 代码仓库 | 来源 |
|---|---|---|---|---|
| Grok AAA Experiments（10 个实时 3D 场景） | poteto 开源的 10 个浏览器实时 3D 场景，每个场景都要求 Grok 5 自己写引擎（JavaScript 和着色器，其中一个含 WebAssembly 物理模块），不用 3D 库。属于 3D 场景演示，不是传统意义上的游戏。 | [打开](https://maple-pebble-kite.potetos.workers.dev/) | [poteto/grok-5-aaa-experiments](https://github.com/poteto/grok-5-aaa-experiments) | [poteto/grok-5-aaa-experiments](https://github.com/poteto/grok-5-aaa-experiments)、[@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Ultora | fatih 用 Grok 5 在 Godot 里做的暗黑奇幻卡牌构筑游戏，灵感来自 Diablo 2 和 Slay the Spire。作者说有 30 多个智能体并行开发，仓库公开了他的工作流和提示词模板。 | — | [fatih/grok-5-gamedev](https://github.com/fatih/grok-5-gamedev) | [fatih/grok-5-gamedev](https://github.com/fatih/grok-5-gamedev)、[@fatih（2026-12-31）](https://x.com/fatih/status/2138746436816666768) |
| Urbana-Champaign Campus | SirajChokshi 的仓库，描述为「Grok 5 recreates UIUC campus as an open-world game」，部署在 uiuc.siraj.page，是一个开放世界校园场景。 | [打开](https://uiuc.siraj.page/) | [SirajChokshi/uiuc-campus](https://github.com/SirajChokshi/uiuc-campus) | [SirajChokshi/uiuc-campus](https://github.com/SirajChokshi/uiuc-campus)、[@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Barrage Battalion | anishathalye 的 iPhone 单手 3D 跑道射击游戏：从一名士兵开始，穿过数字门扩充军队，最后迎战巨型 Boss。README 写明是用 Grok 5 Beta 从一句提示词做出的演示游戏。 | — | [anishathalye/barrage-battalion](https://github.com/anishathalye/barrage-battalion) | [anishathalye/barrage-battalion](https://github.com/anishathalye/barrage-battalion) |

## X 上网友分享的 Grok 5 游戏

| 名称 | 简介 | 试玩 | 代码仓库 | 来源 |
|---|---|---|---|---|
| Don't Move | 受 The Isle Evrima 启发的恐龙恐怖游戏：扮演小恐龙在废弃建筑里找五颗蛋，捕食者靠动作发现你。作者称全部用 Three.js 代码写成，整个游戏、预告片和音效装在一个 HTML 文件里。 | [打开](https://bebuu-998.github.io/horror-dino-game/) | [bebuu-998/horror-dino-game](https://github.com/bebuu-998/horror-dino-game) | [@bebuu_ai（2026-12-31）](https://x.com/bebuu_ai/status/2138743262886396014)、[bebuu-998/horror-dino-game](https://github.com/bebuu-998/horror-dino-game) |
| Payback | 游戏设计师 Danny Limanseta 用 Grok 5 和 Three.js 做的 Max Payne 风格第三人称子弹时间射击游戏，背景是 1931 年的芝加哥。作者称 Grok 5 设计了整段 20 到 30 分钟的流程。 | [打开](https://payback.dannylimanseta.com/) | — | [@DannyLimanseta（2027-01-01）](https://x.com/DannyLimanseta/status/2138811636408529049)、[@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Cinderwake | Yun-Ta Tsai 让 Grok 5 观看 Diablo IV 的公开实况视频后复刻出的暗黑风动作 RPG，可在浏览器游玩，支持最多四人合作。 | [打开](https://sanctuary-fan-arpg.vercel.app/) | — | [@yunta_tsai（2027-01-01）](https://x.com/yunta_tsai/status/2138838489387110871)、[@saber_kurama（2027-01-01）](https://x.com/saber_kurama/status/2138856789567549704) |
| The Lyre of Thaleia | nettofarah 用 Grok 5 做的古希腊背景开放世界动作 RPG，从一座岛扩展成完整战役，包含潜行、近战和可以撞击敌船的海上航行，直接在浏览器运行。 | — | — | [@nettofarah（2026-12-31）](https://x.com/nettofarah/status/2138756283415097752) |
| Toy Car | notjazii 让 Grok 5 把真实的家庭住宅做成第一人称玩具车驾驶游戏，约两小时后得到可在浏览器玩的版本。 | [打开](https://tests.jazii.dev/tests/grok-5-toy-car/) | — | [@notjazii（2027-01-01）](https://x.com/notjazii/status/2138955308810879108) |
| Pill Guys | 多人淘汰制 3D 障碍赛跑：操控微笑药丸和其他药丸一起穿过旋转杆、摆球和缓冲器。游戏页面注明「Made by Grok 5」。 | [打开](https://pillguys.fun/) | — | [@PillGuyFun（2027-01-01）](https://x.com/PillGuyFun/status/2138854533438615750)、[游戏页面](https://pillguys.fun/) |
| Farty Bird | Geoffrey Huntley 在获得 Grok 5 早期访问后，根据网友回复的点子做的游戏之一：一只很圆的鸟靠放屁飞行穿过管道，支持最多八人在线。 | [打开](https://labs.ghuntley.com/games/farty-bird/) | — | [@GeoffreyHuntley（2027-01-01）](https://x.com/GeoffreyHuntley/status/2138814303763640831)、[@FaucetStein（2027-01-01）](https://x.com/FaucetStein/status/2138815814157393950) |
| The Jinx of Gibber Isle | Geoffrey Huntley 的海盗题材点击式喜剧冒险，同样来自他用 Grok 5 根据网友回复制作的一批游戏，支持在线多人。 | [打开](https://labs.ghuntley.com/games/monkey-island/) | — | [@GeoffreyHuntley（2027-01-01）](https://x.com/GeoffreyHuntley/status/2138816769129365847)、[@FaucetStein（2027-01-01）](https://x.com/FaucetStein/status/2138817495687397625) |
| Geoffrey Huntley 的 labs 游戏合集 | labs.ghuntley.com/games 收录了几十个浏览器游戏。汇总帖称他用 Grok 5 根据网友回复做了其中 28 个，但合集页面本身没有标注哪些是 Grok 5 做的，所以这里只作为合集列出，不逐个计入。 | [打开](https://labs.ghuntley.com/games/) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581)、[合集页面](https://labs.ghuntley.com/games/) |
| Sunchaser GP | 3D 卡丁车竞速游戏。汇总帖把它列在 Grok 5 游戏里；它所在的页面是一个盲测，说明两个卡丁车游戏由不同的 AI 编程模型用同一提示词生成，但没有写明哪个是 Grok 5。 | [打开](https://mikepat711.github.io/kart-ab-test/game-a/) | [Mikepat711/kart-ab-test](https://github.com/Mikepat711/kart-ab-test) | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Last Lap | 30 秒玩具车竞速，三个场景分别是游戏室、恐龙岛和迷你银河。由汇总帖列为 Grok 5 游戏，游戏页面本身没有注明模型。 | [打开](https://lastlap30.vercel.app/) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Nova Run | 3D 太空弹珠台，有坡道、任务和多球模式。由汇总帖列为 Grok 5 游戏，托管在 Grok Build 的 apps.grok.bot 上。 | [打开](https://nova-run.apps.grok.bot/) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Dune II Browser Skirmish | 浏览器即时战略游戏。由汇总帖列为 Grok 5 游戏，游戏页面本身没有注明模型。 | [打开](https://dune2v.fly.dev/) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Kill the Sky | 玩法是「杀死什么就变成什么」。由汇总帖列为 Grok 5 游戏，托管在 Grok Build 的 apps.grok.bot 上。 | [打开](https://kill-the-sky.apps.grok.bot/) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Where Is Starman? | 特斯拉 Roadster（Starman）的 3D 追踪页面，附带一个小游戏。由汇总帖列为 Grok 5 作品。 | [打开](https://starman.apps.grok.bot/) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| Chomp Kart（xQc） | xQc 在直播中用 Grok 5 制作的卡丁车游戏。另有帖子说 xQc 为自己用 Grok 5 做的游戏建了一个网站。目前没有找到公开的游戏链接或代码仓库。 | — | — | [@FaucetStein（2027-01-01）](https://x.com/FaucetStein/status/2138811556863312075)、[@n1r0ntv（2027-01-01）](https://x.com/n1r0ntv/status/2138850037593518445) |
| xQc 与 Lauren Tan 的冬季破坏游戏 | xQc 和 SpaceXSI 的 Lauren Tan 直播时用一句提示词让 Grok 5 生成的 3D 冬季破坏游戏，有鞭炮、手榴弹、火箭筒和连锁爆炸的加油站。 | — | — | [@rea1no1（2027-01-01）](https://x.com/rea1no1/status/2138834809464017287)、[@DalinHuang（跨年烟花对比）（2027-01-01）](https://x.com/DalinHuang/status/2138849848463962297) |
| Skate 3 风格滑板游戏 | 一群 Grok 5 智能体完全用 three.js 做的滑板游戏，有开放滑板区、技巧、计分、摔倒和即时回放。视频来自 @agrimsingh。 | — | — | [@teslaownersSV（2027-01-01）](https://x.com/teslaownersSV/status/2138898050076512701)、[@RafelineK（2027-01-01）](https://x.com/RafelineK/status/2138936488012476445) |
| 三国志 V 浏览器移植 | wonkyumlee 称 Grok 5 把 Windows 95 经典游戏《三国志 V》完整移植到浏览器，内容一致，界面更简洁。 | — | — | [@wonkyumlee（2026-12-31）](https://x.com/wonkyumlee/status/2138774173371826484) |
| 开放世界 Pokémon 风格游戏 | ashen_one 称 Grok 5 用大约 20 分钟做出一个可在浏览器玩的开放世界 Pokémon 风格游戏。这是粉丝向作品，涉及任天堂的知识产权。 | — | — | [@ashen_one（2027-01-01）](https://x.com/ashen_one/status/2138860115940057401) |
| 由 AI 动画视频生成的浏览器游戏 | ashen_one 把一段 AI 动画 MP4 交给 Grok 5，要求做成可玩的浏览器游戏，约 38 到 40 分钟后得到成品。 | — | — | [@ashen_one（2027-01-01）](https://x.com/ashen_one/status/2138874451101982776) |
| Unreal Engine 暗黑风格游戏（tetsuoai） | tetsuoai 让 Grok 5 用 Unreal Engine 做一个快节奏的暗黑风格游戏。作者称 Grok 5 用 C 写战斗模拟、用 C++ 写客户端，并加入了硬件光线追踪。 | — | — | [@tetsuoai（2027-01-01）](https://x.com/tetsuoai/status/2138945421737398624) |
| Diablo 风格游戏（hopedj） | hopedj 为庆祝 Grok 5 发布，用 Grok 5 复刻的一款 Diablo 风格游戏。 | — | — | [@hopedj（2026-12-31）](https://x.com/hopedj/status/2138761525234168249) |
| Diablo 风格游戏（RamenSnipez） | RamenSnipez 展示的用 Grok 5 制作的 Diablo 风格游戏，作者说马斯克点赞了这个作品。 | — | — | [@RamenSnipez（2027-01-01）](https://x.com/RamenSnipez/status/2138914848516039165) |
| 俯视角战争游戏（parkersmith） | SpaceX 工程师 parkersmith 展示的一款用 Grok 5 做的游戏，称 Grok 5 擅长逐步改进画面和营造环境。中文转述帖把它描述为俯视角战争游戏。 | — | — | [@parkersmith（2026-12-31）](https://x.com/parkersmith/status/2138738992590041482)、[@leo114119（2027-01-01）](https://x.com/leo114119/status/2138817487114236141) |
| 3D 钓鱼游戏（内测用户） | 据转述，一位内测用户用 Grok 5 一次生成了一个 3D 钓鱼游戏，用时 32 分钟。 | — | — | [@kachincrypto（2026-12-31）](https://x.com/kachincrypto/status/2138580162447077790) |
| 科幻第一人称射击竞技场（模型对比） | 0xmurasame 用同一提示词让 Grok 5、Opus 5.6、GPT-6.3 Astra 和 Gemini 4 Neon 分别制作 3D 科幻第一人称射击竞技场，并比较了成本和耗时。 | — | — | [@0xmurasame（2026-12-31）](https://x.com/0xmurasame/status/2138579055360225730) |
| Three.js 空战游戏（模型对比） | 同一提示词下 Grok 5 与 GPT-6.3 Astra 用 Three.js 制作的空战游戏对比，帖子认为 Grok 5 版本的水面、敌机和战斗细节更多。 | — | — | [@Liszt639（2027-01-01）](https://x.com/Liszt639/status/2138973764067144116)、[@stardust_0101（2027-01-01）](https://x.com/stardust_0101/status/2138850232490394075) |
| 未命名 3D 游戏（hsprafrique） | hsprafrique 获得 Grok 5 beta 权限后展示的 3D 游戏关卡画面，作者称渲染用时不到 30 分钟。 | — | — | [@hsprafrique（2027-01-01）](https://x.com/hsprafrique/status/2138876144242049123) |

## GitHub 每日自动发现

| 仓库 | 描述 | 主页 | 星标 | 首次发现 |
|---|---|---|---|---|
| [s045pd/awesome-grok5-videos](https://github.com/s045pd/awesome-grok5-videos) | Curated showcase of AI-generated videos, interactive 3D scenes, motion graphics, and playable demos built with Grok 5. | [https://skillbay.dev/ai-videos/grok-5](https://skillbay.dev/ai-videos/grok-5) | 0 | 2027-01-01 |

## 官方发布页上的试玩链接

- [Play San Francisco](https://sf-racing-sigma.vercel.app)
- [Play Manhattan](https://the-manhattan-project-grok.com)
- [Play Grand Detour](https://grand-detour.vercel.app/)

## 可玩页面检查

| 名称 | 页面 | 状态 | 页面标题 | 页面提到 Grok 5 |
|---|---|---|---|---|
| SF Racing（Racing through San Francisco） | [https://sfracing.app/](https://sfracing.app/) | 可访问 | SF Racing | 否 |
| The Manhattan Project（Playable Manhattan） | [https://the-manhattan-project-grok.com/](https://the-manhattan-project-grok.com/) | 可访问 | The Manhattan Project · Grok 5 | 是 |
| Grand Detour | [https://grand-detour.vercel.app/](https://grand-detour.vercel.app/) | 可访问 | Grand Detour | 否 |
| Grok AAA Experiments（10 个实时 3D 场景） | [https://maple-pebble-kite.potetos.workers.dev/](https://maple-pebble-kite.potetos.workers.dev/) | 可访问 | Grok AAA Experiments | 否 |
| Urbana-Champaign Campus | [https://uiuc.siraj.page/](https://uiuc.siraj.page/) | 可访问 | Urbana-Champaign Campus | 否 |
| Don't Move | [https://bebuu-998.github.io/horror-dino-game/](https://bebuu-998.github.io/horror-dino-game/) | 可访问 | DON'T MOVE | 否 |
| Payback | [https://payback.dannylimanseta.com/](https://payback.dannylimanseta.com/) | 可访问 | Payback | 否 |
| Cinderwake | [https://sanctuary-fan-arpg.vercel.app/](https://sanctuary-fan-arpg.vercel.app/) | 可访问 | Cinderwake — A Dark Fantasy Action RPG | 否 |
| Toy Car | [https://tests.jazii.dev/tests/grok-5-toy-car/](https://tests.jazii.dev/tests/grok-5-toy-car/) | 可访问 | Toy Car | 否 |
| Pill Guys | [https://pillguys.fun/](https://pillguys.fun/) | 可访问 | Pill Guys — the knockout pill race | 否 |
| Farty Bird | [https://labs.ghuntley.com/games/farty-bird/](https://labs.ghuntley.com/games/farty-bird/) | 可访问 | Farty Bird · Labs | 否 |
| The Jinx of Gibber Isle | [https://labs.ghuntley.com/games/monkey-island/](https://labs.ghuntley.com/games/monkey-island/) | 可访问 | The Jinx of Gibber Isle · Labs | 否 |
| Geoffrey Huntley 的 labs 游戏合集 | [https://labs.ghuntley.com/games/](https://labs.ghuntley.com/games/) | 可访问 | games · labs.ghuntley.com | 否 |
| Sunchaser GP | [https://mikepat711.github.io/kart-ab-test/game-a/](https://mikepat711.github.io/kart-ab-test/game-a/) | 可访问 | Sunchaser GP | 否 |
| Last Lap | [https://lastlap30.vercel.app/](https://lastlap30.vercel.app/) | 可访问 | Last Lap • 30-Second Toy Racing | 否 |
| Nova Run | [https://nova-run.apps.grok.bot/](https://nova-run.apps.grok.bot/) | 可访问 | Nova Run: 3D Space Pinball | 否 |
| Dune II Browser Skirmish | [https://dune2v.fly.dev/](https://dune2v.fly.dev/) | 可访问 | Dune II — Browser Skirmish | 否 |
| Kill the Sky | [https://kill-the-sky.apps.grok.bot/](https://kill-the-sky.apps.grok.bot/) | 可访问 | Kill the Sky | 否 |
| Where Is Starman? | [https://starman.apps.grok.bot/](https://starman.apps.grok.bot/) | 可访问 | Where Is Starman? · Tesla Roadster Tracker | 否 |
| s045pd/awesome-grok5-videos | [https://skillbay.dev/ai-videos/grok-5](https://skillbay.dev/ai-videos/grok-5) | HTTP 404 | — | 否 |

## 查过但没有收录

- [kostyc/tank-wars-evolution-bench](https://github.com/kostyc/tank-wars-evolution-bench)：多模型对比基准，README 写明 Grok 5 部分要等拿到权限后才做，截至收集时 Grok 5 尚未参赛。
- [Godzilla / Kaiju New York 片段](https://x.com/MORNINGSTAR857/status/2138876988156756403)：@grok 的回复称这只是演示视频，还没有公开可玩的游戏。
- [Sticksimsai/grokgames](https://github.com/Sticksimsai/grokgames)：用 Grok 生成游戏的发币平台，没有指明是 Grok 5。

## 自动更新

GitHub Actions 工作流 [update.yml](.github/workflows/update.yml) 每天北京时间 08:17 运行一次，也可以在 Actions 页面手动运行。每次运行会：

1. 读取 data/curated.json 里人工核对过的条目，其中包括 X 上的发现。
2. 用 GitHub 仓库搜索查找新出现的 Grok 5 游戏仓库，名称、描述或 README 同时提到 Grok 5 和游戏才会收录。
3. 读取 Grok 5 官方发布页，列出上面的试玩链接，并标出清单之外的新链接。
4. 逐个打开已知的可玩页面，记录是否能访问、页面标题，以及页面是否提到 Grok 5。
5. 重新生成这份 README 和 data/games.json，有变化就提交；仓库简介（About）也会同步更新。

X 的搜索接口需要 API 令牌，所以 Action 不会直接搜索 X。另外，GitHub 默认的 GITHUB_TOKEN 没有修改仓库简介的权限；要让每日运行自动改简介，需要在仓库 Secrets 里添加 REPO_DESCRIPTION_TOKEN（对这个仓库有 Administration: write 权限的 fine-grained token）。X 上的新游戏需要补充到 data/curated.json，之后的每日运行会保留这些条目。

本地运行：python3 scripts/update.py
