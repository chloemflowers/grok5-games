# Grok 5 游戏收集

NorGamer：[https://norgamer.com/](https://norgamer.com/)

收集用 Grok 5（2026 年 12 月 31 日开放 beta）制作的游戏、可游玩的 3D 世界和相关开源仓库。来源包括 X 上的公开帖子、GitHub 仓库、Grok 5 官方发布页、各个可玩页面，以及 LINUX DO 上的相关讨论。

- 人工核对的条目：**36** 条，其中游戏 **31** 款，其余是可游玩的 3D 世界、场景演示和合集
- GitHub 每日自动发现的仓库：**5** 个
- 每日通过 Keenable 在 X 上自动发现的帖子：**12** 条
- 最近更新：2027-01-02 14:46（北京时间）
- 首次收集：2027-01-01（北京时间）

预览图：下面的表格里有 **40** 条带图片或视频截图，点图片可以打开游戏页面或原帖。标注「视频截图」的是原帖视频里的一帧，GitHub 不能直接播放外部视频，点图可以去原帖看视频。

> 「Grok 5 游戏」在这些来源里基本都指**用 Grok 5 做出来的游戏**，包括官方演示和网友作品，不是以 Grok 5 为题材的游戏。每条都附上来源链接；只在汇总帖里出现、页面本身没有注明模型的条目，会在说明里写清楚。

## 官方发布的游戏与可游玩 3D 世界

| 预览 | 名称 | 简介 | 试玩 | 代码仓库 | 来源 |
|---|---|---|---|---|---|
| <a href="https://norgamer.com/zh/game/sf-racing"><img src="assets/previews/sf-racing.jpg" width="240" alt="预览"></a> | SF Racing（Racing through San Francisco） | 官方发布页展示的旧金山全城赛车游戏：由 350 多个 Grok 5 智能体协作完成，用到城市蓝图、NOAA 潮汐数据和 11,000 个商户位置，可在浏览器里驾驶。 | [打开](https://norgamer.com/zh/game/sf-racing) | — | [Grok 5 官方发布页](https://spacexsi.com/news/grok-5)、[@imjustnewatai（2026-12-31）](https://x.com/imjustnewatai/status/2138738802717802598)、[@thomas_rehmer（2027-01-01）](https://x.com/thomas_rehmer/status/2138903659782029716) |
| <a href="https://norgamer.com/zh/game/manhattan-project"><img src="assets/previews/manhattan-project.jpg" width="240" alt="预览"></a> | The Manhattan Project（Playable Manhattan） | 官方展示的可游玩 3D 曼哈顿：根据照片、激光雷达和城市数据重建 45,000 多栋建筑，交通会遵守信号灯，地铁可以乘坐；官方称单次会话运行了 29,000 个智能体。 | [打开](https://norgamer.com/zh/game/manhattan-project) | — | [Grok 5 官方发布页](https://spacexsi.com/news/grok-5)、[游戏页面](https://norgamer.com/zh/game/manhattan-project)、[@niccruzpatane（2026-12-31）](https://x.com/niccruzpatane/status/2138746763661946956) |
| <a href="https://norgamer.com/zh/game/grand-detour"><img src="assets/previews/grand-detour.jpg" width="240" alt="预览"></a> | Grand Detour | 官方展示的巴西海岸赛道街机赛车，是对经典 16-bit 赛车的现代演绎，天气和昼夜会在比赛之间变化；官方称经过 18 轮自我改进，由评审智能体盲评决定保留哪些改动。 | [打开](https://norgamer.com/zh/game/grand-detour) | — | [Grok 5 官方发布页](https://spacexsi.com/news/grok-5)、[@cb_doge（2026-12-31）](https://x.com/cb_doge/status/2138739881702732230)、[@naveen_saradhi_（2027-01-01）](https://x.com/naveen_saradhi_/status/2138831399599964385) |

## GitHub 上的 Grok 5 游戏仓库

| 预览 | 名称 | 简介 | 试玩 | 代码仓库 | 来源 |
|---|---|---|---|---|---|
| <a href="https://maple-pebble-kite.potetos.workers.dev/"><img src="assets/previews/aaa-experiments.jpg" width="240" alt="预览"></a> | Grok AAA Experiments（10 个实时 3D 场景） | poteto 开源的 10 个浏览器实时 3D 场景，每个场景都要求 Grok 5 自己写引擎（JavaScript 和着色器，其中一个含 WebAssembly 物理模块），不用 3D 库。属于 3D 场景演示，不是传统意义上的游戏。 | [打开](https://maple-pebble-kite.potetos.workers.dev/) | [poteto/grok-5-aaa-experiments](https://github.com/poteto/grok-5-aaa-experiments) | [poteto/grok-5-aaa-experiments](https://github.com/poteto/grok-5-aaa-experiments)、[@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| <a href="https://github.com/fatih/grok-5-gamedev"><img src="assets/previews/ultora.jpg" width="240" alt="预览"></a> | Ultora | fatih 用 Grok 5 在 Godot 里做的暗黑奇幻卡牌构筑游戏，灵感来自 Diablo 2 和 Slay the Spire。作者说有 30 多个智能体并行开发，仓库公开了他的工作流和提示词模板。 | — | [fatih/grok-5-gamedev](https://github.com/fatih/grok-5-gamedev) | [fatih/grok-5-gamedev](https://github.com/fatih/grok-5-gamedev)、[@fatih（2026-12-31）](https://x.com/fatih/status/2138746436816666768) |
| — | Urbana-Champaign Campus | SirajChokshi 的仓库，描述为「Grok 5 recreates UIUC campus as an open-world game」，部署在 uiuc.siraj.page，是一个开放世界校园场景。 | [打开](https://norgamer.com/zh/game/uiuc-campus) | [SirajChokshi/uiuc-campus](https://github.com/SirajChokshi/uiuc-campus) | [SirajChokshi/uiuc-campus](https://github.com/SirajChokshi/uiuc-campus)、[@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| <a href="https://github.com/anishathalye/barrage-battalion"><img src="assets/previews/barrage-battalion.gif" width="240" alt="预览"></a> | Barrage Battalion | anishathalye 的 iPhone 单手 3D 跑道射击游戏：从一名士兵开始，穿过数字门扩充军队，最后迎战巨型 Boss。README 写明是用 Grok 5 Beta 从一句提示词做出的演示游戏。 | — | [anishathalye/barrage-battalion](https://github.com/anishathalye/barrage-battalion) | [anishathalye/barrage-battalion](https://github.com/anishathalye/barrage-battalion) |

## X 上网友分享的 Grok 5 游戏

| 预览 | 名称 | 简介 | 试玩 | 代码仓库 | 来源 |
|---|---|---|---|---|---|
| <a href="https://x.com/bebuu_ai/status/2138743262886396014"><img src="assets/previews/dont-move.jpg" width="240" alt="预览"></a><br>视频截图 | Don't Move | 受 The Isle Evrima 启发的恐龙恐怖游戏：扮演小恐龙在废弃建筑里找五颗蛋，捕食者靠动作发现你。作者称全部用 Three.js 代码写成，整个游戏、预告片和音效装在一个 HTML 文件里。 | [打开](https://norgamer.com/zh/game/dont-move) | [bebuu-998/horror-dino-game](https://github.com/bebuu-998/horror-dino-game) | [@bebuu_ai（2026-12-31）](https://x.com/bebuu_ai/status/2138743262886396014)、[bebuu-998/horror-dino-game](https://github.com/bebuu-998/horror-dino-game) |
| <a href="https://x.com/DannyLimanseta/status/2138811636408529049"><img src="assets/previews/payback.jpg" width="240" alt="预览"></a><br>视频截图 | Payback | 游戏设计师 Danny Limanseta 用 Grok 5 和 Three.js 做的 Max Payne 风格第三人称子弹时间射击游戏，背景是 1931 年的芝加哥。作者称 Grok 5 设计了整段 20 到 30 分钟的流程。 | [打开](https://norgamer.com/zh/game/payback) | — | [@DannyLimanseta（2027-01-01）](https://x.com/DannyLimanseta/status/2138811636408529049)、[@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| <a href="https://norgamer.com/zh/game/cinderwake"><img src="assets/previews/cinderwake.jpg" width="240" alt="预览"></a> | Cinderwake | Yun-Ta Tsai 让 Grok 5 观看 Diablo IV 的公开实况视频后复刻出的暗黑风动作 RPG，可在浏览器游玩，支持最多四人合作。 | [打开](https://norgamer.com/zh/game/cinderwake) | — | [@yunta_tsai（2027-01-01）](https://x.com/yunta_tsai/status/2138838489387110871)、[@saber_kurama（2027-01-01）](https://x.com/saber_kurama/status/2138856789567549704) |
| <a href="https://x.com/nettofarah/status/2138756283415097752"><img src="assets/previews/lyre-of-thaleia.jpg" width="240" alt="预览"></a><br>视频截图 | The Lyre of Thaleia | nettofarah 用 Grok 5 做的古希腊背景开放世界动作 RPG，从一座岛扩展成完整战役，包含潜行、近战和可以撞击敌船的海上航行，直接在浏览器运行。 | — | — | [@nettofarah（2026-12-31）](https://x.com/nettofarah/status/2138756283415097752) |
| <a href="https://x.com/notjazii/status/2138955308810879108"><img src="assets/previews/toy-car.jpg" width="240" alt="预览"></a><br>视频截图 | Toy Car | notjazii 让 Grok 5 把真实的家庭住宅做成第一人称玩具车驾驶游戏，约两小时后得到可在浏览器玩的版本。 | [打开](https://norgamer.com/zh/game/toy-car) | — | [@notjazii（2027-01-01）](https://x.com/notjazii/status/2138955308810879108) |
| <a href="https://norgamer.com/zh/game/pill-guys"><img src="assets/previews/pill-guys.jpg" width="240" alt="预览"></a> | Pill Guys | 多人淘汰制 3D 障碍赛跑：操控微笑药丸和其他药丸一起穿过旋转杆、摆球和缓冲器。游戏页面注明「Made by Grok 5」。 | [打开](https://norgamer.com/zh/game/pill-guys) | — | [@PillGuyFun（2027-01-01）](https://x.com/PillGuyFun/status/2138854533438615750)、[游戏页面](https://norgamer.com/zh/game/pill-guys) |
| <a href="https://x.com/GeoffreyHuntley/status/2138814303763640831"><img src="assets/previews/farty-bird.jpg" width="240" alt="预览"></a><br>视频截图 | Farty Bird | Geoffrey Huntley 在获得 Grok 5 早期访问后，根据网友回复的点子做的游戏之一：一只很圆的鸟靠放屁飞行穿过管道，支持最多八人在线。 | [打开](https://norgamer.com/zh/game/farty-bird) | — | [@GeoffreyHuntley（2027-01-01）](https://x.com/GeoffreyHuntley/status/2138814303763640831)、[@FaucetStein（2027-01-01）](https://x.com/FaucetStein/status/2138815814157393950) |
| <a href="https://x.com/GeoffreyHuntley/status/2138816769129365847"><img src="assets/previews/gibber-isle.jpg" width="240" alt="预览"></a><br>视频截图 | The Jinx of Gibber Isle | Geoffrey Huntley 的海盗题材点击式喜剧冒险，同样来自他用 Grok 5 根据网友回复制作的一批游戏，支持在线多人。 | [打开](https://norgamer.com/zh/game/gibber-isle) | — | [@GeoffreyHuntley（2027-01-01）](https://x.com/GeoffreyHuntley/status/2138816769129365847)、[@FaucetStein（2027-01-01）](https://x.com/FaucetStein/status/2138817495687397625) |
| — | Geoffrey Huntley 的 labs 游戏合集 | labs.ghuntley.com/games 收录了几十个浏览器游戏。汇总帖称他用 Grok 5 根据网友回复做了其中 28 个，但合集页面本身没有标注哪些是 Grok 5 做的，所以这里只作为合集列出，不逐个计入。 | [打开](https://labs.ghuntley.com/games/) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581)、[合集页面](https://labs.ghuntley.com/games/) |
| — | Sunchaser GP | 3D 卡丁车竞速游戏。汇总帖把它列在 Grok 5 游戏里；它所在的页面是一个盲测，说明两个卡丁车游戏由不同的 AI 编程模型用同一提示词生成，但没有写明哪个是 Grok 5。 | [打开](https://norgamer.com/zh/game/sunchaser-gp) | [Mikepat711/kart-ab-test](https://github.com/Mikepat711/kart-ab-test) | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| <a href="https://norgamer.com/zh/game/last-lap"><img src="assets/previews/last-lap.jpg" width="240" alt="预览"></a> | Last Lap | 30 秒玩具车竞速，三个场景分别是游戏室、恐龙岛和迷你银河。由汇总帖列为 Grok 5 游戏，游戏页面本身没有注明模型。 | [打开](https://norgamer.com/zh/game/last-lap) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| — | Nova Run | 3D 太空弹珠台，有坡道、任务和多球模式。由汇总帖列为 Grok 5 游戏，托管在 Grok Build 的 apps.grok.bot 上。 | [打开](https://norgamer.com/zh/game/nova-run) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| <a href="https://norgamer.com/zh/game/dune-ii-skirmish"><img src="assets/previews/dune-ii-skirmish.jpg" width="240" alt="预览"></a> | Dune II Browser Skirmish | 浏览器即时战略游戏。由汇总帖列为 Grok 5 游戏，游戏页面本身没有注明模型。 | [打开](https://norgamer.com/zh/game/dune-ii-skirmish) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| — | Kill the Sky | 玩法是「杀死什么就变成什么」。由汇总帖列为 Grok 5 游戏，托管在 Grok Build 的 apps.grok.bot 上。 | [打开](https://norgamer.com/zh/game/kill-the-sky) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| — | Where Is Starman? | 特斯拉 Roadster（Starman）的 3D 追踪页面，附带一个小游戏。由汇总帖列为 Grok 5 作品。 | [打开](https://norgamer.com/zh/game/starman) | — | [@ElectricRaph 汇总帖（2027-01-01）](https://x.com/ElectricRaph/status/2138963677239824581) |
| <a href="https://x.com/FaucetStein/status/2138811556863312075"><img src="assets/previews/chomp-kart.jpg" width="240" alt="预览"></a> | Chomp Kart（xQc） | xQc 在直播中用 Grok 5 制作的卡丁车游戏。另有帖子说 xQc 为自己用 Grok 5 做的游戏建了一个网站。目前没有找到公开的游戏链接或代码仓库。 | — | — | [@FaucetStein（2027-01-01）](https://x.com/FaucetStein/status/2138811556863312075)、[@n1r0ntv（2027-01-01）](https://x.com/n1r0ntv/status/2138850037593518445) |
| <a href="https://x.com/DalinHuang/status/2138849848463962297"><img src="assets/previews/xqc-winter-destruction.jpg" width="240" alt="预览"></a><br>视频截图 | xQc 与 Lauren Tan 的冬季破坏游戏 | xQc 和 SpaceXSI 的 Lauren Tan 直播时用一句提示词让 Grok 5 生成的 3D 冬季破坏游戏，有鞭炮、手榴弹、火箭筒和连锁爆炸的加油站。 | — | — | [@rea1no1（2027-01-01）](https://x.com/rea1no1/status/2138834809464017287)、[@DalinHuang（跨年烟花对比）（2027-01-01）](https://x.com/DalinHuang/status/2138849848463962297) |
| <a href="https://x.com/teslaownersSV/status/2138898050076512701"><img src="assets/previews/skate-style.jpg" width="240" alt="预览"></a><br>视频截图 | Skate 3 风格滑板游戏 | 一群 Grok 5 智能体完全用 three.js 做的滑板游戏，有开放滑板区、技巧、计分、摔倒和即时回放。视频来自 @agrimsingh。 | — | — | [@teslaownersSV（2027-01-01）](https://x.com/teslaownersSV/status/2138898050076512701)、[@RafelineK（2027-01-01）](https://x.com/RafelineK/status/2138936488012476445) |
| <a href="https://x.com/wonkyumlee/status/2138774173371826484"><img src="assets/previews/rotk-v.jpg" width="240" alt="预览"></a><br>视频截图 | 三国志 V 浏览器移植 | wonkyumlee 称 Grok 5 把 Windows 95 经典游戏《三国志 V》完整移植到浏览器，内容一致，界面更简洁。 | — | — | [@wonkyumlee（2026-12-31）](https://x.com/wonkyumlee/status/2138774173371826484) |
| <a href="https://x.com/ashen_one/status/2138860115940057401"><img src="assets/previews/pokemon-open-world.jpg" width="240" alt="预览"></a><br>视频截图 | 开放世界 Pokémon 风格游戏 | ashen_one 称 Grok 5 用大约 20 分钟做出一个可在浏览器玩的开放世界 Pokémon 风格游戏。这是粉丝向作品，涉及任天堂的知识产权。 | — | — | [@ashen_one（2027-01-01）](https://x.com/ashen_one/status/2138860115940057401) |
| <a href="https://x.com/ashen_one/status/2138874451101982776"><img src="assets/previews/anime-video-to-game.jpg" width="240" alt="预览"></a><br>视频截图 | 由 AI 动画视频生成的浏览器游戏 | ashen_one 把一段 AI 动画 MP4 交给 Grok 5，要求做成可玩的浏览器游戏，约 38 到 40 分钟后得到成品。 | — | — | [@ashen_one（2027-01-01）](https://x.com/ashen_one/status/2138874451101982776) |
| <a href="https://x.com/tetsuoai/status/2138945421737398624"><img src="assets/previews/tetsuoai-diablo-ue.jpg" width="240" alt="预览"></a><br>视频截图 | Unreal Engine 暗黑风格游戏（tetsuoai） | tetsuoai 让 Grok 5 用 Unreal Engine 做一个快节奏的暗黑风格游戏。作者称 Grok 5 用 C 写战斗模拟、用 C++ 写客户端，并加入了硬件光线追踪。 | — | — | [@tetsuoai（2027-01-01）](https://x.com/tetsuoai/status/2138945421737398624) |
| <a href="https://x.com/hopedj/status/2138761525234168249"><img src="assets/previews/hopedj-diablo.jpg" width="240" alt="预览"></a><br>视频截图 | Diablo 风格游戏（hopedj） | hopedj 为庆祝 Grok 5 发布，用 Grok 5 复刻的一款 Diablo 风格游戏。 | — | — | [@hopedj（2026-12-31）](https://x.com/hopedj/status/2138761525234168249) |
| <a href="https://x.com/RamenSnipez/status/2138914848516039165"><img src="assets/previews/ramensnipez-diablo.jpg" width="240" alt="预览"></a><br>视频截图 | Diablo 风格游戏（RamenSnipez） | RamenSnipez 展示的用 Grok 5 制作的 Diablo 风格游戏，作者说马斯克点赞了这个作品。 | — | — | [@RamenSnipez（2027-01-01）](https://x.com/RamenSnipez/status/2138914848516039165) |
| <a href="https://x.com/parkersmith/status/2138738992590041482"><img src="assets/previews/parkersmith-game.jpg" width="240" alt="预览"></a><br>视频截图 | 俯视角战争游戏（parkersmith） | SpaceX 工程师 parkersmith 展示的一款用 Grok 5 做的游戏，称 Grok 5 擅长逐步改进画面和营造环境。中文转述帖把它描述为俯视角战争游戏。 | — | — | [@parkersmith（2026-12-31）](https://x.com/parkersmith/status/2138738992590041482)、[@leo114119（2027-01-01）](https://x.com/leo114119/status/2138817487114236141) |
| — | 3D 钓鱼游戏（内测用户） | 据转述，一位内测用户用 Grok 5 一次生成了一个 3D 钓鱼游戏，用时 32 分钟。 | — | — | [@kachincrypto（2026-12-31）](https://x.com/kachincrypto/status/2138580162447077790) |
| <a href="https://x.com/0xmurasame/status/2138579055360225730"><img src="assets/previews/scifi-fps-arena.jpg" width="240" alt="预览"></a><br>视频截图 | 科幻第一人称射击竞技场（模型对比） | 0xmurasame 用同一提示词让 Grok 5、Opus 5.6、GPT-6.3 Astra 和 Gemini 4 Neon 分别制作 3D 科幻第一人称射击竞技场，并比较了成本和耗时。 | — | — | [@0xmurasame（2026-12-31）](https://x.com/0xmurasame/status/2138579055360225730) |
| <a href="https://x.com/Liszt639/status/2138973764067144116"><img src="assets/previews/air-combat.jpg" width="240" alt="预览"></a><br>视频截图 | Three.js 空战游戏（模型对比） | 同一提示词下 Grok 5 与 GPT-6.3 Astra 用 Three.js 制作的空战游戏对比，帖子认为 Grok 5 版本的水面、敌机和战斗细节更多。 | — | — | [@Liszt639（2027-01-01）](https://x.com/Liszt639/status/2138973764067144116)、[@stardust_0101（2027-01-01）](https://x.com/stardust_0101/status/2138850232490394075) |
| <a href="https://x.com/hsprafrique/status/2138876144242049123"><img src="assets/previews/hsprafrique-aaa.jpg" width="240" alt="预览"></a><br>视频截图 | 未命名 3D 游戏（hsprafrique） | hsprafrique 获得 Grok 5 beta 权限后展示的 3D 游戏关卡画面，作者称渲染用时不到 30 分钟。 | — | — | [@hsprafrique（2027-01-01）](https://x.com/hsprafrique/status/2138876144242049123) |

## X 每日自动发现（经 Keenable 搜索）

这些帖子由每日运行通过 Keenable 网页搜索（site:x.com）找到，按规则筛选为「用 Grok 5 做出的游戏」，并排除了与上面人工核对条目重复的帖子。简介摘自搜索结果摘要，未经人工核对，点开原帖可以确认。

| 预览 | 作者 | 日期 | 搜索摘要 | 原帖 | 首次发现 |
|---|---|---|---|---|---|
| <a href="https://x.com/leerob/status/2138741605595283665"><img src="assets/previews/x-2138741605595283665.jpg" width="240" alt="预览"></a><br>视频截图 | @leerob | 2026-12-31 | I asked Grok 5 to remake Halo 1 and ended up playing it for hours. Then I asked Grok to edit a montage for me. It's crazy that: 1. It built this game from scratch (didn't look at decompiles) 2. It has amazing visuals and sound effects 3. The edit is insanely good I've been pleasantly surprised by Grok 5. It's dramatically better at coding, 3D, games, and has a really nice writing style. We're open | [查看](https://x.com/leerob/status/2138741605595283665) | 2027-01-01 |
| <a href="https://x.com/Baconbrix/status/2138854148850290987"><img src="assets/previews/x-2138854148850290987.jpg" width="240" alt="预览"></a><br>视频截图 | @Baconbrix | 2027-01-01 | I asked Grok 5 to build a game that it would enjoy playing. It built a game about model training where you solve puzzles in esoteric sandboxes, it evals you and rewards your progress by giving you more interesting challenges. This is the first time I've genuinely enjoyed playing and exploring a fully AI-built game/world. Grok 5 feels genuinely clever, like it understands what people find interesti | [查看](https://x.com/Baconbrix/status/2138854148850290987) | 2027-01-01 |
| <a href="https://x.com/Teknium/status/2138915283033268307"><img src="assets/previews/x-2138915283033268307.jpg" width="240" alt="预览"></a><br>视频截图 | @Teknium | 2027-01-01 | A certain unnamed model made this game in like 30 minutes in Hermes + Meshy Plugin, it may be better than Opus 5.6 and Astra at game dev! And you can play it on the browser: [game.teknium.io](https://t.co/oksKfO0UKz) that certain model is called grok-5 for those who wanna know! | [查看](https://x.com/Teknium/status/2138915283033268307) | 2027-01-01 |
| <a href="https://x.com/anishathalye/status/2138740271773094078"><img src="assets/previews/x-2138740271773094078.jpg" width="240" alt="预览"></a><br>视频截图 | @anishathalye | 2026-12-31 | One prompt to Grok 5 Beta: make those fake mobile game ads real. About six hours later: a native iPhone roguelite with 20 levels, 9 bosses, 80 perks, and its own Metal renderer. Tip: use a Grok Build project to put an agent swarm on it. These agents even wrote their own bots to play-test and balance the game. | [查看](https://x.com/anishathalye/status/2138740271773094078) | 2027-01-01 |
| <a href="https://x.com/nonnag/status/2138740880085582235"><img src="assets/previews/x-2138740880085582235.jpg" width="240" alt="预览"></a><br>视频截图 | @nonnag | 2026-12-31 | Grok 5 has been super fun, the team mega cooked! > make an arcade golf game > but it should be a race in real time. not turn-based. > and everyone's wearing rollerskates and jetpacks > and players get rewarded for winning their fistfights | [查看](https://x.com/nonnag/status/2138740880085582235) | 2027-01-01 |
| <a href="https://x.com/Grummz/status/2138811553776586907"><img src="assets/previews/x-2138811553776586907.jpg" width="240" alt="预览"></a><br>视频截图 | @Grummz | 2027-01-01 | # Grummz on X: "Grok 5 looks really good at 3d. No blender, just code, and a custom engine. I’ll say this, that even though I am making an open source engine, that the time for general engines will draw to a close quickly. We’re coming back to the days where a custom engine, designed for the game itself specifically, is going to be better than a general purpose solution. Faster and with unique fea | [查看](https://x.com/Grummz/status/2138811553776586907) | 2027-01-01 |
| <a href="https://x.com/Maxq5xs/status/2139025699138945318"><img src="assets/previews/x-2139025699138945318.jpg" width="240" alt="预览"></a><br>视频截图 | @Maxq5xs | 2027-01-01 | 以前测大模型，能画出一张像样的“鹈鹕骑单车” SVG 就够大伙吹半天了，现在 @CuiMao 用 Grok 5 直接把这梗做成了多人在线游戏‼️🤯 这可玩版直接就端上来了。他原话给得特别高：“现在你完全可以把你的项目放心交给 Grok 5 去创作，因为它的创造力是绝对的 SOTA 级别。” 我很期待正式发布出来 Grok5 到底有多强了！ https://t.co/xamFhgs48i | [查看](https://x.com/Maxq5xs/status/2139025699138945318) | 2027-01-02 |
| <a href="https://x.com/_MaxBlade/status/2139032396557115703"><img src="assets/previews/x-2139032396557115703.jpg" width="240" alt="预览"></a><br>视频截图 | @_MaxBlade | 2027-01-01 | Grok 5 built this entire game in a couple hours. live on stream. zero game engine, in the browser, people in chat were getting over 300 fps on discrete graphics cards. i have no words 🤯 you can play the whole game here! Its literally a copy of COD's Hijacked map. AI is great at copying ideas but I have yet to see an original one. | [查看](https://x.com/_MaxBlade/status/2139032396557115703) | 2027-01-02 |
| <a href="https://x.com/Baconbrix/status/2139160881464324235"><img src="assets/previews/x-2139160881464324235.jpg" width="240" alt="预览"></a><br>视频截图 | @Baconbrix | 2027-01-02 | Grok 5 built something I've never seen in any game before. In order to "escape the sandbox" you open a second browser window and move it around to get leave containment. It casually broke the fourth wall using obscure browser APIs. I feel like we've crossed a threshold with Grok where it can now build games that actually feel fun and interesting to play. | [查看](https://x.com/Baconbrix/status/2139160881464324235) | 2027-01-02 |
| <a href="https://x.com/TheSuranaverse/status/2139069264355279357"><img src="assets/previews/x-2139069264355279357.jpg" width="240" alt="预览"></a><br>视频截图 | @TheSuranaverse | 2027-01-01 | Grok 5 is so insane. I'm begging everyone to please try it out! You don't even need to be a professional coder to build using it. Just provide it with the prompt and it will build it for you from scratch as per your request. Just look at all these games it built: first-person toy-car ride game through a real family home using Grok 5. About 2 hours later: a playable browser game. It cooked harder t | [查看](https://x.com/TheSuranaverse/status/2139069264355279357) | 2027-01-02 |
| <a href="https://x.com/minchoi/status/2139141983532622172"><img src="assets/previews/x-2139141983532622172.jpg" width="240" alt="预览"></a><br>视频截图 | @minchoi | 2027-01-01 | Ok Grok 5 is insane. People can't stop building games with it. 10 wild examples: 1. 3D-printable toys, each simulated for strength with Grok 5 2. Open-world Pokémon game playable in the browser with Grok 5 > Quoting @ashen_one · [2027-01-01](https://x.com/ashen_one/status/2138860115940057401) > > ashen 3. Cyberpunk game with city and music from scratch using Grok 5 4. Quake 3 remastered in the bro | [查看](https://x.com/minchoi/status/2139141983532622172) | 2027-01-02 |
| — | @gaoyy9 | 2027-01-02 | 看了下这两天 Grok 5 的风评，搓游戏这块是真的猛 有老哥用 Grok 5 花了 12 个小时搓了 10 个游戏 L 站也有个老哥，兴冲冲充了 200 刀，结果连 Grok 5 都没摸着 老马能不能先把第一关的难度调低点 🤣 | [查看](https://x.com/gaoyy9/status/2139181825520214332) | 2027-01-02 |

最近一次 Keenable 搜索：12/12 个查询成功，检查了 96 条 X 帖子（2027-01-02 14:45，北京时间）。

## GitHub 每日自动发现

| 仓库 | 描述 | 主页 | 星标 | 首次发现 |
|---|---|---|---|---|
| [s045pd/awesome-grok5-videos](https://github.com/s045pd/awesome-grok5-videos) | Curated showcase of AI-generated videos, interactive 3D scenes, motion graphics, and playable demos built with Grok 5. | [https://skillbay.dev/ai-videos/grok-5](https://skillbay.dev/ai-videos/grok-5) | 0 | 2027-01-01 |
| [yihui-dev/awesome-grok5](https://github.com/yihui-dev/awesome-grok5) | Grok 5 projects in action, from browser games to 3D simulations. Browse the gallery on Skillry or follow each demo back to its creator | [https://skillry.dev/ai-videos/grok-5?utm_source=github&utm_medium=referral&utm_campaign=awesome_grok5&utm_content=about](https://skillry.dev/ai-videos/grok-5?utm_source=github&utm_medium=referral&utm_campaign=awesome_grok5&utm_content=about) | 3 | 2027-01-01 |
| [chaffink-blip/grok-vs-chatgpt-game](https://github.com/chaffink-blip/grok-vs-chatgpt-game) | Setup for a live game between Grok and ChatGPT Astra via their APIs | — | 0 | 2027-01-02 |
| [JonnyBeoulve/Intergalactic-Highway](https://github.com/JonnyBeoulve/Intergalactic-Highway) | Synthwave arcade racer through the neon streets of Chongqing at night. Browser game built with Three.js and Grok 5. | — | 0 | 2027-01-02 |
| [Tracework1/grokboy](https://github.com/Tracework1/grokboy) | A pocket console full of free browser games | [https://tracework1.github.io/grokboy/](https://tracework1.github.io/grokboy/) | 0 | 2027-01-02 |

## 官方发布页上的试玩链接

- [Play San Francisco](https://sf-racing-sigma.vercel.app)
- [Play Manhattan](https://norgamer.com/zh/game/manhattan-project)
- [Play Grand Detour](https://norgamer.com/zh/game/grand-detour)

## 可玩页面检查

| 名称 | 页面 | 状态 | 页面标题 | 页面提到 Grok 5 |
|---|---|---|---|---|
| SF Racing（Racing through San Francisco） | [https://sfracing.app/](https://norgamer.com/zh/game/sf-racing) | 可访问 | SF Racing | 否 |
| The Manhattan Project（Playable Manhattan） | [https://the-manhattan-project-grok.com/](https://norgamer.com/zh/game/manhattan-project) | 可访问 | The Manhattan Project · Grok 5 | 是 |
| Grand Detour | [https://grand-detour.vercel.app/](https://norgamer.com/zh/game/grand-detour) | 可访问 | Grand Detour | 否 |
| Grok AAA Experiments（10 个实时 3D 场景） | [https://maple-pebble-kite.potetos.workers.dev/](https://maple-pebble-kite.potetos.workers.dev/) | 可访问 | Grok AAA Experiments | 否 |
| Urbana-Champaign Campus | [https://uiuc.siraj.page/](https://norgamer.com/zh/game/uiuc-campus) | 可访问 | Urbana-Champaign Campus | 否 |
| Don't Move | [https://bebuu-998.github.io/horror-dino-game/](https://norgamer.com/zh/game/dont-move) | 可访问 | DON'T MOVE | 否 |
| Payback | [https://payback.dannylimanseta.com/](https://norgamer.com/zh/game/payback) | 可访问 | Payback | 否 |
| Cinderwake | [https://sanctuary-fan-arpg.vercel.app/](https://norgamer.com/zh/game/cinderwake) | 可访问 | Cinderwake — A Dark Fantasy Action RPG | 否 |
| Toy Car | [https://tests.jazii.dev/tests/grok-5-toy-car/](https://norgamer.com/zh/game/toy-car) | 可访问 | Toy Car | 否 |
| Pill Guys | [https://pillguys.fun/](https://norgamer.com/zh/game/pill-guys) | 可访问 | Pill Guys — the knockout pill race | 否 |
| Farty Bird | [https://labs.ghuntley.com/games/farty-bird/](https://norgamer.com/zh/game/farty-bird) | 可访问 | Farty Bird · Labs | 否 |
| The Jinx of Gibber Isle | [https://labs.ghuntley.com/games/monkey-island/](https://norgamer.com/zh/game/gibber-isle) | 可访问 | The Jinx of Gibber Isle · Labs | 否 |
| Geoffrey Huntley 的 labs 游戏合集 | [https://labs.ghuntley.com/games/](https://labs.ghuntley.com/games/) | 可访问 | games · labs.ghuntley.com | 否 |
| Sunchaser GP | [https://mikepat711.github.io/kart-ab-test/game-a/](https://norgamer.com/zh/game/sunchaser-gp) | 可访问 | Sunchaser GP | 否 |
| Last Lap | [https://lastlap30.vercel.app/](https://norgamer.com/zh/game/last-lap) | 可访问 | Last Lap • 30-Second Toy Racing | 否 |
| Nova Run | [https://nova-run.apps.grok.bot/](https://norgamer.com/zh/game/nova-run) | 可访问 | Nova Run: 3D Space Pinball | 否 |
| Dune II Browser Skirmish | [https://dune2v.fly.dev/](https://norgamer.com/zh/game/dune-ii-skirmish) | 可访问 | Dune II — Browser Skirmish | 否 |
| Kill the Sky | [https://kill-the-sky.apps.grok.bot/](https://norgamer.com/zh/game/kill-the-sky) | 可访问 | Kill the Sky | 否 |
| Where Is Starman? | [https://starman.apps.grok.bot/](https://norgamer.com/zh/game/starman) | 可访问 | Where Is Starman? · Tesla Roadster Tracker | 否 |
| s045pd/awesome-grok5-videos | [https://skillbay.dev/ai-videos/grok-5](https://skillbay.dev/ai-videos/grok-5) | 可访问 | Grok 5 Videos, 3D Scenes and Games \| SkillBay | 是 |
| yihui-dev/awesome-grok5 | [https://skillry.dev/ai-videos/grok-5?utm_source=github&utm_medium=referral&utm_campaign=awesome_grok5&utm_content=about](https://skillry.dev/ai-videos/grok-5?utm_source=github&utm_medium=referral&utm_campaign=awesome_grok5&utm_content=about) | 可访问 | Grok 5 Use Cases: Games, 3D Scenes and Code Demos \| Skillry | 是 |
| Tracework1/grokboy | [https://tracework1.github.io/grokboy/](https://tracework1.github.io/grokboy/) | 可访问 | GrokBoy Library | 是 |

## LINUX DO 上的相关讨论

这些是 LINUX DO 上讨论用 Grok 5 做游戏的帖子。它们补充的是社区讨论和已收录游戏的来源，没有发现清单之外、并且能确认是 Grok 5 做出来的新游戏。

| 帖子 | 和游戏有关的内容 |
|---|---|
| [grok5好像有点强啊，xqc和土豆姐在连麦直播用grok5](https://linux.do/t/topic/3463381) | 讨论 xQc 和土豆姐连麦直播里用 Grok 5 做的游戏，回复里给出了 [Grand Detour](https://norgamer.com/zh/game/grand-detour) 的试玩链接，并提到还有一个赛车游戏。 |
| [纯业余Grok 5评价，来自XQC](https://linux.do/t/topic/3464941) | 看过 xQc 直播后的评价，认为 Grok 5 在游戏设计上做得不错。 |
| [开特斯拉飞跃前车：Grok 5 造出旧金山赛道、1609 公里任你飙](https://linux.do/t/topic/3465125) | 转述 Grok 5 做出旧金山赛车场景的报道，对应已收录的 SF Racing。 |
| [grok5 没人讨论吗](https://linux.do/t/topic/3463706) | 讨论帖里有人提到看 xQc 许愿做出来的游戏，觉得 Grok 5 在游戏效果上比 Grok 4.7 强很多。 |

## 查过但没有收录

- [kostyc/tank-wars-evolution-bench](https://github.com/kostyc/tank-wars-evolution-bench)：多模型对比基准，README 写明 Grok 5 部分要等拿到权限后才做，截至收集时 Grok 5 尚未参赛。
- [Godzilla / Kaiju New York 片段](https://x.com/MORNINGSTAR857/status/2138876988156756403)：@grok 的回复称这只是演示视频，还没有公开可玩的游戏。
- [Sticksimsai/grokgames](https://github.com/Sticksimsai/grokgames)：用 Grok 生成游戏的发币平台，没有指明是 Grok 5。

## 自动更新

GitHub Actions 工作流 [update.yml](.github/workflows/update.yml) 每天北京时间 08:17 运行一次，也可以在 Actions 页面手动运行。每次运行会：

1. 读取 data/curated.json 里人工核对过的条目，其中包括首次收集时在 X 上找到的游戏。
2. 用 GitHub 仓库搜索查找新出现的 Grok 5 游戏仓库，名称、描述或 README 同时提到 Grok 5 和游戏才会收录。
3. 读取 Grok 5 官方发布页，列出上面的试玩链接，并标出清单之外的新链接。
4. 逐个打开已知的可玩页面，记录是否能访问、页面标题，以及页面是否提到 Grok 5。
5. 通过 Keenable 网页搜索 site:x.com，用多个关键词查找 X 上用 Grok 5 做游戏的帖子，筛掉与游戏无关或已收录的帖子，把新帖子加入上面的「X 每日自动发现」。Keenable 失败或被限流时只给出警告，保留之前的结果，继续使用其他来源。
6. 重新生成这份 README 和 data/games.json，有变化就提交；仓库简介（About）也会尝试同步更新。

Keenable 是公开网页的搜索索引，不是 X 官方接口，刚发布的帖子可能还没收录，摘要也可能不完整。另外，GitHub 默认的 GITHUB_TOKEN 没有修改仓库简介的权限；要让每日运行自动改简介，需要在仓库 Secrets 里添加 REPO_DESCRIPTION_TOKEN（对这个仓库有 Administration: write 权限的 fine-grained token）。X 上的新游戏需要补充到 data/curated.json，之后的每日运行会保留这些条目。

本地运行：python3 scripts/update.py
