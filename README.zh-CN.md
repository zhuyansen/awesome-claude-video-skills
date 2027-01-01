# Awesome Claude Video Skills

[English](README.md)

让 **Claude Code、Codex 等编程 agent 做视频**的开源 skill 和工具包:HyperFrames、Remotion、动效、剪辑、讲解、数字人。共 809 个仓库,每个都由 [AgentSkillsHub (agentskillshub.top)](https://agentskillshub.top) 读过 README 并做了安全评级。

带类型筛选的在线页面:**[https://agentskillshub.top/best/claude-video-skills/](https://agentskillshub.top/best/claude-video-skills/)** · 每 8 小时刷新

## 到底装哪个

我们实跑了其中 16 个(16 个出了结果),结论如下。[完整实测结果](#tested)在下面。

- 🥇 **想尽快出一条成片: [explainroo](https://github.com/vincentsch/explainroo)**  
  从需求到带声音的成片只用了 2 分钟，16 个里最快，而且看起来不像默认风格。
- 🥈 **想要一个贯穿全片的创意: [onetake](https://github.com/feitangyuan/onetake)**  
  一滴水不切镜地带出全部五句。想要画面更满的插画风，可以看 motion-video-kit，前提是你能等 22 分钟。
- 🥉 **想用 Remotion 做自己的设计: [skills](https://github.com/remotion-dev/skills)**  
  Remotion 官方的 skill：渲染稳定，4.5 分钟。不给方向时它做出的片子接近默认风格，所以设计方向要你自己给。

**选之前要知道:** hyperframes (这里星数最高的渲染器，15 秒的需求做了 23.5 分钟); motion-graphics (是为真人出镜素材做的，而这条需求没有素材).

不管选哪个：简单的宣传片可能根本不需要 skill。不装 skill 的 Claude Code 用 4.4 分钟做出了一条通过全部检查的成片。skill 的价值在于风格、流程，或者处理你已有的素材。

*不排名次：全部 16 个 skill，以及不装 skill 的 Claude Code，都通过了同样的四项检查（能播放的文件、时长和尺寸符合要求、五句文案都读得到、画面在动）。表格按耗时排列。成片是接近默认风格还是有自己的样子，是我们看图判断的；请自己看成片来判断。*


## 这些工具能做出什么

<table>
<tr>
<td align="center" valign="top" width="33%"><b>🧱 框架与通用工具包</b><br><sub>145 个仓库</sub><br><br><a href="https://github.com/JDhruv14/line-art-animation"><img src="assets/previews/JDhruv14__line-art-animation.gif" width="260" alt="JDhruv14/line-art-animation"></a><br><sub>渲染框架和通用工具包。</sub><br><a href="#type-general"><b>查看列表 →</b></a></td>
<td align="center" valign="top" width="33%"><b>📣 产品宣传与演示</b><br><sub>153 个仓库</sub><br><br><a href="https://github.com/howseen-ai/claude-motion-design"><img src="assets/previews/howseen-ai__claude-motion-design.gif" width="260" alt="howseen-ai/claude-motion-design"></a><br><sub>产品发布片、广告和演示视频。</sub><br><a href="#type-promo"><b>查看列表 →</b></a></td>
<td align="center" valign="top" width="33%"><b>🎓 讲解科普</b><br><sub>137 个仓库</sub><br><br><a href="https://github.com/iart-ai/explainer-video-skills"><img src="assets/previews/iart-ai__explainer-video-skills.gif" width="260" alt="iart-ai/explainer-video-skills"></a><br><sub>知识讲解、教程和旁白课程。</sub><br><a href="#type-explainer"><b>查看列表 →</b></a></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><b>✂️ 剪辑与后期</b><br><sub>85 个仓库</sub><br><br><a href="https://github.com/alisadiq-ai/favstash-ai-video-editing-skills"><img src="assets/previews/alisadiq-ai__favstash-ai-video-editing-skills.jpg" width="260" alt="alisadiq-ai/favstash-ai-video-editing-skills"></a><br><sub>对已有素材做剪辑、字幕、B-roll 和解说。</sub><br><a href="#type-editing"><b>查看列表 →</b></a></td>
<td align="center" valign="top" width="33%"><b>📱 短视频与口播</b><br><sub>119 个仓库</sub><br><br><a href="https://github.com/0xS4N4TG/papercut-explainer"><img src="assets/previews/0xS4N4TG__papercut-explainer.jpg" width="260" alt="0xS4N4TG/papercut-explainer"></a><br><sub>面向 Reels、Shorts、TikTok、抖音的竖屏视频。</sub><br><a href="#type-shorts"><b>查看列表 →</b></a></td>
<td align="center" valign="top" width="33%"><b>🧑‍💼 数字人</b><br><sub>11 个仓库</sub><br><br><a href="https://github.com/Kanvis-chen/kanvis-video"><img src="assets/previews/Kanvis-chen__kanvis-video.jpg" width="260" alt="Kanvis-chen/kanvis-video"></a><br><sub>数字人、虚拟主播和口型同步。</sub><br><a href="#type-avatar"><b>查看列表 →</b></a></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><b>📖 故事与动画</b><br><sub>71 个仓库</sub><br><br><a href="https://github.com/edenfunf/reelmimic"><img src="assets/previews/edenfunf__reelmimic.gif" width="260" alt="edenfunf/reelmimic"></a><br><sub>动画故事、短剧和电影感场景。</sub><br><a href="#type-story"><b>查看列表 →</b></a></td>
<td align="center" valign="top" width="33%"><b>🎞 动效与 Logo</b><br><sub>50 个仓库</sub><br><br><a href="https://github.com/pyang5166/gbro-collage-broll"><img src="assets/previews/pyang5166__gbro-collage-broll.jpg" width="260" alt="pyang5166/gbro-collage-broll"></a><br><sub>Logo 动画、标题、界面动效和 GIF。</sub><br><a href="#type-motion"><b>查看列表 →</b></a></td>
<td align="center" valign="top" width="33%"><b>📝 剧本与学习</b><br><sub>10 个仓库</sub><br><br><a href="https://github.com/sharon-laicc/viral-video-decomposer"><img src="assets/previews/sharon-laicc__viral-video-decomposer.jpg" width="260" alt="sharon-laicc/viral-video-decomposer"></a><br><sub>视频的前期:剧本、拉片和学习。</sub><br><a href="#type-craft"><b>查看列表 →</b></a></td>
</tr>
<tr>
<td align="center" valign="top" width="33%"><b>🎵 音乐视频</b><br><sub>28 个仓库</sub><br><br><a href="https://github.com/10291124jcjc-dotcom/ancient-rap-battle"><img src="assets/previews/10291124jcjc-dotcom__ancient-rap-battle.jpg" width="260" alt="10291124jcjc-dotcom/ancient-rap-battle"></a><br><sub>用代码做出来的音乐视频。</sub><br><a href="#type-music"><b>查看列表 →</b></a></td>
</tr>
</table>

## 目录

- [用 Claude Opus 5.5 做出来的](#made-with-opus-55)
- [🧪 端到端实测](#tested)
- [🧱 框架与通用工具包](#type-general) (145)
- [📣 产品宣传与演示](#type-promo) (153)
- [🎓 讲解科普](#type-explainer) (137)
- [✂️ 剪辑与后期](#type-editing) (85)
- [📱 短视频与口播](#type-shorts) (119)
- [🧑‍💼 数字人](#type-avatar) (11)
- [📖 故事与动画](#type-story) (71)
- [🎞 动效与 Logo](#type-motion) (50)
- [📝 剧本与学习](#type-craft) (10)
- [🎵 音乐视频](#type-music) (28)

## 什么样的仓库能上榜

1. 它做视频、剪视频或做动效。3D 网页、提示词合集不算。"剧本与学习"一类里的少数条目属于视频的前期(编剧、拉片),由维护者指定收录。
2. 它是给 agent 用的:skill、插件、MCP 服务器,或为 agent 写的工具包。
3. 它有 README。没有 README 就没法评级。
4. 50 星及以上只看是否切题;50 星以下还要过 README 质量线(展示成品、一条命令上手、说清产出、文档完整),并且至少 5 星——点名 Claude Opus 5.5 的除外。

这些问题由决策模型逐个读 README 回答,不是人工挑选。卡在线上的仓库可能判到任一边,归错了请提 issue。

<a id="tested"></a>
## 🧪 端到端实测

2026-10-11 我们让其中 16 个 skill 在用完即删的沙箱里由 Claude Code（Claude Opus 5.5）调用，做同一条片子：给一个虚构应用做 15 秒宣传片，五句固定的画面文案，1920 x 1080、每秒 30 帧，机器上没有任何视频、图像或语音模型的密钥。不装 skill 的 Claude Code 也做了一条。每个文件查四件事：能播放、时长和尺寸符合要求、每句文案在每秒抽两帧的画面里都读得到、画面在动。片子好不好看不打分，成片就在下面。

**发现:** 16 个全部渲染出了通过四项检查的成片，文案一句没少、也没有多加内容；不装 skill 的 Claude Code 也一样，用了 4.4 分钟。这条需求没有一个用到付费模型。差别在耗时（2.0 到 23.5 分钟）、声音（16 个里 9 个加了声音）和观感：按我们的眼睛看，6 个做出来接近不装 skill 的成片（深青色水面、波浪、白字居中），10 个有自己的样子。

[![The opening line of every film; the one made with no skill is top left. The films play on the page.](https://agentskillshub.top/best-runs/video/films.jpg)](https://agentskillshub.top/best-runs/video/films.jpg)

*每条成片的第一句画面;左上角是不装 skill 做的。成片可以在页面上播放。*

| # | Skill | ★ | 通过检查（共 4 项） | 读得到的文案（共 5 句） | 声音 | 观感（肉眼判断） | 制作耗时 |  |
|---|---|---|---|---|---|---|---|---|
| 1 | [explainroo](https://github.com/vincentsch/explainroo) | 523 | 4/4 | 5/5 | 有 | 有自己的样子 | 2.0 分钟 | [证据](https://agentskillshub.top/best-runs/video/vincentsch__explainroo.html) |
| 2 | [remotion-video-skill](https://github.com/wshuyi/remotion-video-skill) | 394 | 4/4 | 5/5 | 无 | 接近不装 skill 的成片 | 3.4 分钟 | [证据](https://agentskillshub.top/best-runs/video/wshuyi__remotion-video-skill.html) |
| 3 | [skills](https://github.com/vibe-motion/skills) | 1,315 | 4/4 | 5/5 | 有 | 有自己的样子 | 4.4 分钟 | [证据](https://agentskillshub.top/best-runs/video/vibe-motion__skills.html) |
| 4 | [skills](https://github.com/remotion-dev/skills) | 5,005 | 4/4 | 5/5 | 无 | 接近不装 skill 的成片 | 4.5 分钟 | [证据](https://agentskillshub.top/best-runs/video/remotion-dev__skills.html) |
| 5 | [motion-graphics](https://github.com/Barty-Bart/motion-graphics) | 580 | 4/4 | 5/5 | 无 | 有自己的样子 | 4.7 分钟 | [证据](https://agentskillshub.top/best-runs/video/Barty-Bart__motion-graphics.html) |
| 6 | [claude-code-video-toolkit](https://github.com/digitalsamba/claude-code-video-toolkit) | 2,198 | 4/4 | 5/5 | 有 | 接近不装 skill 的成片 | 5.5 分钟 | [证据](https://agentskillshub.top/best-runs/video/digitalsamba__claude-code-video-toolkit.html) |
| 7 | [lottie](https://github.com/diffusionstudio/lottie) | 5,493 | 4/4 | 5/5 | 无 | 接近不装 skill 的成片 | 5.6 分钟 | [证据](https://agentskillshub.top/best-runs/video/diffusionstudio__lottie.html) |
| 8 | [hypit](https://github.com/hypit-ai/hypit) | 20,799 | 4/4 | 5/5 | 有 | 接近不装 skill 的成片 | 6.5 分钟 | [证据](https://agentskillshub.top/best-runs/video/hypit-ai__hypit.html) |
| 9 | [motion-skills](https://github.com/iart-ai/motion-skills) | 610 | 4/4 | 5/5 | 有 | 有自己的样子 | 6.5 分钟 | [证据](https://agentskillshub.top/best-runs/video/iart-ai__motion-skills.html) |
| 10 | [motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | 174 | 4/4 | 5/5 | 有 | 接近不装 skill 的成片 | 7.0 分钟 | [证据](https://agentskillshub.top/best-runs/video/charlie947__motion-graphics-skills.html) |
| 11 | [claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | 408 | 4/4 | 5/5 | 有 | 有自己的样子 | 7.9 分钟 | [证据](https://agentskillshub.top/best-runs/video/howseen-ai__claude-motion-design.html) |
| 12 | [onetake](https://github.com/feitangyuan/onetake) | 2,080 | 4/4 | 5/5 | 有 | 有自己的样子 | 8.5 分钟 | [证据](https://agentskillshub.top/best-runs/video/feitangyuan__onetake.html) |
| 13 | [OpenMontage](https://github.com/calesthio/OpenMontage) | 64,239 | 4/4 | 5/5 | 无 | 有自己的样子 | 8.6 分钟 | [证据](https://agentskillshub.top/best-runs/video/calesthio__OpenMontage.html) |
| 14 | [guizang-product-video-skill](https://github.com/op7418/guizang-product-video-skill) | 762 | 4/4 | 5/5 | 有 | 有自己的样子 | 8.6 分钟 | [证据](https://agentskillshub.top/best-runs/video/op7418__guizang-product-video-skill.html) |
| 15 | [motion-video-kit](https://github.com/echris6/motion-video-kit) | 1,080 | 4/4 | 5/5 | 无 | 有自己的样子 | 21.8 分钟 | [证据](https://agentskillshub.top/best-runs/video/echris6__motion-video-kit.html) |
| 16 | [hyperframes](https://github.com/heygen-com/hyperframes) | 60,291 | 4/4 | 5/5 | 无 | 有自己的样子 | 23.5 分钟 | [证据](https://agentskillshub.top/best-runs/video/heygen-com__hyperframes.html) |

[全部结果、提示词和脚本](https://github.com/zhuyansen/agent-skills-hub/blob/main/ops/video-runs/RESULTS.md) · [https://agentskillshub.top/best/claude-video-skills/#test-results](https://agentskillshub.top/best/claude-video-skills/#test-results)

<a id="made-with-opus-55"></a>
## 用 Claude Opus 5.5 做出来的

README 写明用这个模型做的项目。

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 35.0k | Opus 5.5 x 39 种影片风格：风格提示词 + 纯代码样片 + 导演与技术指南 | [SAFE](https://agentskillshub.top/skill/lemomo-ai/lemo-opuscar/) |
| [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | 3.9k | 用 Claude 制作手绘卡通动画的入门套件：p5.js + p5.brush、Clawd 角色、31 种表演情绪和给模型的指南 | [SAFE](https://agentskillshub.top/skill/JohnHeibel/ClaudeAnimationBase/) |
| [JohnHeibel/PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) | 3.1k | Claude Opus 5.5 音乐视频《I'm Upping My P(doom)》的源代码 | [SAFE](https://agentskillshub.top/skill/JohnHeibel/PDoomVideo/) |
| [ledbetterljoshua/functional-emotions-video](https://github.com/ledbetterljoshua/functional-emotions-video) | 87 | Claude Opus 5.5 制作的《Functional Emotions》手绘风音乐视频：自研 GPU 笔触渲染器、7 个并行章节 agent | [SAFE](https://agentskillshub.top/skill/ledbetterljoshua/functional-emotions-video/) |

<a id="type-general"></a>
## 🧱 框架与通用工具包

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-general)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/heygen-com/hyperframes"><img src="assets/previews/heygen-com__hyperframes.jpg" width="260" alt="heygen-com/hyperframes"></a><br><sub><a href="https://github.com/heygen-com/hyperframes">heygen-com/hyperframes</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/bangtutorial/bang-motion"><img src="assets/previews/bangtutorial__bang-motion.jpg" width="260" alt="bangtutorial/bang-motion"></a><br><sub><a href="https://github.com/bangtutorial/bang-motion">bangtutorial/bang-motion</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/maobao-ai/banana3-25d-parallax"><img src="assets/previews/maobao-ai__banana3-25d-parallax.jpg" width="260" alt="maobao-ai/banana3-25d-parallax"></a><br><sub><a href="https://github.com/maobao-ai/banana3-25d-parallax">maobao-ai/banana3-25d-parallax</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 118.0k | 写 HTML，渲染成视频，为 agent 而建 | [SAFE](https://agentskillshub.top/skill/heygen-com/hyperframes/) |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 92.4k | 开源的 agent 视频制作系统：12 条制作流水线、100+ 工具、700+ skill 与知识文件 | [CAUTION](https://agentskillshub.top/skill/OpenMontageInc/OpenMontage/) |
| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 34.0k | 用 AI agent 复刻爆款视频的完整流程：换脸、换文案、换 B-roll，一条命令产出 100 个变体 | [SAFE](https://agentskillshub.top/skill/hypit-ai/hypit/) |
| [nexu-io/openmotion](https://github.com/nexu-io/openmotion) | 21.9k | 面向 Opus 5.5 动态视频的开源全栈工作室。逆向分析任意视频。用 HTML 重制、编辑和渲染视频。BYOA + BYOK · Motion.md · 图… | [SAFE](https://agentskillshub.top/skill/nexu-io/openmotion/) |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | 10.7k | Agent Skills 合集 | [SAFE](https://agentskillshub.top/skill/remotion-dev/skills/) |
| [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | 4.1k | 浏览器动态图形 agent skill：片头、宣传片、动态排版和五种讲解风格，输出单个 index.html | [SAFE](https://agentskillshub.top/skill/bangtutorial/bang-motion/) |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 4.0k | 50 个开源 skill，教 AI 编程 agent 做动态图形、动画和视频，分 14 个安装包 | [SAFE](https://agentskillshub.top/skill/iart-ai/motion-skills/) |
| [NarratorAI-Studio/narrator-ai-cli-skill](https://github.com/NarratorAI-Studio/narrator-ai-cli-skill) | 3.5k | AI 解说大师 Agent skill，封装 narrator-ai-cli 供 Claude、Codex 等工具调用 | [SAFE](https://agentskillshub.top/skill/NarratorAI-Studio/narrator-ai-cli-skill/) |
| [vibe-motion/skills](https://github.com/vibe-motion/skills) | 3.2k | vibe motion 的 agent skills | [SAFE](https://agentskillshub.top/skill/vibe-motion/skills/) |
| [digitalsamba/agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit) | 3.2k | 面向 Claude Code 的 AI 原生视频制作工具包 | [SAFE](https://agentskillshub.top/skill/digitalsamba/agent-video-toolkit/) |
| [voyager-so/vork](https://github.com/voyager-so/vork) | 3.0k | 面向 AI agent 的 3D、VFX 和动态图形引擎，使用 Rust 基于 Vulkan 和 Metal 编写，可在 GPU 上快速渲染。 | [SAFE](https://agentskillshub.top/skill/voyager-so/vork/) |
| [zhenbai123/GPT-code-video-skills](https://github.com/zhenbai123/GPT-code-video-skills) | 2.1k | 代码生视频技能（GPT、Claude、Gemini、Muse、豆包、千问、MiniMax），融合rea-video反推提示词与拆解，含662技能、10手册与脚本 | [SAFE](https://agentskillshub.top/skill/zhenbai123/GPT-code-video-skills/) |
| [JDhruv14/line-art-animation](https://github.com/JDhruv14/line-art-animation) | 1.9k | Claude skill 与 TypeScript 库，用于制作动画线稿 SVG 组件：可行走并作出反应的墨线人物，以及带昼夜循环的场景。 | [SAFE](https://agentskillshub.top/skill/JDhruv14/line-art-animation/) |
| [GTAI-1/flow-mcp](https://github.com/GTAI-1/flow-mcp) | 1.8k | 在 Mac 或 Windows 上通过 Claude、Codex 或本地控制面板驱动 Google Flow，使用 Google AI 订阅额度而非按次付费的… | [SAFE](https://agentskillshub.top/skill/GTAI-1/flow-mcp/) |
| [maobao-ai/banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax) | 1.5k | Nano Banana 3原生RGBA分层将单图转60fps 2.5D视差视频，3D深度、自动补遮挡、无AI形变，Antigravity Agent Skill | [SAFE](https://agentskillshub.top/skill/maobao-ai/banana3-25d-parallax/) |
| [blotato/contentskills](https://github.com/blotato/contentskills) | 1.4k | 面向 AI agent 的内容 skill：编写脚本、制作视频、剪辑视频并发布到各平台。 | [SAFE](https://agentskillshub.top/skill/blotato/contentskills/) |
| [staryone/motlab](https://github.com/staryone/motlab) | 843 | 代码生成视频：无头 Chrome 中用 WebCodecs 渲染画布场景，配备审阅查看器和根据参考资料构建视频的 agent skills。 | [SAFE](https://agentskillshub.top/skill/staryone/motlab/) |
| [zahT3/china](https://github.com/zahT3/china) | 695 | 中国宣传片《China》是如何用 Claude Code 制作的？代码、提示词、工作记录和工作流全部开源，可用自己的 agent 复刻。 | [SAFE](https://agentskillshub.top/skill/zahT3/china/) |
| [Moessif/code-video-showcase](https://github.com/Moessif/code-video-showcase) | 663 | A pure-code beat-synced showcase-video Agent Skill: HTML/Canvas/SVG/Three.js frame-by-frame + Python numpy/scipy score + FFmpeg. No generative models. | [SAFE](https://agentskillshub.top/skill/Moessif/code-video-showcase/) |
| [actionow-ai/vvv](https://github.com/actionow-ai/vvv) | 599 | 一次构建视频模板，供编码 agent 复用。提供可编辑的 Remotion 模板和适用于 Claude Code、Codex 及 25+ agents 的 A… | [SAFE](https://agentskillshub.top/skill/actionow-ai/vvv/) |
| [0xS4N4TG/kinetograph](https://github.com/0xS4N4TG/kinetograph) | 596 | 面向 agent 的高速程序化视频引擎。 | [SAFE](https://agentskillshub.top/skill/0xS4N4TG/kinetograph/) |
| [mileson/chaojifeng-video-design](https://github.com/mileson/chaojifeng-video-design) | 589 | 面向 AI Agent 的视频主线、分镜、声画节奏、制作与交付验收 Skill | [SAFE](https://agentskillshub.top/skill/mileson/chaojifeng-video-design/) |
| [JuneYaooo/capsule-cinema](https://github.com/JuneYaooo/capsule-cinema) | 535 | Claude Opus 视频效果：用 Claude 创作一次，蒸馏成视频配方，其他模型按配方复刻类似效果。 | [SAFE](https://agentskillshub.top/skill/JuneYaooo/capsule-cinema/) |
| [squall01337/mixamo-llm-mocap](https://github.com/squall01337/mixamo-llm-mocap) | 514 | 将视频转为 Mixamo 绑定动画：GVHMR 估计、规范驱动重定向，MCP 在 Blender 中应用 FK。支持任意 Mixamo 角色，可由 AI ag… | [SAFE](https://agentskillshub.top/skill/squall01337/mixamo-llm-mocap/) |
| [iart-ai/motion-design-skills](https://github.com/iart-ai/motion-design-skills) | 487 | 可安装的 Claude Code skills，涵盖动效设计基础、引擎和品牌元素，含 After Effects、Remotion 等 | [SAFE](https://agentskillshub.top/skill/iart-ai/motion-design-skills/) |
| [codepawl/creator-generalist](https://github.com/codepawl/creator-generalist) | 467 | 让 AI agent 具备专业的 2D 和 3D 技能 | [SAFE](https://agentskillshub.top/skill/codepawl/creator-generalist/) |
| [kangarooking/director-skills](https://github.com/kangarooking/director-skills) | 430 | 导演 Skill：面向 AI 视频创作的开源 Agent Skills | [SAFE](https://agentskillshub.top/skill/kangarooking/director-skills/) |
| [FavioVazquez/showtime](https://github.com/FavioVazquez/showtime) | 363 | 给编程 agent 的本地视频工作室:一句话描述视频,agent 导演、本机渲染,不需要 API key | [SAFE](https://agentskillshub.top/skill/FavioVazquez/showtime/) |
| [bmz404/ReelCue](https://github.com/bmz404/ReelCue) | 317 | ReelCue 3.0.0 · Free video scoring Skill for AI agents. Plan around dialogue, sync effects to picture and export to Remotion. Optional Studio for Web… | [SAFE](https://agentskillshub.top/skill/bmz404/ReelCue/) |
| [wish-motion/skills](https://github.com/wish-motion/skills) | 289 | 视频动效与CC0音频AI Agent skill：claude-promo(地平弧与圆)、music-mv(10种代码风格)、real-music(40+乐器) | [SAFE](https://agentskillshub.top/skill/wish-motion/skills/) |
| [michaelrubloff/splat-walkthrough](https://github.com/michaelrubloff/splat-walkthrough) | 209 | 将高斯泼溅转为像手机拍的视频，用于Claude Code等AI编程agent的skill，用Remotion、HyperFrames或PlayCanvas渲染 | [SAFE](https://agentskillshub.top/skill/michaelrubloff/splat-walkthrough/) |
| [ryansimmpson/reels-edit](https://github.com/ryansimmpson/reels-edit) | 184 | 适用于 Claude Code 的 31 种视频剪辑风格：真人口播、播客切片、无出镜解说及 YouTube 剪辑 | [SAFE](https://agentskillshub.top/skill/ryansimmpson/reels-edit/) |
| [YKLovePython/halfsize](https://github.com/YKLovePython/halfsize) | 171 | Compress a video to an exact size (Discord 20 MB, WhatsApp 16 MB, WeChat 20 MB, email 18 MB) locally on Windows, macOS or Linux. Free open-source CLI… | [SAFE](https://agentskillshub.top/skill/YKLovePython/halfsize/) |
| [Hype-yolo/claude-motion-skill](https://github.com/Hype-yolo/claude-motion-skill) | 170 | 源码辅助动画 skill：47 个开源案例、可编辑场景和 MP4 导出。公开测试版。 | [SAFE](https://agentskillshub.top/skill/Hype-yolo/claude-motion-skill/) |
| [qualixar/brief2mp4](https://github.com/qualixar/brief2mp4) | 167 | 为 Claude Code 和 Codex 将文字转为动态图形：写下简介，生成检查过的 MP4。支持 2D 讲解、Shorts、数学、3D 产品和剪辑。mac… | [SAFE](https://agentskillshub.top/skill/qualixar/brief2mp4/) |
| [video-db/skills](https://github.com/video-db/skills) | 164 | 给 agent 用的服务端视频工作流：导入、理解、搜索、剪辑、流式播放 | [SAFE](https://agentskillshub.top/skill/video-db/skills/) |
| [MakeMyClip/editor](https://github.com/MakeMyClip/editor) | 152 | Open-source AI video editor for Claude Code and any MCP client. Removes silence and repeated takes, edits by transcript with local whisper.cpp, adds… | [SAFE](https://agentskillshub.top/skill/MakeMyClip/editor/) |
| [killkli/minimax-h3-colab-skill](https://github.com/killkli/minimax-h3-colab-skill) | 142 | MiniMax H3 Colab参考图生视频的独立Codex skill | [SAFE](https://agentskillshub.top/skill/killkli/minimax-h3-colab-skill/) |
| [leodavincs/kalem](https://github.com/leodavincs/kalem) | 133 | Claude Code skill：将视频拆分为场景，并为每个场景选择合适的引擎（Paper.js、PixiJS、HyperFrames、Three.js、M… | [SAFE](https://agentskillshub.top/skill/leodavincs/kalem/) |
| [matinsizen/ai-3d-animator-skill](https://github.com/matinsizen/ai-3d-animator-skill) | 133 | AI Agent skill，将 LLM 变为 3D 艺术家与动画师，支持 Three.js 与 Blender、14 种风格、5 个绑定模型、动画音效及在线… | [SAFE](https://agentskillshub.top/skill/matinsizen/ai-3d-animator-skill/) |
| [OrenFang/orencut](https://github.com/OrenFang/orencut) | 125 | OrenCut：33 个可编辑的 Remotion 动效组件，含可视化预览和 Agent Skill。 | [SAFE](https://agentskillshub.top/skill/OrenFang/orencut/) |
| [jhartquist/claude-remotion-kickstart](https://github.com/jhartquist/claude-remotion-kickstart) | 125 | 用 Claude Code 和 Remotion 以编程方式制作视频 | [SAFE](https://agentskillshub.top/skill/jhartquist/claude-remotion-kickstart/) |
| [satyaxbt/reel-skills](https://github.com/satyaxbt/reel-skills) | 124 | 面向 AI agent 的 65 种视频风格，每种均附样帧，另含 9 个展示视频，免费开放。 | [SAFE](https://agentskillshub.top/skill/satyaxbt/reel-skills/) |
| [SerenaMugua/news-documentary-video-skill](https://github.com/SerenaMugua/news-documentary-video-skill) | 118 | AI编程Agent(Antigravity/Claude Code/Codex)的新闻纪录片代码视频Skill，含A/B-roll、复古剪报、数据图表与QA清单 | [SAFE](https://agentskillshub.top/skill/SerenaMugua/news-documentary-video-skill/) |
| [8533502-dev/deepseek-opus-motion-skill](https://github.com/8533502-dev/deepseek-opus-motion-skill) | 114 | 让 DeepSeek 用和 Claude Opus 5.5 同样的提示词做出接近的 Remotion 动效视频 · A skill for Opus-parity motion design | [SAFE](https://agentskillshub.top/skill/8533502-dev/deepseek-opus-motion-skill/) |
| [bungrahman/muse-video-skills](https://github.com/bungrahman/muse-video-skills) | 113 | Muse 端到端竖屏短视频制作 skill，含 Roblox风3D、火柴人线稿、Remotion 动效、Onthel 3D、实景叠加、出镜人替换与彩铅动画。 | [SAFE](https://agentskillshub.top/skill/bungrahman/muse-video-skills/) |
| [Romeoonchain/recut](https://github.com/Romeoonchain/recut) | 107 | Recut：适用于 Claude 的视频剪辑 skill，学习任意创作者的剪辑并据此重剪你的片段。 | [SAFE](https://agentskillshub.top/skill/Romeoonchain/recut/) |
| [WoYun520/codefilm-studio](https://github.com/WoYun520/codefilm-studio) | 96 | 1 个统一的 AI Agent Skill 和 32 个纯代码 WebGL2 & Canvas 1080p60 商业影片风格包，无需 AI 视频积分 | [SAFE](https://agentskillshub.top/skill/WoYun520/codefilm-studio/) |
| [kjagsadvisors/keeran.ai](https://github.com/kjagsadvisors/keeran.ai) | 92 | Keeran（Keeran Jagadesan，@keeran.ai）的免费 Claude Code skills，可制作视频销售函、引流资料、短视频和发布视… | [SAFE](https://agentskillshub.top/skill/kjagsadvisors/keeran.ai/) |
| [mylxsw/cinematic-video-skill](https://github.com/mylxsw/cinematic-video-skill) | 85 | Claude Code skill：由一句话简介生成经事实核查的动态图形影片，配原创配乐，用 Remotion + numpy 代码渲染并支持自动布局 QA。 | [SAFE](https://agentskillshub.top/skill/mylxsw/cinematic-video-skill/) |
| [Viprasol-Tech/claude-video-editing-skills](https://github.com/Viprasol-Tech/claude-video-editing-skills) | 84 | 40个免费Claude Code skill：将原始片段剪辑成片，支持自动字幕、跳切、人像后文字和动态图形，适用于短视频、YouTube和播客。 | [SAFE](https://agentskillshub.top/skill/Viprasol-Tech/claude-video-editing-skills/) |
| [LordVayron/video-factory](https://github.com/LordVayron/video-factory) | 83 | coding agent 可安装运行的 AI 视频工作室：UGC 广告、微短剧、情景喜剧、发布影片、奇幻短片、冥想视频。Claude Code / Codex… | [SAFE](https://agentskillshub.top/skill/LordVayron/video-factory/) |
| [ZLHad/OpenVideoHarness](https://github.com/ZLHad/OpenVideoHarness) | 82 | Claude Code 和 Codex 的视频工作台：agent 编写渲染代码并检查画面，由你审核立意、分镜和剪辑；支持 9 类视频、31 种风格，代码生成配… | [SAFE](https://agentskillshub.top/skill/ZLHad/OpenVideoHarness/) |
| [motalim-ai/motion-starter-kit](https://github.com/motalim-ai/motion-starter-kit) | 80 | 用 Remotion 根据任意参考视频制作动态图形视频。Claude Code、Codex、Antigravity 规则相同。 | [SAFE](https://agentskillshub.top/skill/motalim-ai/motion-starter-kit/) |
| [dev-isaacmello/extreme-motion-design](https://github.com/dev-isaacmello/extreme-motion-design) | 75 | 基于代码的动效设计 skill（Remotion），支持配乐、旁白和自动 QA。适用于 Claude、Claude Code 和 Codex。 | [SAFE](https://agentskillshub.top/skill/dev-isaacmello/extreme-motion-design/) |
| [Changroro/code-video](https://github.com/Changroro/code-video) | 74 | 调研一个主题,渲染成手绘加 8-bit 风格宣传片(MP4)的 agent skill | [SAFE](https://agentskillshub.top/skill/Changroro/code-video/) |
| [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills) | 74 | 面向 Claude Code、Codex 等 agent 的 AI 视频剪辑 skill，含 FFmpeg、Remotion、moviepy、字幕、配音与导出 | [SAFE](https://agentskillshub.top/skill/iamaanahmad/agents-video-editing-skills/) |
| [WhiteTowerAI/cut-as-code](https://github.com/WhiteTowerAI/cut-as-code) | 64 | 开源的 agent 视频剪辑 skill,对标 Opus Clip 和剪映 | [SAFE](https://agentskillshub.top/skill/WhiteTowerAI/cut-as-code/) |
| [autoip/dreamfab](https://github.com/autoip/dreamfab) | 62 | Dreamfab造梦厂：AI Agent影音制作框架。你是导演和制作人，AI Agent用AutoIP+ffmpeg制作短剧、MV、解说视频。 | [SAFE](https://agentskillshub.top/skill/autoip/dreamfab/) |
| [riponcm/CharAI](https://github.com/riponcm/CharAI) | 62 | CharAI：开源2D角色动画引擎与agent skill，数据与.char脚本驱动侧视人物，含动作物理口型语音及双人接触，Apache 2.0，无运行时依赖。 | [SAFE](https://agentskillshub.top/skill/riponcm/CharAI/) |
| [Neelshah1810/Claude-Video-Skills](https://github.com/Neelshah1810/Claude-Video-Skills) | 57 | 11 个 Claude skill，用 HTML + MP4 制作动态图形视频（发布影片、解说视频、社交广告、数据故事），适用于 Claude 和 Claud… | [SAFE](https://agentskillshub.top/skill/Neelshah1810/Claude-Video-Skills/) |
| [STARDUSTLC666/dsh-remotion](https://github.com/STARDUSTLC666/dsh-remotion) | 54 | DeepSeek Harness React 视频工作台：Remotion skill、工程检索、模板库、Studio 预览、本地 MP4 导出、五套主题。 | [SAFE](https://agentskillshub.top/skill/STARDUSTLC666/dsh-remotion/) |
| [JJenglert1/remotion-claude-video](https://github.com/JJenglert1/remotion-claude-video) | 53 | Remotion + Claude Code 入门套件:不用时间线和 AE,用提示词写代码做视频 | [SAFE](https://agentskillshub.top/skill/JJenglert1/remotion-claude-video/) |
| [Johnson-Jia/video-clipforge](https://github.com/Johnson-Jia/video-clipforge) | 50 | AI 短视频制作系统：给一个想法，完成写稿、配音、画面和成片，基于 Claude Code + HyperFrames | [SAFE](https://agentskillshub.top/skill/Johnson-Jia/video-clipforge/) |
| [RajaskaJanuardani/motion-craft](https://github.com/RajaskaJanuardani/motion-craft) | 46 | Remotion 的 After Effects 级动态图形与拟人化视频编辑 skill：43 种风格、C1 样条相机、无缝转场和 48kHz 程序化音频 | [SAFE](https://agentskillshub.top/skill/RajaskaJanuardani/motion-craft/) |
| [edotheDev/claude-video-kit](https://github.com/edotheDev/claude-video-kit) | 45 | 用于 Claude Code 编辑视频和用代码制作动态影片的 agent 与 skill：真实影像、真实字体、测量声音。 | [SAFE](https://agentskillshub.top/skill/edotheDev/claude-video-kit/) |
| [krisuuu2/code-animation-skill](https://github.com/krisuuu2/code-animation-skill) | 45 | 纯代码动画的 Claude Code skill：Canvas 2D、WebGL、three.js、Blender 十种风格，不用 AI 图像或视频模型。 | [SAFE](https://agentskillshub.top/skill/krisuuu2/code-animation-skill/) |
| [iamsaipreetham/motion-design-skills](https://github.com/iamsaipreetham/motion-design-skills) | 42 | 五种动画风格的 Claude skills：3D 玩具、动态排版、手绘卡通、系统图和数据图表，描述想法即可生成 MP4。 | [SAFE](https://agentskillshub.top/skill/iamsaipreetham/motion-design-skills/) |
| [iart-ai/data-animation-skills](https://github.com/iart-ai/data-animation-skills) | 40 | Claude Code 的数据视频/动态信息图 skills：把 CSV 变成动态图表，每一帧数字都准确 | [SAFE](https://agentskillshub.top/skill/iart-ai/data-animation-skills/) |
| [Hmzbo/animation-skills](https://github.com/Hmzbo/animation-skills) | 39 | 面向AI编程agent的动画Skill仓库：Manim、Motion Canvas、Three.js、wgpu、Remotion、GSAP，代码渲染MP4动效 | [SAFE](https://agentskillshub.top/skill/Hmzbo/animation-skills/) |
| [cumalibilgic/cinematic-3d-video](https://github.com/cumalibilgic/cinematic-3d-video) | 39 | 使用 Three.js、headless Chrome 和 ffmpeg 制作 3D 动画风格视频的 Claude skill | [SAFE](https://agentskillshub.top/skill/cumalibilgic/cinematic-3d-video/) |
| [hildlabs/openrig-studio](https://github.com/hildlabs/openrig-studio) | 38 | 用 Claude Code、Codex CLI 或 API 密钥生成 Roblox R15 动画，预览、比较模型并发送到 Roblox Studio。 | [SAFE](https://agentskillshub.top/skill/hildlabs/openrig-studio/) |
| [GordenSun/react-bits-video](https://github.com/GordenSun/react-bits-video) | 33 | 整合 react-bits、Remotion 和 HyperFrames 的视频生成 Skill | [SAFE](https://agentskillshub.top/skill/GordenSun/react-bits-video/) |
| [bbylw/hyperframes-cn](https://github.com/bbylw/hyperframes-cn) | 31 | HyperFrames 开源框架：将 HTML、CSS、媒体与可定位动画转为确定性的 MP4 视频，可通过 CLI 或 skills 使用 | [SAFE](https://agentskillshub.top/skill/bbylw/hyperframes-cn/) |
| [kmilo93sd/agent-video-editor](https://github.com/kmilo93sd/agent-video-editor) | 29 | AI agents 的视频剪辑判断：节奏、剪辑、字幕、音频、色彩、缩略图；适用于各种视频，含 128 个 CC0 音效、26 个 CC0 图形和 meme 权… | [SAFE](https://agentskillshub.top/skill/kmilo93sd/agent-video-editor/) |
| [vawe-hq/vawe](https://github.com/vawe-hq/vawe) | 29 | 编写一个 HTML 页面，生成 MP4。面向 Claude Code、Codex 等 coding agent 的开源 HTML 转视频框架，免费的 Remo… | [SAFE](https://agentskillshub.top/skill/vawe-hq/vawe/) |
| [smwbev/framewright](https://github.com/smwbev/framewright) | 28 | 完全用代码生成短视频的 agent skill + 模板：单个 HTML 文件，每一帧都是纯函数 | [SAFE](https://agentskillshub.top/skill/smwbev/framewright/) |
| [Aaryan-Kapoor/video-production-skill](https://github.com/Aaryan-Kapoor/video-production-skill) | 24 | 把 AI agent 变成教育视频制作者:调研、分镜、旁白、动画、渲染、质检到交付 | [SAFE](https://agentskillshub.top/skill/Aaryan-Kapoor/video-production-skill/) |
| [daiyixiang666/hat9-motion](https://github.com/daiyixiang666/hat9-motion) | 24 | 九帽动效：口播转 16:9/9:16 动效成片，Claude Code/Codex agent skill，HyperFrames 渲染，无需 API key | [SAFE](https://agentskillshub.top/skill/daiyixiang666/hat9-motion/) |
| [mackswendhell/motion-code](https://github.com/mackswendhell/motion-code) | 24 | 完全用代码制作动画视频，支持 AI 配音，并提供视频编辑器（Remotion Studio）。包含 Canvas 2D 和 Blender 3D 风格，由 C… | [SAFE](https://agentskillshub.top/skill/mackswendhell/motion-code/) |
| [Rudywizz/rudywizz-motion](https://github.com/Rudywizz/rudywizz-motion) | 23 | 代码渲染动效的CLI与Claude Code skills：动态字体、3D标题、字幕、地图、角色、吉祥物与音乐，无需After Effects和AI视频模型。 | [CAUTION](https://agentskillshub.top/skill/Rudywizz/rudywizz-motion/) |
| [abhinavshrivastava950/Montara](https://github.com/abhinavshrivastava950/Montara) | 23 | AI 原生的自主视频制作系统:先理解内容再剪辑,用时间线中间表示规划叙事并调度渲染器和 agent | [SAFE](https://agentskillshub.top/skill/abhinavshrivastava950/Montara/) |
| [magichourhq/skills](https://github.com/magichourhq/skills) | 22 | 面向 Codex、Claude Code 等 agent 的 AI 媒体生成 skills，覆盖图片、视频和音频工作流 | [SAFE](https://agentskillshub.top/skill/magichourhq/skills/) |
| [usemosio/mosio](https://github.com/usemosio/mosio) | 22 | 面向 agent 的动效：用 HTML 编写视频场景，渲染确定性 MP4 | [SAFE](https://agentskillshub.top/skill/usemosio/mosio/) |
| [ahmadaryanto/tourisment-promotion-template](https://github.com/ahmadaryanto/tourisment-promotion-template) | 21 | 旅游宣传模板，用于制作目的地动画影片、曲线匹配剪辑、日落、月升、当地美食与同步音效的 Codex skill。 | [SAFE](https://agentskillshub.top/skill/ahmadaryanto/tourisment-promotion-template/) |
| [mostafaibrahem847-sudo/motion-skill](https://github.com/mostafaibrahem847-sudo/motion-skill) | 21 | 动效技术记录库，包含真实视频的逐帧精确拆解与完整制作指南，可交给剪辑师或 AI 编程 agent，文档数据均来自实际渲染并经解码帧核验的作品。 | [CAUTION](https://agentskillshub.top/skill/mostafaibrahem847-sudo/motion-skill/) |
| [ghostfeed-ai/skills](https://github.com/ghostfeed-ai/skills) | 20 | 用于 AI 视频广告、歌曲广告、UGC 视频和 TikTok 幻灯片的 Claude skills 和插件，运行于 Ghostfeed MCP 服务器。 | [SAFE](https://agentskillshub.top/skill/ghostfeed-ai/skills/) |
| [crawfordxx/xiaoma-studio](https://github.com/crawfordxx/xiaoma-studio) | 18 | 用代码制作 Opus 5.5 动效视频和 HTML 幻灯片的 skill：基于30条视频拆解的工作流、审美规则与确定性渲染引擎，适用于 agent | [SAFE](https://agentskillshub.top/skill/crawfordxx/xiaoma-studio/) |
| [doublesq97-ui/su-card-to-video](https://github.com/doublesq97-ui/su-card-to-video) | 18 | 基于 HyperFrames、GSAP 和 FFmpeg 的极简 HTML/CSS 卡片转视频入门 skill | [SAFE](https://agentskillshub.top/skill/doublesq97-ui/su-card-to-video/) |
| [gloweaseco-leo/hyperdirector](https://github.com/gloweaseco-leo/hyperdirector) | 18 | 基于 HyperFrames 的结构化 AI 视频制作 Hermes Skill Pack：brief → 分镜 → HTML → lint/渲染 | [SAFE](https://agentskillshub.top/skill/gloweaseco-leo/hyperdirector/) |
| [yubraaj11/ffmpeg-mcp](https://github.com/yubraaj11/ffmpeg-mcp) | 18 | 基于 FFmpeg 的 AI 视频编辑 MCP 服务：支持自动字幕、多平台格式、节拍剪辑、转场及一键视频生成。 | [SAFE](https://agentskillshub.top/skill/yubraaj11/ffmpeg-mcp/) |
| [reelstyles/reelstyles-free](https://github.com/reelstyles/reelstyles-free) | 17 | 适用于 Claude Code、Codex 和 Cursor 的免费视频风格，由 agent 用代码制作动画并在你的电脑上渲染，每周新增。 | [SAFE](https://agentskillshub.top/skill/reelstyles/reelstyles-free/) |
| [AnmolChandiok/claude-after-effects-skill](https://github.com/AnmolChandiok/claude-after-effects-skill) | 16 | Claude skill：将代码视频转换为可编辑的 After Effects 项目，含实时文本、形状图层、预合成、关键帧摄像机和音频。 | [SAFE](https://agentskillshub.top/skill/AnmolChandiok/claude-after-effects-skill/) |
| [Kimeur/motion-launch-videos](https://github.com/Kimeur/motion-launch-videos) | 16 | Claude Code 插件+skill：把短文案生成循环动态排版视频；单文件HTML，纯seek(t)、闭式弹簧、逐字运动、真实运动模糊，Playwrigh… | [SAFE](https://agentskillshub.top/skill/Kimeur/motion-launch-videos/) |
| [tmakersas/revid-skills](https://github.com/tmakersas/revid-skills) | 16 | 研究热门内容，制作短视频并发布到 TikTok、YouTube、Instagram 和 X。Revid MCP server 插件及 Claude、Curso… | [SAFE](https://agentskillshub.top/skill/tmakersas/revid-skills/) |
| [argus-metis/hermes-video-editing](https://github.com/argus-metis/hermes-video-editing) | 15 | Hermes Agent 的专业剪辑 skill:AI 字幕、去静音、场景检测、防抖和智能重构图 | [CAUTION](https://agentskillshub.top/skill/argus-metis/hermes-video-editing/) |
| [Safiullah-Rahu/claude-video-skills](https://github.com/Safiullah-Rahu/claude-video-skills) | 14 | 用代码制作视频的 Claude Code skills：支持解说、Instagram 风格短视频、原创剧集和 MV，共用配音、音乐、动画、渲染与 QA 引擎。 | [SAFE](https://agentskillshub.top/skill/Safiullah-Rahu/claude-video-skills/) |
| [aminghaseminia/blender-animation-skill](https://github.com/aminghaseminia/blender-animation-skill) | 14 | Blender 3D动画、动效、Remotion、Manim与FFmpeg的AI agent skills，可用Claude Code、Codex、Curso… | [SAFE](https://agentskillshub.top/skill/aminghaseminia/blender-animation-skill/) |
| [Liamrjohnston/shotlist](https://github.com/Liamrjohnston/shotlist) | 13 | 34 个适用于竖屏视频的电影级 Remotion 动态图形，附带为每行文案匹配合适镜头的 skill。 | [SAFE](https://agentskillshub.top/skill/Liamrjohnston/shotlist/) |
| [chrisopal/narrated-video-studio](https://github.com/chrisopal/narrated-video-studio) | 12 | Claude 视频制作 skill 和工具箱：题材模板、风格包、检查与模板迭代 | [CAUTION](https://agentskillshub.top/skill/chrisopal/narrated-video-studio/) |
| [iart-ai/text-message-video-skills](https://github.com/iart-ai/text-message-video-skills) | 12 | 面向 AI 编程 agent 的短信动画 skill，将聊天脚本转换为 iMessage/WhatsApp/SMS 对话视频，由 messages 数组渲染。 | [SAFE](https://agentskillshub.top/skill/iart-ai/text-message-video-skills/) |
| [jdjf39/video-creator-skills](https://github.com/jdjf39/video-creator-skills) | 12 | 用于视频剪辑和动态设计的 Claude Code skills：观看/收听任意视频、短视频剪辑、动态图形 | [SAFE](https://agentskillshub.top/skill/jdjf39/video-creator-skills/) |
| [yihui-dev/skillry-skills](https://github.com/yihui-dev/skillry-skills) | 12 | Skillry的87个Agent Skills：24个CreatorMotion B-roll特效、30个LaunchMotion场景、PPT、网站与OG图视频 | [SAFE](https://agentskillshub.top/skill/yihui-dev/skillry-skills/) |
| [FenomanSKY/Gainmotion](https://github.com/FenomanSKY/Gainmotion) | 11 | 面向 Claude Code 与多 agent AI 工作流的代码驱动动态图形 skills、可移植视频引擎及视觉 QA 手册编号合集。 | [SAFE](https://agentskillshub.top/skill/FenomanSKY/Gainmotion/) |
| [Shugar86/vids-studio](https://github.com/Shugar86/vids-studio) | 11 | 用 Codex 和 Claude Code 编辑 Google Vids 视频与系列；skill、本地 MCP 桥接、Chrome 扩展和共享监视器·RU/EN | [SAFE](https://agentskillshub.top/skill/Shugar86/vids-studio/) |
| [sb-dev/video-production-skills](https://github.com/sb-dev/video-production-skills) | 11 | 用于完整 AI 视频制作的 Agent Skills，涵盖角色设定、分镜、镜头制作、剪辑、母版制作与评估。 | [SAFE](https://agentskillshub.top/skill/sb-dev/video-production-skills/) |
| [Kanvis-chen/kanvis-cut](https://github.com/Kanvis-chen/kanvis-cut) | 10 | 开源AI视频剪辑动效Skill，支持WorkBuddy/Codex/Claude Code，含37种2D/3D镜头、6套风格包、手绘标注及1080P渲染器。 | [SAFE](https://agentskillshub.top/skill/Kanvis-chen/kanvis-cut/) |
| [Octonove/invokard-studio](https://github.com/Octonove/invokard-studio) | 10 | Claude Code、Codex、Antigravity、Gemini CLI、Cursor的skill与插件，用代码生成Python剪辑与React动画。 | [SAFE](https://agentskillshub.top/skill/Octonove/invokard-studio/) |
| [davidcervinka/vibe-editing](https://github.com/davidcervinka/vibe-editing) | 10 | 视频版的 vibe coding：通过和 Claude Code 对话完成发布片、活动回顾片和 Reels 的剪辑、配乐与交付 | [SAFE](https://agentskillshub.top/skill/davidcervinka/vibe-editing/) |
| [molkex/mcp-flow-google](https://github.com/molkex/mcp-flow-google) | 10 | Google Flow 的 MCP 服务器：在 Claude Code、Cursor 等客户端里用 Veo 生成视频、Nano Banana 生成图片 | [SAFE](https://agentskillshub.top/skill/molkex/mcp-flow-google/) |
| [resemble-ai/remotion-resemble-skill](https://github.com/resemble-ai/remotion-resemble-skill) | 10 |  | [SAFE](https://agentskillshub.top/skill/resemble-ai/remotion-resemble-skill/) |
| [VasiniDevi/motion-skills](https://github.com/VasiniDevi/motion-skills) | 9 | 给 AI agent 用的编程式动效设计 skills：用 Python 做动态图形、动态排版、数据可视化和幻灯片 | [SAFE](https://agentskillshub.top/skill/VasiniDevi/motion-skills/) |
| [aisnote/kairoframe](https://github.com/aisnote/kairoframe) | 9 | KairoFrame：原生视频渲染器，将HTML/Hyperframes、网页与媒体转为MP4等，支持音效、HDR和GPU编码，附Claude Code插件。 | [SAFE](https://agentskillshub.top/skill/aisnote/kairoframe/) |
| [chenyuxiaojin/cyxj-remotion-starter](https://github.com/chenyuxiaojin/cyxj-remotion-starter) | 9 | 用 Claude Code 指挥 Remotion 出视频的工作台脚手架：三层架构 + hooks 守规矩 + skills 编排流程，作者陈与小金 | [SAFE](https://agentskillshub.top/skill/chenyuxiaojin/cyxj-remotion-starter/) |
| [diko0071/remotion-video-skills](https://github.com/diko0071/remotion-video-skills) | 9 | Remotion 视频工厂:用代码生成可复现的产品视频,附可复用的动效套件 | [SAFE](https://agentskillshub.top/skill/diko0071/remotion-video-skills/) |
| [oxygenframe/oxframe-sdk](https://github.com/oxygenframe/oxframe-sdk) | 9 | AI agent 的 Rust 动态图形：async fn 场景；oxframe check 返回分镜和修复报告；确定性渲染MP4等格式，无需浏览器或Node | [SAFE](https://agentskillshub.top/skill/oxygenframe/oxframe-sdk/) |
| [synchronicity-labs/skills](https://github.com/synchronicity-labs/skills) | 9 | labs agent skills：口型同步、说话照片、AI视频对话、配音、本地化、批量同步；支持Claude Code、Codex、Cursor等 | [SAFE](https://agentskillshub.top/skill/synchronicity-labs/skills/) |
| [Hostlife22/art-motion](https://github.com/Hostlife22/art-motion) | 8 | 面向 AI 编程 agent 的动画工具包与 skill：35 种艺术风格、Canvas 动态图形、角色动画、解说视频及 FFmpeg 渲染。 | [SAFE](https://agentskillshub.top/skill/Hostlife22/art-motion/) |
| [fish2lab/lightbox](https://github.com/fish2lab/lightbox) | 8 | 将照片文件夹转为灯箱4K视频，支持35mm、中画幅、4x5胶片、负片、幻灯片与去色罩，含CLI及Claude Code、Codex的agent skill。 | [SAFE](https://agentskillshub.top/skill/fish2lab/lightbox/) |
| [liaojianquan9-source/ljq-broll-video-generator](https://github.com/liaojianquan9-source/ljq-broll-video-generator) | 8 | 基于参考素材打点、抽帧、拆解,用 Remotion 生成可编辑 B-roll 的 Codex Skill | [SAFE](https://agentskillshub.top/skill/liaojianquan9-source/ljq-broll-video-generator/) |
| [patraxo/ltx2-vidgen-skill](https://github.com/patraxo/ltx2-vidgen-skill) | 8 | 通过 Claude Code skill 在自己的 Modal GPU 上自托管 LTX-2.3：t2v、i2v、关键帧、v2v 和同步音频 | [SAFE](https://agentskillshub.top/skill/patraxo/ltx2-vidgen-skill/) |
| [shaderera/shaderera](https://github.com/shaderera/shaderera) | 8 | 用代码为专家及其 AI agents 制作视频：影片是 render(t)。支持确定性检查、H.264/ProRes 渲染、审核和按版位交付，提供 MCP s… | [SAFE](https://agentskillshub.top/skill/shaderera/shaderera/) |
| [vibe-motion/remotion-starter](https://github.com/vibe-motion/remotion-starter) | 8 | 用 Claude Code 指挥 Remotion 出视频的工作台脚手架：三层架构 + hooks 守规矩 + skills 编排流程，陈与小金维护 | [SAFE](https://agentskillshub.top/skill/vibe-motion/remotion-starter/) |
| [fahmid-juboraj/reelforge](https://github.com/fahmid-juboraj/reelforge) | 7 | Make videos with Claude Code: AI motion graphics, YouTube Shorts & TikTok captions, kinetic typography, 3D shaders. GPU-rendered MP4 with beat-synced… | [SAFE](https://agentskillshub.top/skill/fahmid-juboraj/reelforge/) |
| [github774/claude-video-studio](https://github.com/github774/claude-video-studio) | 7 | Claude Code 视频入口：路由 HyperFrames、Remotion 等 skill，用零依赖 ffmpeg MCP 剪辑并 QA 检查交付物。 | [SAFE](https://agentskillshub.top/skill/github774/claude-video-studio/) |
| [hraness/slopcamera](https://github.com/hraness/slopcamera) | 7 | 让 Codex、Claude Code 从可反复修改的源文件生成图片、图表、动画、3D 场景、Blender 影片和剪辑视频 | [SAFE](https://agentskillshub.top/skill/hraness/slopcamera/) |
| [make-pictures/make-pictures-studio](https://github.com/make-pictures/make-pictures-studio) | 7 | Google Antigravity和Claude Code的开源60帧视频即代码工作室与视觉套件，基于Remotion、Three.js、ElevenLabs | [SAFE](https://agentskillshub.top/skill/make-pictures/make-pictures-studio/) |
| [superyhee/hypr-video-skills](https://github.com/superyhee/hypr-video-skills) | 7 | Claude Code skill：将自然语言转换为MP4视频，支持动画、转场、字幕和50多种效果，可通过终端npx使用。 | [SAFE](https://agentskillshub.top/skill/superyhee/hypr-video-skills/) |
| [syydaniel/skills](https://github.com/syydaniel/skills) | 7 | 我用 Claude Code 做视频的 skill 总表，带安装脚本和插件市场。 | [SAFE](https://agentskillshub.top/skill/syydaniel/skills/) |
| [BAKUGOS1/video-studio](https://github.com/BAKUGOS1/video-studio) | 6 | 用于Claude Code和Codex的便携AI视频制作skill：HyperFrames、Remotion、Shotcraft执导与fal.ai工作流。 | [SAFE](https://agentskillshub.top/skill/BAKUGOS1/video-studio/) |
| [DbgKinggg/plotbeat](https://github.com/DbgKinggg/plotbeat) | 6 | HyperFrames 原生数据可视化模板与生成确定性图表视频的 AI skill | [SAFE](https://agentskillshub.top/skill/DbgKinggg/plotbeat/) |
| [Duongvu05/claude-video-skills](https://github.com/Duongvu05/claude-video-skills) | 6 | Claude Code skills，用于通过代码绘制不露脸 YouTube 动画视频（2D 长视频、3D 短视频、火柴人短视频） | [SAFE](https://agentskillshub.top/skill/Duongvu05/claude-video-skills/) |
| [WanessaCelys/claude-google-flow](https://github.com/WanessaCelys/claude-google-flow) | 6 | Claude Code skill，用自有Chrome在Google Flow(Nano Banana、Omni)生图和视频，生成前显示积分，与Google无关 | [SAFE](https://agentskillshub.top/skill/WanessaCelys/claude-google-flow/) |
| [kirasvg/cutctl](https://github.com/kirasvg/cutctl) | 6 | 面向 AI agent 的本地视频编辑引擎与 MCP 服务器。可自行渲染视频，无需剪辑软件，支持受保护编辑、字节级精确撤销、自动质检和 Resolve 交接。 | [SAFE](https://agentskillshub.top/skill/kirasvg/cutctl/) |
| [siegerts/skill-canvas-video](https://github.com/siegerts/skill-canvas-video) | 6 | 使用 HTML5 Canvas 和 JavaScript 创建可导出为 MP4 的动画视频的 agent skill | [SAFE](https://agentskillshub.top/skill/siegerts/skill-canvas-video/) |
| [wzslr321/fixtape](https://github.com/wzslr321/fixtape) | 6 | 将 bug 及其修复录制成一个简短的前后对比 MP4。适用于 Claude Code 和 Codex 的 agent skill。 | [SAFE](https://agentskillshub.top/skill/wzslr321/fixtape/) |
| [aiwalakapil/awk-studio](https://github.com/aiwalakapil/awk-studio) | 5 | AI Wala Kapil Studio：面向视频创作者的 Claude Code skills（AI 创作者大师课） | [SAFE](https://agentskillshub.top/skill/aiwalakapil/awk-studio/) |
| [cmak34/claude-remotion-skill](https://github.com/cmak34/claude-remotion-skill) | 5 | Claude skill - 使用 Remotion 生成视频。 | [SAFE](https://agentskillshub.top/skill/cmak34/claude-remotion-skill/) |
| [conceptmates/kiln-3d](https://github.com/conceptmates/kiln-3d) | 5 | 面向 AI agent 的开源 3D 与视频工作室，供 Claude Code、Codex、Cursor 文本写场景并本地渲染，含 MCP、skills、路径… | [SAFE](https://agentskillshub.top/skill/conceptmates/kiln-3d/) |
| [inematds/hyperframes-student-kit](https://github.com/inematds/hyperframes-student-kit) | 5 | 葡萄牙语 AI 视频编辑工具包（Codex 和 Claude Code），使用 HyperFrames 和 GSAP | [SAFE](https://agentskillshub.top/skill/inematds/hyperframes-student-kit/) |
| [jzferrell26/auto-video-agent](https://github.com/jzferrell26/auto-video-agent) | 5 | Codex、Claude Code 和 Cursor本地视频编辑工具，用Remotion、FFmpeg、6种动效及可选HeyGen形象制作带字幕短视频和课程。 | [SAFE](https://agentskillshub.top/skill/jzferrell26/auto-video-agent/) |
| [lastpack/claude-resolve-mcp](https://github.com/lastpack/claude-resolve-mcp) | 5 | Lua桥接与MCP让Claude在DaVinci Resolve(含免费版)剪辑时间线、加Fusion动效与Remotion动态文字、混音、渲染及质检。 | [SAFE](https://agentskillshub.top/skill/lastpack/claude-resolve-mcp/) |
| [wzwailr/creating-explainer-videos-skill](https://github.com/wzwailr/creating-explainer-videos-skill) | 5 | 可执行的 Agent Skill，将研究的机制转为旁白同步的 HTML/SVG/GSAP 讲解视频，含模板、TTS、FFmpeg 渲染及发布质检。 | [SAFE](https://agentskillshub.top/skill/wzwailr/creating-explainer-videos-skill/) |
| [huaxialucaicaizi/opus5.5-video-skills-](https://github.com/huaxialucaicaizi/opus5.5-video-skills-) | 1 | 让 Claude Code、Codex 等 AI Agent 通过代码制作视频：分镜、逐帧渲染、MP4、质检与审片 | [CAUTION](https://agentskillshub.top/skill/huaxialucaicaizi/opus5.5-video-skills-/) |
| [zenitlab/video-as-code](https://github.com/zenitlab/video-as-code) | 1 | 用 Claude Opus 5.5 编写代码制作视频：研究、脚本、配音、音乐、剪辑、自动检查，并导出抖音、小红书和微信视频号竖屏剪辑。 | [SAFE](https://agentskillshub.top/skill/zenitlab/video-as-code/) |

<a id="type-promo"></a>
## 📣 产品宣传与演示

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-promo)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/Tejashmakwana/motionmaxxing"><img src="assets/previews/Tejashmakwana__motionmaxxing.gif" width="260" alt="Tejashmakwana/motionmaxxing"></a><br><sub><a href="https://github.com/Tejashmakwana/motionmaxxing">Tejashmakwana/motionmaxxing</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/charlie947/motion-graphics-skills"><img src="assets/previews/charlie947__motion-graphics-skills.gif" width="260" alt="charlie947/motion-graphics-skills"></a><br><sub><a href="https://github.com/charlie947/motion-graphics-skills">charlie947/motion-graphics-skills</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/s1dashu/video-director"><img src="assets/previews/s1dashu__video-director.jpg" width="260" alt="s1dashu/video-director"></a><br><sub><a href="https://github.com/s1dashu/video-director">s1dashu/video-director</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | 5.5k | 一镜到底的动效影片 skill:每个节拍由上一个自然生长,用于产品发布片和功能演示 | [SAFE](https://agentskillshub.top/skill/feitangyuan/onetake/) |
| [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | 2.6k | 用于提升动态设计效果的 agent skill，将 AI slop 视频处理成动态设计师制作的影片。 | [SAFE](https://agentskillshub.top/skill/Tejashmakwana/motionmaxxing/) |
| [echris6/motion-video-kit](https://github.com/echris6/motion-video-kit) | 1.6k | 商业视频的 Claude Code skill 套件:独立评审循环、28 部发布片提炼的动效原则、音效设计和 Three.js 模式 | [SAFE](https://agentskillshub.top/skill/echris6/motion-video-kit/) |
| [charlie947/motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) | 1.2k | 13 个发布级动效 Claude Code skill,每一帧都是代码,不用 AE 和视频生成模型 | [SAFE](https://agentskillshub.top/skill/charlie947/motion-graphics-skills/) |
| [op7418/guizang-product-video-skill](https://github.com/op7418/guizang-product-video-skill) | 1.1k | 归藏 product video skill：复用真实产品组件和设计语言，用代码制作软件更新宣传片，支持 Claude Code 和 Codex | [SAFE](https://agentskillshub.top/skill/op7418/guizang-product-video-skill/) |
| [s1dashu/video-director](https://github.com/s1dashu/video-director) | 1.0k | 为软件制作产品宣传片的 agent skill，支持 3D 实拍 UI、配音、配乐和剪辑。 | [SAFE](https://agentskillshub.top/skill/s1dashu/video-director/) |
| [howseen-ai/claude-motion-design](https://github.com/howseen-ai/claude-motion-design) | 995 | 用纯代码做动效设计视频的 Claude Code skill:HTML + Playwright + ffmpeg,不用 AE 和 Remotion | [CAUTION](https://agentskillshub.top/skill/howseen-ai/claude-motion-design/) |
| [AbubakrChan/product-launch-motion](https://github.com/AbubakrChan/product-launch-motion) | 662 | 代码生成产品发布视频的 Claude Code skill：单形连续变形、弹簧动效、光标驱动变化、节拍同步 SFX、60 fps 动态模糊。v2适配 Clau… | [SAFE](https://agentskillshub.top/skill/AbubakrChan/product-launch-motion/) |
| [Ajian-Motion/ajian-motion](https://github.com/Ajian-Motion/ajian-motion) | 641 | 程序化人体动画，支持可编辑手势、姿态重建、离线查看器及 Codex Skill。 | [SAFE](https://agentskillshub.top/skill/Ajian-Motion/ajian-motion/) |
| [talsiach/take-one](https://github.com/talsiach/take-one) | 610 | 用一行文字制作短片的 Claude Code skill | [SAFE](https://agentskillshub.top/skill/talsiach/take-one/) |
| [Kianzzz/xilo-opus-video](https://github.com/Kianzzz/xilo-opus-video) | 510 | 用 Claude Opus 5.5 写代码做视频:先给三个方案和预览,确认后逐帧渲染成片 | [SAFE](https://agentskillshub.top/skill/Kianzzz/xilo-opus-video/) |
| [geekjourneyx/hyperframes-motion-director](https://github.com/geekjourneyx/hyperframes-motion-director) | 493 | 中文优先的 HyperFrames 动效视频制作 Agent Skill，素材可来自文章、产品、网站和 README | [SAFE](https://agentskillshub.top/skill/geekjourneyx/hyperframes-motion-director/) |
| [atharvamhaske/viral-hook-launch](https://github.com/atharvamhaske/viral-hook-launch) | 458 | Agent skill：输入网站链接，输出 7 秒发布视频。读取 Logo、配色、字体和截图，使用 Remotion 渲染。 | [SAFE](https://agentskillshub.top/skill/atharvamhaske/viral-hook-launch/) |
| [Jane-xiaoer/paper-collage-ad-codex](https://github.com/Jane-xiaoer/paper-collage-ad-codex) | 432 | 用于完整剪纸拼贴广告制作的 Codex skill，支持本地 IndexTTS-2 声音克隆、动画、音频和 MP4 质检 | [SAFE](https://agentskillshub.top/skill/Jane-xiaoer/paper-collage-ad-codex/) |
| [aaitor/skill-video-studio](https://github.com/aaitor/skill-video-studio) | 423 | Claude Code 产品视频 skill：真实浏览器录制、品牌构图和本地母版制作。 | [SAFE](https://agentskillshub.top/skill/aaitor/skill-video-studio/) |
| [remi-kailli/blender-procedural-animation-skill](https://github.com/remi-kailli/blender-procedural-animation-skill) | 380 | 用Python在Blender中执导、制作动画、审核并交付3D短片的Agent skill，含multi-agent质检流程（黄金姿势、12原则、手部、接触） | [SAFE](https://agentskillshub.top/skill/remi-kailli/blender-procedural-animation-skill/) |
| [tugrawork-creator/saas-motion-kit](https://github.com/tugrawork-creator/saas-motion-kit) | 363 | 用 HyperFrames + Claude Code 为软件产品做宣传和动效视频：调性矩阵、多样性审查、24 种转场、100 个分镜主题 | [SAFE](https://agentskillshub.top/skill/tugrawork-creator/saas-motion-kit/) |
| [systoai-design/astra-animation](https://github.com/systoai-design/astra-animation) | 318 | 教任意模型制作电影感 3D 产品片的 agent skill：包含连续运镜、生动角色、卡点动作、原创音效与渲染检查，曾用于制作 Pragma 品牌片。 | [SAFE](https://agentskillshub.top/skill/systoai-design/astra-animation/) |
| [kingselyjoe/video-shotcraft-dsh](https://github.com/kingselyjoe/video-shotcraft-dsh) | 255 | 面向 DeepSeek Harness 的电影感产品视频 Agent Skill，含 152 张镜头配方卡、Remotion 模板和音频资产 | [SAFE](https://agentskillshub.top/skill/kingselyjoe/video-shotcraft-dsh/) |
| [codesiddhant/3d-animator-lite](https://github.com/codesiddhant/3d-animator-lite) | 253 | Claude Code、Codex、Antigravity的3D动画skill：纯three.js+shaders文生4K MP4，无需视频模型或Blender | [SAFE](https://agentskillshub.top/skill/codesiddhant/3d-animator-lite/) |
| [Sunwood-ai-labs/hyperframes-motion-reel-skill](https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill) | 243 | Claude Code skill：HyperFrames节拍同步动画（HTML+GSAP+SVG+Canvas），120BPM/60FPS转MP4 | [SAFE](https://agentskillshub.top/skill/Sunwood-ai-labs/hyperframes-motion-reel-skill/) |
| [maobao-ai/banana3-3d-poster](https://github.com/maobao-ai/banana3-3d-poster) | 242 | Nano Banana 3 RGBA与HyperFrames将单图转60fps 3D动态海报，自动文案无形变，Antigravity Agent Skill | [SAFE](https://agentskillshub.top/skill/maobao-ai/banana3-3d-poster/) |
| [Finderchangchang/promo-video-skill](https://github.com/Finderchangchang/promo-video-skill) | 203 | 让 DeepSeek 这类便宜模型也能用 Remotion 做竖版宣传片的 skill，覆盖软件、餐饮、电商、教育、美业、文旅，中英双语 | [SAFE](https://agentskillshub.top/skill/Finderchangchang/promo-video-skill/) |
| [gnawbit/tabretake](https://github.com/gnawbit/tabretake) | 196 | 从JSON步骤或录屏生成可重复Web演示、README GIF和9:16视频；Claude Code、Codex、Cursor本地CLI与Agent Skill | [SAFE](https://agentskillshub.top/skill/gnawbit/tabretake/) |
| [bestagentkits/motion-video-skill](https://github.com/bestagentkits/motion-video-skill) | 191 | 用 HyperFrames（HTML + GSAP）做卡点 1080p 动态图形视频的 agent skill，含 AI 配音、字幕、音效和配乐 | [SAFE](https://agentskillshub.top/skill/bestagentkits/motion-video-skill/) |
| [gmpetrov/agent-screenplay](https://github.com/gmpetrov/agent-screenplay) | 158 | Beautiful screen recordings, made by your favorite AI agent. | [SAFE](https://agentskillshub.top/skill/gmpetrov/agent-screenplay/) |
| [Hash-7777/Opus-5.6_blender_motion_graphics_skill](https://github.com/Hash-7777/Opus-5.6_blender_motion_graphics_skill) | 138 | 开源 AI agent skill，在 Blender 中将一句话转为 3D 动态图形视频，支持声音克隆、原创音乐与基于心理学的开场钩子。 | [SAFE](https://agentskillshub.top/skill/Hash-7777/Opus-5.6_blender_motion_graphics_skill/) |
| [kangarooking/promo-creator-skills](https://github.com/kangarooking/promo-creator-skills) | 137 | 产品宣传视频创作 Skills：从产品判断、分镜、素材、HyperFrames 剪辑到 BGM 设计的完整 agent 工作流 | [SAFE](https://agentskillshub.top/skill/kangarooking/promo-creator-skills/) |
| [Phantom-Con-Artist/unparalleled-motion-design](https://github.com/Phantom-Con-Artist/unparalleled-motion-design) | 136 | 让编程 agent（优先 Claude Code）执导动态图形视频而非幻灯片的 skills：真实品牌套件、2D/3D 混合、有效衔接与经核验输出。 | [SAFE](https://agentskillshub.top/skill/Phantom-Con-Artist/unparalleled-motion-design/) |
| [sub-level/marketing-videos](https://github.com/sub-level/marketing-videos) | 135 | 用 coding agent 制作视频：Remotion、Claude Code skills 与 AI 素材流程 | [SAFE](https://agentskillshub.top/skill/sub-level/marketing-videos/) |
| [useapi/muse-api](https://github.com/useapi/muse-api) | 118 | Meta Muse API（muse.ai）和托管MCP server，支持Claude Code、Cursor、VS Code，生成图片和带声音的10秒视频。 | [SAFE](https://agentskillshub.top/skill/useapi/muse-api/) |
| [firmanjp/ui-video-showcase](https://github.com/firmanjp/ui-video-showcase) | 115 | Claude Code skill：将 React 区块转为电影感产品视频（3D 倾斜、镜头漫游、景深、MP4） | [SAFE](https://agentskillshub.top/skill/firmanjp/ui-video-showcase/) |
| [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills) | 114 | 基于 HyperFrames 的动态图形 skill:创意指导加制作,做品牌片、动态文字、2D/3D 和程序化视频 | [SAFE](https://agentskillshub.top/skill/imMamdouhaboammar/motion-graphics-skills/) |
| [leosssvip-dot/remotion-ad-video-skill](https://github.com/leosssvip-dot/remotion-ad-video-skill) | 112 | 让 AI 编程 agent 根据 URL 创建 Remotion 广告视频项目，无需视频生成模型 | [SAFE](https://agentskillshub.top/skill/leosssvip-dot/remotion-ad-video-skill/) |
| [Avijit07x/cursorcam](https://github.com/Avijit07x/cursorcam) | 109 | 让 AI agent 制作演示视频。CursorCam 点击 Web 应用并生成 MP4，放大每次点击，支持 MCP agent、Claude Code 或… | [SAFE](https://agentskillshub.top/skill/Avijit07x/cursorcam/) |
| [noamdorr/saas-product-demo-video](https://github.com/noamdorr/saas-product-demo-video) | 108 | 用于在 Remotion 中制作 20-45 秒 SaaS 产品演示视频的 skill，使用 Claude Code 构建，方法不依赖特定 LLM。 | [SAFE](https://agentskillshub.top/skill/noamdorr/saas-product-demo-video/) |
| [Mort1d/motion-graphics-skills](https://github.com/Mort1d/motion-graphics-skills) | 107 | 用代码做展示级动态图形,每支视频配原创配乐的 agent skill | [SAFE](https://agentskillshub.top/skill/Mort1d/motion-graphics-skills/) |
| [brewed-ops/KapeCut](https://github.com/brewed-ops/KapeCut) | 106 | Claude Code 的动态设计与视频编辑器：Claude 将每个场景编写为代码 | [SAFE](https://agentskillshub.top/skill/brewed-ops/KapeCut/) |
| [krisyangdev/motionboard](https://github.com/krisyangdev/motionboard) | 98 | Apple、Linear发布影片的镜头语言，以代码重构供你的agent使用。含38种配方和制作产品发布影片的skill。 | [SAFE](https://agentskillshub.top/skill/krisyangdev/motionboard/) |
| [Lother13501350/throughline](https://github.com/Lother13501350/throughline) | 95 | 从一个创意制作品牌影片的 Claude skill：调研、隐喻、分镜、素材、动效、音效、预览、成片 | [SAFE](https://agentskillshub.top/skill/Lother13501350/throughline/) |
| [mografy/mografy](https://github.com/mografy/mografy) | 94 | 用 Claude Code 或 Codex 创建、预览并导出 Canvas 动态图形，本地优先且开源，支持 MP4、Lottie 和 SVGA 导出。 | [SAFE](https://agentskillshub.top/skill/mografy/mografy/) |
| [revfactory/showreel](https://github.com/revfactory/showreel) | 89 | 端到端制作韩语动态图形视频的 Claude Code skill：简报、研究、脚本、ElevenLabs 旁白、音乐、图像、确定性 HTML 渲染、混音和自动… | [SAFE](https://agentskillshub.top/skill/revfactory/showreel/) |
| [muchuanhung/make-demo-video](https://github.com/muchuanhung/make-demo-video) | 84 | 使用 Claude Code 制作演示视频脚本 | [SAFE](https://agentskillshub.top/skill/muchuanhung/make-demo-video/) |
| [huypham85/app-3d-video-skill](https://github.com/huypham85/app-3d-video-skill) | 77 | Claude Code skills：为 iOS app 制作 20 秒 3D 视频（SceneKit iPhone、按压 UI 的吉祥物、原创配乐），完全在… | [SAFE](https://agentskillshub.top/skill/huypham85/app-3d-video-skill/) |
| [openclips/skills](https://github.com/openclips/skills) | 75 | OpenClips MCP 服务器与 skill，用于生成品牌一致的视频广告、短视频和轮播图。含 14 个 Style Packs，渲染前提供精确费用。 | [CAUTION](https://agentskillshub.top/skill/openclips/skills/) |
| [rjmahesh/ui-redline-walkthrough](https://github.com/rjmahesh/ui-redline-walkthrough) | 68 | Claude skill：将前后 UI 截图制作成动画红线演示视频（红色墨迹标注、UI 变形、MP4 导出） | [SAFE](https://agentskillshub.top/skill/rjmahesh/ui-redline-walkthrough/) |
| [soyenriquerocha/motion-architect](https://github.com/soyenriquerocha/motion-architect) | 65 | 面向 Claude Code 的动效 agent。提供视频、图片和品牌素材，可设计、制作动画并渲染 9:16、16:9、1:1 和 4:5，全部本地运行。 | [SAFE](https://agentskillshub.top/skill/soyenriquerocha/motion-architect/) |
| [Phantom-Con-Artist/jatraa](https://github.com/Phantom-Con-Artist/jatraa) | 56 | 与AI agent共享的动态设计工作室，在可共同编辑、测量和撤销的时间轴实时制作影片，支持Claude Code、Codex及任意MCP agent，开发中。 | [CAUTION](https://agentskillshub.top/skill/Phantom-Con-Artist/jatraa/) |
| [axtonliu/video-illustrator](https://github.com/axtonliu/video-illustrator) | 56 | 用你的声音和真实素材做短片的 agent skill,画风可任选 | [SAFE](https://agentskillshub.top/skill/axtonliu/video-illustrator/) |
| [trunghaiy/appshot](https://github.com/trunghaiy/appshot) | 56 | 用 TypeScript 配置生成 App Store 和 Google Play 预览视频与截图，基于 Remotion，附带 agent skills | [SAFE](https://agentskillshub.top/skill/trunghaiy/appshot/) |
| [byungjunjang/motion-graphic-video](https://github.com/byungjunjang/motion-graphic-video) | 52 | 根据参考制作完整动态图形视频的 Claude Code / Codex agent | [SAFE](https://agentskillshub.top/skill/byungjunjang/motion-graphic-video/) |
| [norahe0304-art/30x-video](https://github.com/norahe0304-art/30x-video) | 52 | 输入一个 URL，输出产品发布视频的 Claude Code skill（Remotion + React），内置 16 条审美准则，不用模板 | [SAFE](https://agentskillshub.top/skill/norahe0304-art/30x-video/) |
| [Zane-0x5a/remotion-director](https://github.com/Zane-0x5a/remotion-director) | 51 | Claude Code 插件:从一句话需求设计并制作完整动效作品,按真实渲染帧做评审循环 | [SAFE](https://agentskillshub.top/skill/Zane-0x5a/remotion-director/) |
| [every-app/video-skills](https://github.com/every-app/video-skills) | 49 | Make great videos about your product 10x faster. | [SAFE](https://agentskillshub.top/skill/every-app/video-skills/) |
| [luvio-arlan/hometown-arc-film](https://github.com/luvio-arlan/hometown-arc-film) | 49 | 用 AI 为家乡制作 20 秒、37 镜动态城市宣传片的 Agent skill，附《吉林·咫尺万象》完整范例 | [SAFE](https://agentskillshub.top/skill/luvio-arlan/hometown-arc-film/) |
| [new-xp/ultrademo](https://github.com/new-xp/ultrademo) | 48 | 为网站、SaaS 应用等自动生成演示视频的工具，通过 Claude Code skill 执行 | [SAFE](https://agentskillshub.top/skill/new-xp/ultrademo/) |
| [BayramAnnakov/remotion-video-director](https://github.com/BayramAnnakov/remotion-video-director) | 47 | 交互式 Claude Code skill，通过专家引导的讨论来制作 Remotion 视频 | [SAFE](https://agentskillshub.top/skill/BayramAnnakov/remotion-video-director/) |
| [acooldora/launch-video-skills](https://github.com/acooldora/launch-video-skills) | 45 | Claude Code skill，用于在 Remotion 中一次生成符合品牌风格的发布视频，附 7 个前后对比示例。 | [SAFE](https://agentskillshub.top/skill/acooldora/launch-video-skills/) |
| [mattivilola/brag-codex](https://github.com/mattivilola/brag-codex) | 43 | latent-spaces/brag 的 Codex 兼容版，用于制作 HyperFrames 发布视频 | [SAFE](https://agentskillshub.top/skill/mattivilola/brag-codex/) |
| [SallyRS/video-director](https://github.com/SallyRS/video-director) | 41 | Claude Code skill：指导短视频从简报到渲染，涵盖设计、分镜、动效、HyperFrames构建与渲染检查。规则来自59部影片，含8种类型、57种… | [SAFE](https://agentskillshub.top/skill/SallyRS/video-director/) |
| [crimeacs/product-demo-director](https://github.com/crimeacs/product-demo-director) | 39 | 把产品素材和原始录屏做成按旁白节奏剪辑的演示片,由 Codex 或 Claude Code 指挥剪辑、缩放、渲染和质检 | [SAFE](https://agentskillshub.top/skill/crimeacs/product-demo-director/) |
| [OrrrGE/autoRecording](https://github.com/OrrrGE/autoRecording) | 37 | 一个 Claude Code skill，用于录制、渲染并解说 Web 应用演示视频。 | [SAFE](https://agentskillshub.top/skill/OrrrGE/autoRecording/) |
| [Octonove/octorig-studio](https://github.com/Octonove/octorig-studio) | 36 | 让3D角色说话：本地一条命令将 GLB 和语音转为视频与动画 GLB，支持静态模型绑定，可通过 MCP 在 Claude Code 或 Codex 中调用。 | [SAFE](https://agentskillshub.top/skill/Octonove/octorig-studio/) |
| [dlazy-ai/ai-product-video](https://github.com/dlazy-ai/ai-product-video) | 35 | 把产品做成电影感宣传视频的 agent skill：152 张镜头配方卡、209 种风格变体、149 个音效、10 镜头模板 | [SAFE](https://agentskillshub.top/skill/dlazy-ai/ai-product-video/) |
| [iart-ai/ad-video-skills](https://github.com/iart-ai/ad-video-skills) | 35 | Claude Code 的广告视频 skills：把一个动态图形模板批量做成符合品牌、可 A/B 测试的广告素材、发布片和用户证言短片 | [SAFE](https://agentskillshub.top/skill/iart-ai/ad-video-skills/) |
| [memex-lab/product-launch-video-skill](https://github.com/memex-lab/product-launch-video-skill) | 35 | 用 Remotion 制作电影感产品发布视频的 AI agent skill | [SAFE](https://agentskillshub.top/skill/memex-lab/product-launch-video-skill/) |
| [soundza/soundkit](https://github.com/soundza/soundkit) | 33 | 用于 Remotion 和 React 的免费音效：通过 shadcn 指令添加 250 个 CC0 音频，包含自动对齐帧的 agent skill。 | [SAFE](https://agentskillshub.top/skill/soundza/soundkit/) |
| [51bodila/chatgpt-launch-video](https://github.com/51bodila/chatgpt-launch-video) | 32 | 将任意网站链接粘贴到 Codex，即可生成发布视频。基于 HyperFrames 为 GPT-6.3 Astra 构建。 | [CAUTION](https://agentskillshub.top/skill/51bodila/chatgpt-launch-video/) |
| [rolldot/rolldot](https://github.com/rolldot/rolldot) | 32 | Remotion组件库与免费视频模板，用于React产品演示与发布视频，含shadcn registry、MCP server和agent skill，MIT。 | [SAFE](https://agentskillshub.top/skill/rolldot/rolldot/) |
| [chacha95/demo-video-creator](https://github.com/chacha95/demo-video-creator) | 31 | Agent skill：产品 URL → 16:9 发布影片（EN/KO）。真实 UI 录屏、一次性 VO、节拍同步动效、−14 LUFS MP4。 | [SAFE](https://agentskillshub.top/skill/chacha95/demo-video-creator/) |
| [tayyab-ilyas/trailerkit](https://github.com/tayyab-ilyas/trailerkit) | 31 | 将仓库转为发布视频：agent skill 和 MCP server 读取代码、生成分镜、将 UI 重建为 HTML，并渲染为带配乐的 MP4。 | [SAFE](https://agentskillshub.top/skill/tayyab-ilyas/trailerkit/) |
| [Arman-Luthra/aftr](https://github.com/Arman-Luthra/aftr) | 30 | After Effects 版的 Puppeteer：用 Claude Code 操作 AE 制作可用于生产的视频 | [SAFE](https://agentskillshub.top/skill/Arman-Luthra/aftr/) |
| [timscheuerai/launch-video-kit](https://github.com/timscheuerai/launch-video-kit) | 30 | 将网站制作成自有品牌发布视频：URL品牌套件、钩子+主体模板、Claude Code和Codex的10个agent skill、免费音频方案。MIT。 | [SAFE](https://agentskillshub.top/skill/timscheuerai/launch-video-kit/) |
| [IskakovDamir/apple-motion](https://github.com/IskakovDamir/apple-motion) | 29 | 用于 Remotion 制作 Apple 风格动态文字回顾视频的 Claude skill，基于逐帧精确测量构建 | [SAFE](https://agentskillshub.top/skill/IskakovDamir/apple-motion/) |
| [gorkem-bwl/onboarding-video-generator](https://github.com/gorkem-bwl/onboarding-video-generator) | 29 | 用 Remotion 制作栏宽尺寸 Web 应用引导视频的 Claude Code skill | [SAFE](https://agentskillshub.top/skill/gorkem-bwl/onboarding-video-generator/) |
| [izlabs/tvckit](https://github.com/izlabs/tvckit) | 28 | 用照片在 Blender 中制作 3D 产品广告和视频，Claude Code 和 Codex 的开源 agent skill，不用 AI 视频模型。 | [SAFE](https://agentskillshub.top/skill/izlabs/tvckit/) |
| [derrickgong87/demo-video-creation-skill](https://github.com/derrickgong87/demo-video-creation-skill) | 25 | 可复用的 Codex skill：根据公司 URL、截图和产品流程制作 SaaS 与产品演示视频 | [SAFE](https://agentskillshub.top/skill/derrickgong87/demo-video-creation-skill/) |
| [iart-ai/ecommerce-video-skills](https://github.com/iart-ai/ecommerce-video-skills) | 25 | 从截图、价格和图片文件夹直接生成电商视频：产品演示、促销视频和图片幻灯片。 | [SAFE](https://agentskillshub.top/skill/iart-ai/ecommerce-video-skills/) |
| [mad-helpers/motion-harness](https://github.com/mad-helpers/motion-harness) | 24 | Claude Sonnet、GSAP、HyperFrames 和 Jev System 1 驱动的自主程序化视频与认知动效流水线 | [SAFE](https://agentskillshub.top/skill/mad-helpers/motion-harness/) |
| [cblain100-prog/motion-design-claude-code](https://github.com/cblain100-prog/motion-design-claude-code) | 23 | 用 Claude Code + HyperFrames（HeyGen）制作发布动效：无需编程，介绍 skill 方法、56 部影片模式、模型和 3 个示例。 | [SAFE](https://agentskillshub.top/skill/cblain100-prog/motion-design-claude-code/) |
| [AmazingAng/ccvideo](https://github.com/AmazingAng/ccvideo) | 22 | 基于真实界面采集制作 Claude 风格宣传视频的 Claude Code skill（Remotion） | [SAFE](https://agentskillshub.top/skill/AmazingAng/ccvideo/) |
| [JohnChow90/video-shotcraft](https://github.com/JohnChow90/video-shotcraft) | 22 | 产品视频 skill：157 张镜头配方卡、Remotion 模板、2.5D 摄影机运动与声音设计（原作者：Vincentwei1021） | [SAFE](https://agentskillshub.top/skill/JohnChow90/video-shotcraft/) |
| [welingtondesosa/video-motion](https://github.com/welingtondesosa/video-motion) | 22 | 用代码为任意品牌做动效视频的 Claude Code skill:品牌套件、合成配乐、审片后的 MP4 | [SAFE](https://agentskillshub.top/skill/welingtondesosa/video-motion/) |
| [AmirSbss/spotlight](https://github.com/AmirSbss/spotlight) | 20 | 把网站、视频素材或主题交给 AI agent，生成发布展示、宣传或说明视频。适用于 Claude Code、Codex、Hermes 等的 Agent Ski… | [SAFE](https://agentskillshub.top/skill/AmirSbss/spotlight/) |
| [Fardeen26/launch-video-kit](https://github.com/Fardeen26/launch-video-kit) | 20 | Claude Code skill + Remotion 模板：用真实产品录屏、节拍同步音乐和音效制作梗文化产品发布视频。Rotware 发布片制作流程。 | [SAFE](https://agentskillshub.top/skill/Fardeen26/launch-video-kit/) |
| [kiki-lgtm-dot/cinematic-product-promo-skill](https://github.com/kiki-lgtm-dot/cinematic-product-promo-skill) | 20 | Remotion 产品宣传片 Agent Skill：150+ 镜头配方、200+ 动效预览、2.5D 运镜、节奏剪辑与声音设计 | [SAFE](https://agentskillshub.top/skill/kiki-lgtm-dot/cinematic-product-promo-skill/) |
| [subbieworld/launch-film-skill](https://github.com/subbieworld/launch-film-skill) | 20 | 用于制作产品发布影片的 Claude skill，借助工具完成脚本、配音、音乐、写实镜头、动效和音效。 | [SAFE](https://agentskillshub.top/skill/subbieworld/launch-film-skill/) |
| [syklayou-glitch/video-shotcraft](https://github.com/syklayou-glitch/video-shotcraft) | 20 | 用 Remotion 制作电影感产品视频的 AI agent skill：152 张镜头配方卡、2.5D 镜头运动、节拍同步剪辑和电影级 SFX。 | [SAFE](https://agentskillshub.top/skill/syklayou-glitch/video-shotcraft/) |
| [mrieck/demoday-claude-plugin](https://github.com/mrieck/demoday-claude-plugin) | 19 | 为项目制作演示视频的 Claude Code 插件：操作浏览器/CLI 录制，再用 Remotion 等合成带转场的视频 | [SAFE](https://agentskillshub.top/skill/mrieck/demoday-claude-plugin/) |
| [renthelautomations/app-launch-video](https://github.com/renthelautomations/app-launch-video) | 19 | 用于制作 Apple 风格演示视频的 Claude skill，支持 Remotion UI、物理动效、空间音频及多规格输出。 | [SAFE](https://agentskillshub.top/skill/renthelautomations/app-launch-video/) |
| [smit-vanani/claude-promo-video](https://github.com/smit-vanani/claude-promo-video) | 18 | 用 Remotion 把网站 URL 做成卡点产品宣传视频，场景对齐音乐起音，渲染自检，输出横竖屏和缩略图 | [SAFE](https://agentskillshub.top/skill/smit-vanani/claude-promo-video/) |
| [y-wi/horizon-montage-generic](https://github.com/y-wi/horizon-montage-generic) | 18 | Claude Code skill：用 Remotion 制作共享地平线匹配剪辑短片，适用于任何图像模型 | [SAFE](https://agentskillshub.top/skill/y-wi/horizon-montage-generic/) |
| [jammaru/launch-video-craft](https://github.com/jammaru/launch-video-craft) | 17 | 使用 Remotion 创建带真实 UI 的产品发布视频的 agent skill，适用于 Cursor、Claude Code、Codex 和 Copilo… | [SAFE](https://agentskillshub.top/skill/jammaru/launch-video-craft/) |
| [suntay44/motionable](https://github.com/suntay44/motionable) | 16 | Claude Code插件：应用/网站/项目生成节拍同步9:16 MP4，原创配乐；macOS Swift引擎，无需安装，支持Codex Agent Skil… | [SAFE](https://agentskillshub.top/skill/suntay44/motionable/) |
| [xwen111/kinetic-product-commercial](https://github.com/xwen111/kinetic-product-commercial) | 16 | 跨平台 Agent Skill 与导演 SOP，结合 AIGC MCP、变速运镜、Remotion 与三轨广播混音制作 10 秒时尚动感产品广告。 | [SAFE](https://agentskillshub.top/skill/xwen111/kinetic-product-commercial/) |
| [DisturbedMediaGroup/claude-animation-skill](https://github.com/DisturbedMediaGroup/claude-animation-skill) | 15 | Blender 3D动画执导 Claude Code skill：产品镜头、运镜、镜头与强迫透视计算、F-curve 节奏、硬表面12原则，含已验证bpy库。 | [SAFE](https://agentskillshub.top/skill/DisturbedMediaGroup/claude-animation-skill/) |
| [GoRenku/studio](https://github.com/GoRenku/studio) | 15 | 开源本地电影工作室，可用 Codex 或 Claude Code 操作。在电脑上整合剧本、演员、场景、分镜、Blender 预演和 AI 生成镜头。 | [SAFE](https://agentskillshub.top/skill/GoRenku/studio/) |
| [opus-pro/opusclip-video-tools](https://github.com/opus-pro/opusclip-video-tools) | 15 | OpusClip 为 Codex 和 Claude Code 提供的视频工具:可编辑的发布视频模板和托管的素材生成 | [SAFE](https://agentskillshub.top/skill/opus-pro/opusclip-video-tools/) |
| [precious112/demo-director](https://github.com/precious112/demo-director) | 15 | 为 coding agent 规划并渲染产品演示视频的 skill：先做分镜，制作忠实的应用演示与动态设计影片 | [SAFE](https://agentskillshub.top/skill/precious112/demo-director/) |
| [breakoutmission/macro-screen-film](https://github.com/breakoutmission/macro-screen-film) | 14 | 将终端、UI 或创意转为微距屏幕视频，代码渲染 RGB 像素、虚化与磨砂玻璃效果，适用于 Claude Code 和 Codex 的 Agent Skill。 | [SAFE](https://agentskillshub.top/skill/breakoutmission/macro-screen-film/) |
| [djovanovski/framed](https://github.com/djovanovski/framed) | 14 | 来自你现有应用的商店图片与会说话的视频，适用于 Claude Code、Codex 及其他 agent 的免费 skill。 | [SAFE](https://agentskillshub.top/skill/djovanovski/framed/) |
| [surajshetty3416/demo-video-skill](https://github.com/surajshetty3416/demo-video-skill) | 14 | Claude Code skill：通过 Playwright + Pillow + ffmpeg 制作任意 web app 的 60fps ScreenSt… | [SAFE](https://agentskillshub.top/skill/surajshetty3416/demo-video-skill/) |
| [andyhuo520/puffle-brand-cut](https://github.com/andyhuo520/puffle-brand-cut) | 13 | Puffle 品牌定点快切 Skill，使用 Codex、Renoise MCP 和 FFmpeg 剪辑品牌短片，含六部影片、双语配置和逐帧画廊。 | [SAFE](https://agentskillshub.top/skill/andyhuo520/puffle-brand-cut/) |
| [designeraashish/skills](https://github.com/designeraashish/skills) | 13 | 使用 Claude 制作宣传视频和动态设计的 Skills。 | [SAFE](https://agentskillshub.top/skill/designeraashish/skills/) |
| [muayadjamal/flow-video-recorder](https://github.com/muayadjamal/flow-video-recorder) | 13 | agent skill：录制带旁白和字幕的 Web（Playwright）及原生 iOS（Maestro）应用演示视频，配合 ElevenLabs 配音和动态… | [SAFE](https://agentskillshub.top/skill/muayadjamal/flow-video-recorder/) |
| [muhammad-hassan-ahmad/scriptreel](https://github.com/muhammad-hassan-ahmad/scriptreel) | 13 | 用脚本制作发布促销视频，macOS/Windows/Linux本地免费运行，含AI配音、逐词字幕、3D模型与音乐，Claude Code的Agent Skill | [CAUTION](https://agentskillshub.top/skill/muhammad-hassan-ahmad/scriptreel/) |
| [norwelltw/ui-motion](https://github.com/norwelltw/ui-motion) | 13 | 你输入，它拍片。将 Claude Code 和 Codex 变成动态设计工作室的 skill。 | [SAFE](https://agentskillshub.top/skill/norwelltw/ui-motion/) |
| [2boysfromtown/hyperframes-motion](https://github.com/2boysfromtown/hyperframes-motion) | 12 | 基于 HTML + GSAP 的 After Effects 风格动态图形与动态排版，含 4 个模板和 CSS 效果。Claude Code skill。 | [SAFE](https://agentskillshub.top/skill/2boysfromtown/hyperframes-motion/) |
| [AlexAnsart/demo-studio](https://github.com/AlexAnsart/demo-studio) | 12 | 网页应用演示视频 agent skill：Playwright 录制、智能缩放、ElevenLabs 配音、Whisper 同步及内嵌字幕 | [SAFE](https://agentskillshub.top/skill/AlexAnsart/demo-studio/) |
| [Karnaf0katom/taskfilm](https://github.com/Karnaf0katom/taskfilm) | 12 | Make short videos that teach people how to use your software. Local CLI and agent skill for feature walkthroughs and tool demos. | [CAUTION](https://agentskillshub.top/skill/Karnaf0katom/taskfilm/) |
| [rocksstarcode/hyperframes-video-polish](https://github.com/rocksstarcode/hyperframes-video-polish) | 12 | @AdiCoSto 的 agent skill：润色 HyperFrames 视频并检查导出的 MP4。 | [SAFE](https://agentskillshub.top/skill/rocksstarcode/hyperframes-video-polish/) |
| [xsourabhsharma/remotion-marketing-video-skill](https://github.com/xsourabhsharma/remotion-marketing-video-skill) | 12 | A Remotion skill for coding agents. Make motion graphics, cut interviews and keep captions in sync. Watch 19 short films and try the examples in your… | [SAFE](https://agentskillshub.top/skill/xsourabhsharma/remotion-marketing-video-skill/) |
| [murathany7/reel-studio](https://github.com/murathany7/reel-studio) | 11 | Claude Code 制作营销短片、广告和帖子。免费开源，无按视频收费。HTML 一键转 MP4。 | [SAFE](https://agentskillshub.top/skill/murathany7/reel-studio/) |
| [AmirS2411/agentcut](https://github.com/AmirS2411/agentcut) | 10 | 面向AI agent的macOS/Windows录屏与MCP服务，支持Claude Code等客户端，自动缩放、点击特效与步骤字幕，一次录制生成演示视频和指南。 | [SAFE](https://agentskillshub.top/skill/AmirS2411/agentcut/) |
| [david-d2c2/motion-promo-reels](https://github.com/david-d2c2/motion-promo-reels) | 10 | Claude skill：代码生成宣传视频（canvas + ffmpeg），适用于人物、产品和商品目录。安装：npx skills add david-d2… | [SAFE](https://agentskillshub.top/skill/david-d2c2/motion-promo-reels/) |
| [erickirmer17-lgtm/motion-director](https://github.com/erickirmer17-lgtm/motion-director) | 10 | Claude skill：从创意到动态图形视频成品（构思、文案、素材、canvas + Three.js 编辑、帧锁定音效设计、QA、MP4） | [SAFE](https://agentskillshub.top/skill/erickirmer17-lgtm/motion-director/) |
| [kenimo49/opencut-mcp](https://github.com/kenimo49/opencut-mcp) | 10 | OpenCut classic 的 MCP 服务器，Claude 通过 Playwright 与 window.__editor 驱动视频编辑器 | [SAFE](https://agentskillshub.top/skill/kenimo49/opencut-mcp/) |
| [lumian2015/opus-5-5-video-templates](https://github.com/lumian2015/opus-5-5-video-templates) | 10 | 30 个由 Claude Opus 5.5 视频重制的动态图形模板，以及一个可用 Claude Code 重新设计模板并用 HyperFrames 渲染为 M… | [SAFE](https://agentskillshub.top/skill/lumian2015/opus-5-5-video-templates/) |
| [synthixx/motion-graphics-master-skill](https://github.com/synthixx/motion-graphics-master-skill) | 10 | 适用于Claude Code、Codex、Gemini CLI、Cursor的AI动态图形skill，一行生成Remotion视频，含分镜、3D镜头与QA。 | [SAFE](https://agentskillshub.top/skill/synthixx/motion-graphics-master-skill/) |
| [Anshgrover23/product-demo-playbook](https://github.com/Anshgrover23/product-demo-playbook) | 9 | 让编程 agent 制作产品演示视频的 skill,附模板和完整手册 | [SAFE](https://agentskillshub.top/skill/Anshgrover23/product-demo-playbook/) |
| [basakozsoy/video-edit-shaders](https://github.com/basakozsoy/video-edit-shaders) | 9 | 仅使用 GLSL 片元着色器编辑视频，基于 shader-skills 和 glsl-studies 构建的 agent skill。 | [SAFE](https://agentskillshub.top/skill/basakozsoy/video-edit-shaders/) |
| [holy-templar/static-to-video-ad](https://github.com/holy-templar/static-to-video-ad) | 9 | 将静态广告制作成视频广告：真实手部出镜制作，或实拍画面推进至照片并定格。MaxFusion AI MCP 的 Claude skill。 | [SAFE](https://agentskillshub.top/skill/holy-templar/static-to-video-ad/) |
| [isaaclins/demo-video-skill](https://github.com/isaaclins/demo-video-skill) | 9 | Claude Code skill：将网站 URL 制作成 Screen-Studio 风格产品演示视频（Playwright + ElevenLabs +… | [SAFE](https://agentskillshub.top/skill/isaaclins/demo-video-skill/) |
| [ocepkejepintu-droid/claude-launch](https://github.com/ocepkejepintu-droid/claude-launch) | 9 | 在 Claude Code 中制作舒缓的产品发布视频。/launch → 从一个配置文件生成带环境音乐的 1080p 60fps 视频。 | [CAUTION](https://agentskillshub.top/skill/ocepkejepintu-droid/claude-launch/) |
| [Abm32/runsight](https://github.com/Abm32/runsight) | 8 | 一条命令运行Web应用，浏览器探索并生成剪辑版演示视频。无需API key且免费，或由Claude Code、Cursor、Codex(MCP)或任意模型指导。 | [SAFE](https://agentskillshub.top/skill/Abm32/runsight/) |
| [dauletbekalim/motion-ui-videos](https://github.com/dauletbekalim/motion-ui-videos) | 8 | 用 Claude Code skill 从应用仓库制作 reels、发布影片、循环视频和封面；用代码重建 UI，声音按帧同步。 | [SAFE](https://agentskillshub.top/skill/dauletbekalim/motion-ui-videos/) |
| [hamen/app-promo-reel](https://github.com/hamen/app-promo-reel) | 8 | Claude Code skill：制作节拍同步的 9:16 应用宣传短视频 | [SAFE](https://agentskillshub.top/skill/hamen/app-promo-reel/) |
| [haxzie/genmotion](https://github.com/haxzie/genmotion) | 8 | 用 Claude Code 制作动态图形和发布视频 | [SAFE](https://agentskillshub.top/skill/haxzie/genmotion/) |
| [munvard/video-skill](https://github.com/munvard/video-skill) | 8 | 在 Claude Code 中输入 /video 为你的应用生成发布视频：动态设计或 3D，带声音并逐帧检查。 | [SAFE](https://agentskillshub.top/skill/munvard/video-skill/) |
| [patryk-penczek/ship-video](https://github.com/patryk-penczek/ship-video) | 8 | Claude Code/Codex 的 agent skill：音乐同步发布片，捕获真实UI，按拍剪辑，Playwright、GSAP、ffmpeg生成帧精确… | [SAFE](https://agentskillshub.top/skill/patryk-penczek/ship-video/) |
| [vaddisrinivas/framecraft](https://github.com/vaddisrinivas/framecraft) | 8 | 用于制作演示视频的 Claude skill 和 MCP 配置，串联 playwright、ffmpeg 和 edge-tts，不是框架而是一套方案。 | [SAFE](https://agentskillshub.top/skill/vaddisrinivas/framecraft/) |
| [ChenShuo2004/cs-shotcraft-skill](https://github.com/ChenShuo2004/cs-shotcraft-skill) | 7 | CS Skills 产品宣传片 skill：真实产品界面、镜头表运镜、152 张镜头配方卡与 Ink Press 模板，Remotion 出片 | [SAFE](https://agentskillshub.top/skill/ChenShuo2004/cs-shotcraft-skill/) |
| [TurkiHassan/arabic-launch-video](https://github.com/TurkiHassan/arabic-launch-video) | 7 | 用一次 Claude Code 对话制作带标准阿拉伯语配音的发布视频，并为任意视频添加阿拉伯语旁白 | [SAFE](https://agentskillshub.top/skill/TurkiHassan/arabic-launch-video/) |
| [echoD886/dramacanvas-ai-filmmaking-mcp](https://github.com/echoD886/dramacanvas-ai-filmmaking-mcp) | 7 | DramaCanvas AI 影视制作 MCP server：用 Claude、Codex 和 Cursor 制作短剧、分镜和 AI 视频 | [SAFE](https://agentskillshub.top/skill/echoD886/dramacanvas-ai-filmmaking-mcp/) |
| [liangdabiao/retro-tv-ad-remotion](https://github.com/liangdabiao/retro-tv-ad-remotion) | 7 | 90年代/千禧年复古电视购物广告 Skill，Remotion 程序化逐帧渲染，支持 4:3 30fps、立体圆角大字、问答翻转、换台、CRT 效果与叫卖配音。 | [SAFE](https://agentskillshub.top/skill/liangdabiao/retro-tv-ad-remotion/) |
| [victorjayeoba/product-launch-3d](https://github.com/victorjayeoba/product-launch-3d) | 7 | 告诉 Claude 你要发布什么，即可生成可发布的 3D 广告。使用 Three.js 制作产品和应用视频的免费 Claude Code skill。 | [SAFE](https://agentskillshub.top/skill/victorjayeoba/product-launch-3d/) |
| [anirdeepm/product-demo-video](https://github.com/anirdeepm/product-demo-video) | 6 | Claude Code skill：将运行中的 Web 应用制作成带配乐和音效、符合品牌风格的 1080p60 演示视频。 | [SAFE](https://agentskillshub.top/skill/anirdeepm/product-demo-video/) |
| [farming-labs/product-film-skill](https://github.com/farming-labs/product-film-skill) | 6 | 用一个 HTML 文件做产品发布视频并导出 MP4 的 Claude skill | [SAFE](https://agentskillshub.top/skill/farming-labs/product-film-skill/) |
| [iamredmh/rushes](https://github.com/iamredmh/rushes) | 6 | 无需向 AI agent 描述视频帧。Claude Code、Codex 或 Cursor 视频的免费本地审阅台：在精确帧批注，agent 即可修复。 | [SAFE](https://agentskillshub.top/skill/iamredmh/rushes/) |
| [jpooksy/remotion-claude-template](https://github.com/jpooksy/remotion-claude-template) | 6 | 程序化产品展示视频：Remotion + Claude Code agent 工作流、以设计系统为基准的 UI 复刻、带旁白的出镜剪辑 | [SAFE](https://agentskillshub.top/skill/jpooksy/remotion-claude-template/) |
| [leeguooooo/motion-use](https://github.com/leeguooooo/motion-use) | 6 | 根据 JSON 简报生成宣传和讲解视频，用 HyperFrames 本地渲染；use-family 中的 CLI 和 agent skill。 | [SAFE](https://agentskillshub.top/skill/leeguooooo/motion-use/) |
| [romarayt/make-blender-video](https://github.com/romarayt/make-blender-video) | 6 | AI agent 在 Blender 中生成带配乐音效的 3D 视频，支持按描述建场景或用屏幕画面做产品广告，Agent Skills 本地渲染。 | [SAFE](https://agentskillshub.top/skill/romarayt/make-blender-video/) |
| [10291124jcjc-dotcom/motion-reel](https://github.com/10291124jcjc-dotcom/motion-reel) | 5 | Claude Code skill：一句话生成代码绘制、音乐节拍同步的动态视频（9:16/1:1/16:9）。 | [SAFE](https://agentskillshub.top/skill/10291124jcjc-dotcom/motion-reel/) |
| [4waiz/kanban-motion](https://github.com/4waiz/kanban-motion) | 5 | Kanban Studios 的 Kanban Motion：通过代码实现视频与语音同步，包括本地 TTS 配音、逐词同步、背景音效及音频混音。 | [SAFE](https://agentskillshub.top/skill/4waiz/kanban-motion/) |
| [Ding200602/video-shotcraft](https://github.com/Ding200602/video-shotcraft) | 5 | Claude Code/Codex动效工作室：Remotion自动生成宣传营销演示视频（2.5D运镜/卡点剪辑/音效），fork自@Vincentwei1021 | [SAFE](https://agentskillshub.top/skill/Ding200602/video-shotcraft/) |
| [EVEDensity/Density-video](https://github.com/EVEDensity/Density-video) | 5 | Agent Skill 和 CLI，用于基于 JPEG 图片和 JSON 分镜制作五幕式发布影片与年度回顾视频。 | [SAFE](https://agentskillshub.top/skill/EVEDensity/Density-video/) |
| [Teseife/diffusion-studio-codex](https://github.com/Teseife/diffusion-studio-codex) | 5 | 使用 Diffusion Studio 进行本地视频编辑的独立 Codex 和 Claude Code 插件。 | [SAFE](https://agentskillshub.top/skill/Teseife/diffusion-studio-codex/) |
| [YahyaLendani/motionbrief-claude-skills](https://github.com/YahyaLendani/motionbrief-claude-skills) | 5 | 用于按固定 brief 制作动态图形的 Claude Code skill：校验 brief.json，渲染前核对构建结果，支持 HyperFrames 或… | [CAUTION](https://agentskillshub.top/skill/YahyaLendani/motionbrief-claude-skills/) |
| [gehtalexey/claude-video-studio](https://github.com/gehtalexey/claude-video-studio) | 5 | 三个免费 Claude Code skill，用代码做品牌视频：动态大字、模拟UI、卡通角色与音乐音效，HyperFrames 本地渲染，支持宽屏、方形和4K | [SAFE](https://agentskillshub.top/skill/gehtalexey/claude-video-studio/) |
| [rayrollapp/rayroll-engine](https://github.com/rayrollapp/rayroll-engine) | 5 | 面向 AI agent 的 Rust 开源动画引擎，无需浏览器本地将可编辑JSON渲染为MP4或PNG，含Codex与Claude Code skills。 | [SAFE](https://agentskillshub.top/skill/rayrollapp/rayroll-engine/) |
| [samuelstroschein/opus-video-generator](https://github.com/samuelstroschein/opus-video-generator) | 5 | 用 Claude Opus 5.5 在浏览器制作发布视频，使用自己的 Claude 订阅。npx opus-video-generator | [SAFE](https://agentskillshub.top/skill/samuelstroschein/opus-video-generator/) |
| [savepong/code-motion-skill](https://github.com/savepong/code-motion-skill) | 5 | 用代码制作产品视频的 Agent skill：Canvas、Web Audio 与 Remotion，支持 Claude Code、Codex、Cursor。 | [SAFE](https://agentskillshub.top/skill/savepong/code-motion-skill/) |
| [thedes13/pixel-brand-video](https://github.com/thedes13/pixel-brand-video) | 5 | 用于制作 8-bit 像素风品牌视频的 Claude Code Skill，在同一工作流中涵盖画面、音乐、音效和许可文档。 | [SAFE](https://agentskillshub.top/skill/thedes13/pixel-brand-video/) |

<a id="type-explainer"></a>
## 🎓 讲解科普

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-explainer)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/doorlessai/explainer-video"><img src="assets/previews/doorlessai__explainer-video.jpg" width="260" alt="doorlessai/explainer-video"></a><br><sub><a href="https://github.com/doorlessai/explainer-video">doorlessai/explainer-video</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/Alisa0808/vox-director"><img src="assets/previews/Alisa0808__vox-director.jpg" width="260" alt="Alisa0808/vox-director"></a><br><sub><a href="https://github.com/Alisa0808/vox-director">Alisa0808/vox-director</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/Moh4696/cinematic-skill"><img src="assets/previews/Moh4696__cinematic-skill.jpg" width="260" alt="Moh4696/cinematic-skill"></a><br><sub><a href="https://github.com/Moh4696/cinematic-skill">Moh4696/cinematic-skill</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | 8.5k | Three.js/Canvas复刻100+YouTube动画，零AI成本，Claude Code/Codex/Antigravity/Cursor Skill | [SAFE](https://agentskillshub.top/skill/doorlessai/explainer-video/) |
| [Alisa0808/vox-director](https://github.com/Alisa0808/vox-director) | 3.9k | 把一个选题做成 Vox 风格纸拼贴讲解或广告视频的 agent skill，基于 Atlas Cloud + ffmpeg 全流程自动化 | [SAFE](https://agentskillshub.top/skill/Alisa0808/vox-director/) |
| [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill) | 2.5k | 旁白电影制作 agent skill：全程代码构建，在照片、地图和卡片间连续运镜，与声音同步。支持 Claude Code、Codex、Cursor、Gemi… | [SAFE](https://agentskillshub.top/skill/Moh4696/cinematic-skill/) |
| [HeyChengC/vibe-knowledge-film](https://github.com/HeyChengC/vibe-knowledge-film) | 2.2k | 抖音 Vibe 知识大赏短片生成 skill，支持拆解热门视频、复刻画风、生成导演分镜表与自动配音效。 | [SAFE](https://agentskillshub.top/skill/HeyChengC/vibe-knowledge-film/) |
| [vincentsch/explainroo](https://github.com/vincentsch/explainroo) | 1.8k | 由 AI agent 制作讲解视频和产品演示:本地 Kokoro 配音、Whisper 对字、canvas 渲染,把脚本做成带旁白的 MP4 | [SAFE](https://agentskillshub.top/skill/vincentsch/explainroo/) |
| [HeyChengC/wallstreet-explainer](https://github.com/HeyChengC/wallstreet-explainer) | 1.7k | 财经/科技解读短片 skill：设计思路、风格语言及找片、截图、配音、渲染、混音工具。 | [SAFE](https://agentskillshub.top/skill/HeyChengC/wallstreet-explainer/) |
| [adithya-s-k/manim_skill](https://github.com/adithya-s-k/manim_skill) | 1.5k | 用 Manim 制作 3Blue1Brown 风格动画的 agent skills | [SAFE](https://agentskillshub.top/skill/adithya-s-k/manim_skill/) |
| [GTKottman/mortiflix-oss](https://github.com/GTKottman/mortiflix-oss) | 723 | 本机上的动态设计工作室：Claude 分步制作视频，你逐步确认。使用自己的 Claude Code 或 API 密钥。 | [SAFE](https://agentskillshub.top/skill/GTKottman/mortiflix-oss/) |
| [chuspeeism/dashi-animationstyle](https://github.com/chuspeeism/dashi-animationstyle) | 566 | 将中文知识口播制作成7种画风的讲解动画（Claude Code skill）：由 Claude 编写 HTML/Canvas 代码逐帧绘制，无需生图模型 | [SAFE](https://agentskillshub.top/skill/chuspeeism/dashi-animationstyle/) |
| [hi-nikola/hand-drawn-explainer-video-nikola](https://github.com/hi-nikola/hand-drawn-explainer-video-nikola) | 558 | 中文手绘知识讲解视频 Codex Skill：逐笔故事、双语义岛、让怪诞小黑动起来与程序动画 | [SAFE](https://agentskillshub.top/skill/hi-nikola/hand-drawn-explainer-video-nikola/) |
| [wshuyi/remotion-video-skill](https://github.com/wshuyi/remotion-video-skill) | 503 | 用 Remotion 框架以编程方式制作视频的 Claude Code Skill | [CAUTION](https://agentskillshub.top/skill/wshuyi/remotion-video-skill/) |
| [moguzbulbul/blueprint-animation](https://github.com/moguzbulbul/blueprint-animation) | 462 | Claude Design skill：通过蓝图绘图逐步讲解动画化的改版前→改版后 UX 设计，作者 @moguzbulbul。 | [SAFE](https://agentskillshub.top/skill/moguzbulbul/blueprint-animation/) |
| [shuyicc/MathLens](https://github.com/shuyicc/MathLens) | 364 | 数学题视频讲解 Agent Skill：粘贴一道题，自动完成分析、可视化讲解、配音脚本到 Manim 动画视频 | [SAFE](https://agentskillshub.top/skill/shuyicc/MathLens/) |
| [iart-ai/explainer-video-skills](https://github.com/iart-ai/explainer-video-skills) | 326 | Claude Code 的讲解视频 skills：编写脚本、分镜并渲染带旁白的讲解视频、年度回顾和动态图解 | [SAFE](https://agentskillshub.top/skill/iart-ai/explainer-video-skills/) |
| [davidalfasunarna/3d-engineering-video-claude-skills](https://github.com/davidalfasunarna/3d-engineering-video-claude-skills) | 299 | 3个Claude skill与代码套件，用于制作讲解机械与工程原理的竖屏短视频，由Blender代码生成3D剖面，配AI旁白、逐词字幕及与旁白同步的动作。 | [SAFE](https://agentskillshub.top/skill/davidalfasunarna/3d-engineering-video-claude-skills/) |
| [Jackywxsz/motioncool](https://github.com/Jackywxsz/motioncool) | 265 | 艺术驱动动态图形 Agent Skill，10种风格（3种开源），本地无水印 MP4，支持 DeepSeek、Claude、Gemini 和 ChatGPT。 | [SAFE](https://agentskillshub.top/skill/Jackywxsz/motioncool/) |
| [Anil-matcha/zack-d-films-ai-video-generator](https://github.com/Anil-matcha/zack-d-films-ai-video-generator) | 259 | 把选题做成 Zack D Films 风格 3D 动画短片的 agent skill，脚本、角色、关键帧、配音和字幕全自动 | [SAFE](https://agentskillshub.top/skill/Anil-matcha/zack-d-films-ai-video-generator/) |
| [EH-bitcoin/true-story-video](https://github.com/EH-bitcoin/true-story-video) | 203 | 将一手资料转化为短纪录片的 agent skill，包含可播放示例和本地 FFmpeg 审查工具。 | [SAFE](https://agentskillshub.top/skill/EH-bitcoin/true-story-video/) |
| [haiderfarooq3/khan-explainer](https://github.com/haiderfarooq3/khan-explainer) | 183 | Claude Code skill：Khan Academy 风格讲解视频，画笔绘图并配音讲解，免费本地运行，无需 API 密钥。 | [SAFE](https://agentskillshub.top/skill/haiderfarooq3/khan-explainer/) |
| [derek-zhuolin/motion-skill](https://github.com/derek-zhuolin/motion-skill) | 145 | 不出镜，用文案或录音制作视频。用 Codex 和 Remotion 制作动态图形：实拍画面、字幕、可编辑项目和 96 个动效研究。 | [SAFE](https://agentskillshub.top/skill/derek-zhuolin/motion-skill/) |
| [GODGOD126/opus-5-5-86-styles-in-motion](https://github.com/GODGOD126/opus-5-5-86-styles-in-motion) | 136 | 86 种代码驱动的解说动画视觉风格。Codex skill：选择风格，预览 20 秒，再生成完整 HTML 视频。 | [SAFE](https://agentskillshub.top/skill/GODGOD126/opus-5-5-86-styles-in-motion/) |
| [bmz404/Cash-Article-2-Video](https://github.com/bmz404/Cash-Article-2-Video) | 135 | 开源的 agent skill，可将文章转为带旁白、动态图形、15 或 20 秒预览及独立音轨的教程。 | [SAFE](https://agentskillshub.top/skill/bmz404/Cash-Article-2-Video/) |
| [runesleo/agent-video-kit](https://github.com/runesleo/agent-video-kit) | 133 | Agent Skill + Remotion 流程：简报/脚本→审阅回执→带旁白 9:16 解说视频。RC: video-explainer skill | [SAFE](https://agentskillshub.top/skill/runesleo/agent-video-kit/) |
| [oil-oil/oil-video](https://github.com/oil-oil/oil-video) | 131 | 面向 Claude Code、Codex、Cursor 的 AI 动效视频 skill，含无限白板、macOS/iOS（MIT）、Pro 风格及旁白画面。 | [SAFE](https://agentskillshub.top/skill/oil-oil/oil-video/) |
| [kineticvideo/kinetic-skill](https://github.com/kineticvideo/kinetic-skill) | 121 | 使用自己的编程 agent 制作带旁白的动态图形视频（YouTube 解说和短视频）。 | [SAFE](https://agentskillshub.top/skill/kineticvideo/kinetic-skill/) |
| [mangaflow-drama/mangaflow-cli-skills](https://github.com/mangaflow-drama/mangaflow-cli-skills) | 102 | 通过 Codex 或 Claude Code 在 MangaFlow 中将剧本拆成分镜、生成视频并剪辑导出漫剧的 Skill。 | [SAFE](https://agentskillshub.top/skill/mangaflow-drama/mangaflow-cli-skills/) |
| [howoneai/xiaolin-explainer-packaging](https://github.com/howoneai/xiaolin-explainer-packaging) | 94 | 小Lin说风格讲解视频包装 skill：Remotion版式、关键词计时分镜、混音、逐帧质检、非官方资料检索 | [SAFE](https://agentskillshub.top/skill/howoneai/xiaolin-explainer-packaging/) |
| [sunxiayi/make-blender-education-video-skill](https://github.com/sunxiayi/make-blender-education-video-skill) | 94 | 用 Blender 制作经事实核查的电影感教学视频的 Codex 和 Claude Code skill | [SAFE](https://agentskillshub.top/skill/sunxiayi/make-blender-education-video-skill/) |
| [holy-templar/vox-animated-ad-mcp](https://github.com/holy-templar/vox-animated-ad-mcp) | 88 | 给 AI agent 用的 Vox 风格纸拼贴动画视频 skill，在对话中输入一句话即可生成讲解或广告视频 | [SAFE](https://agentskillshub.top/skill/holy-templar/vox-animated-ad-mcp/) |
| [syydaniel/kazi](https://github.com/syydaniel/kazi) | 86 | 卡字 kazi：让 AI coding assistants 制作画面对应旁白关键词的讲解动画。 | [SAFE](https://agentskillshub.top/skill/syydaniel/kazi/) |
| [znyupup/knowledge-explainer-skill](https://github.com/znyupup/knowledge-explainer-skill) | 85 | 把一份 markdown 文稿自动生成讲解动画视频，基于 Remotion + AI Agent | [SAFE](https://agentskillshub.top/skill/znyupup/knowledge-explainer-skill/) |
| [Bajanpunkw/reverse-engineer-video](https://github.com/Bajanpunkw/reverse-engineer-video) | 84 | REV（视频逆向工程）：一个 Claude Code skill，用代码（three.js → mp4）复刻视频视觉风格并融入你自己的故事 | [SAFE](https://agentskillshub.top/skill/Bajanpunkw/reverse-engineer-video/) |
| [omnieditxstudio-IT/antigravity-animation-skill](https://github.com/omnieditxstudio-IT/antigravity-animation-skill) | 76 | 开源多风格AI动画解说skill，适配Antigravity、Gemini CLI、Claude Code与Codex，含2D/3D及ElevenLabs音效。 | [SAFE](https://agentskillshub.top/skill/omnieditxstudio-IT/antigravity-animation-skill/) |
| [AmitSubhash/3brown1blue](https://github.com/AmitSubhash/3brown1blue) | 74 | 从第一性原理出发的 Manim skill:数学动画、论文讲解模式,附 21 份规则文件 | [SAFE](https://agentskillshub.top/skill/AmitSubhash/3brown1blue/) |
| [threerocks/sweety-statechart-video](https://github.com/threerocks/sweety-statechart-video) | 73 | 格物：一句话制作动态蜡笔状态图短片，支持3:4、2-3分钟、四款合成旁白、自己的声音、章节海报和批量出片；支持Codex、Claude Code、Grok。 | [SAFE](https://agentskillshub.top/skill/threerocks/sweety-statechart-video/) |
| [SpeedPainterOrg/explainer-video](https://github.com/SpeedPainterOrg/explainer-video) | 67 | 将文本、URL 和文档转换为带旁白的手绘讲解视频的 Codex 插件。 | [SAFE](https://agentskillshub.top/skill/SpeedPainterOrg/explainer-video/) |
| [SunandBean/paper2video](https://github.com/SunandBean/paper2video) | 67 | Claude Code skill：将 arXiv 论文制作成带旁白、事实核查的科普视频（Three.js 场景、本地 Kokoro TTS、ffmpeg）。 | [SAFE](https://agentskillshub.top/skill/SunandBean/paper2video/) |
| [BusyBee3333/animated-explainer-skills](https://github.com/BusyBee3333/animated-explainer-skills) | 58 | 把动画讲解视频做成单个 HTML 文件的 Claude Code skills：GSAP 编排模式、重叠检查器、ElevenLabs 配音 | [SAFE](https://agentskillshub.top/skill/BusyBee3333/animated-explainer-skills/) |
| [LobzyJay/motion-design-with-claude-and-codex](https://github.com/LobzyJay/motion-design-with-claude-and-codex) | 56 | 面向 Blender 和 After Effects 动效设计师的 Claude Code 和 ChatGPT 技能 | [SAFE](https://agentskillshub.top/skill/LobzyJay/motion-design-with-claude-and-codex/) |
| [iart-ai/map-animation-skills](https://github.com/iart-ai/map-animation-skills) | 56 | 给 AI 编程 agent 的地图动画 skill:绘制路线、缩放定位和数据驱动的地图动画,渲染成视频 | [SAFE](https://agentskillshub.top/skill/iart-ai/map-animation-skills/) |
| [vibe-motion/remotion-code-motion-explainer](https://github.com/vibe-motion/remotion-code-motion-explainer) | 55 | 制作连贯、可编辑的 Remotion 讲解视频的 AI Agent skill，作者 Bingo | [SAFE](https://agentskillshub.top/skill/vibe-motion/remotion-code-motion-explainer/) |
| [generalizingai/claude-animated-documentary-skill](https://github.com/generalizingai/claude-animated-documentary-skill) | 50 | 免费 Claude skill：纯代码制作卡通纪录片（无 AI 视频），Remotion 实现角色、分层布景、镜头与剪辑，ElevenLabs 旁白。 | [SAFE](https://agentskillshub.top/skill/generalizingai/claude-animated-documentary-skill/) |
| [kamal20122012/paper-explainer](https://github.com/kamal20122012/paper-explainer) | 45 | Claude Code 插件：将任意研究论文转为带旁白的动画解说视频 | [CAUTION](https://agentskillshub.top/skill/kamal20122012/paper-explainer/) |
| [paullabs/espaco-em-codigo](https://github.com/paullabs/espaco-em-codigo) | 45 | 代码化太空与科学视频：Three.js制作3D行星、潮汐和爆炸，支持电影摄影机、配音和逐帧检查。Claude Code插件。专有许可，必须加水印。 | [SAFE](https://agentskillshub.top/skill/paullabs/espaco-em-codigo/) |
| [Agentchengfeng/chengfeng-video-styles](https://github.com/Agentchengfeng/chengfeng-video-styles) | 41 | 成峰出画面：照分镜稿用代码画讲解视频的画面，按配音每个字的时间卡点，逐帧出片、混口播、带字幕；另带 16 种代码视频风格（原 chengfeng-video-styles） | [SAFE](https://agentskillshub.top/skill/Agentchengfeng/chengfeng-video-styles/) |
| [ahmdd4vd/MotionCraft](https://github.com/ahmdd4vd/MotionCraft) | 40 | 让 AI agent 用 Remotion 制作简洁动态图形视频的 Agent Skill，一条命令安装 | [SAFE](https://agentskillshub.top/skill/ahmdd4vd/MotionCraft/) |
| [itwanger/chao-remotion](https://github.com/itwanger/chao-remotion) | 39 | Remotion 的 Vibe Motion skill，把 Markdown 做成动效视频，支持 Claude Code、Codex、Antigravity。 | [SAFE](https://agentskillshub.top/skill/itwanger/chao-remotion/) |
| [Bruce-7/douyin-science-video](https://github.com/Bruce-7/douyin-science-video) | 36 | 带旁白演示的 Codex skill，把有事实依据的中文知识故事做成可核验、逐笔绘制的抖音白板视频。 | [SAFE](https://agentskillshub.top/skill/Bruce-7/douyin-science-video/) |
| [ryanmhildan/cartoon-3d-shorts](https://github.com/ryanmhildan/cartoon-3d-shorts) | 36 | Claude Code skill：3D 世界中的 2D 卡通角色动画短视频 (Remotion + three.js)，含印尼语旁白、字幕、音乐和 SFX。 | [SAFE](https://agentskillshub.top/skill/ryanmhildan/cartoon-3d-shorts/) |
| [santmun/video-vox](https://github.com/santmun/video-vox) | 36 | 用 Claude Code + Remotion 就任意主题制作 Vox 风格竖屏动画短视频（卡通 + 配音 + 音乐 + 音效） | [SAFE](https://agentskillshub.top/skill/santmun/video-vox/) |
| [gnipbao/vibe-zhishi](https://github.com/gnipbao/vibe-zhishi) | 35 | Vibe知识大赏风格抖音知识短片 Skill，涵盖选题、查证、卡点文案、HyperFrames 代码成片、音效、逐帧审片与全平台发布包。 | [SAFE](https://agentskillshub.top/skill/gnipbao/vibe-zhishi/) |
| [vakovalskii/nd-video-studio](https://github.com/vakovalskii/nd-video-studio) | 35 | 用 HTML 做讲解视频(HyperFrames → MP4),带 AI 旁白、配乐和混音的 Claude Code / Codex skill | [SAFE](https://agentskillshub.top/skill/vakovalskii/nd-video-studio/) |
| [Matteoikarieth96/whiteboard-video-skill](https://github.com/Matteoikarieth96/whiteboard-video-skill) | 34 | Claude Code skill：将主题制作成带配音和字幕的手绘白板讲解视频 | [SAFE](https://agentskillshub.top/skill/Matteoikarieth96/whiteboard-video-skill/) |
| [Mr-funny/hbg-douyin-code-explainer-video](https://github.com/Mr-funny/hbg-douyin-code-explainer-video) | 34 | HBG Codex skill：中文 9:16 HyperFrames 讲解视频，含对话 TTS、Whisper 同步、BGM 和成片视觉 QA | [SAFE](https://agentskillshub.top/skill/Mr-funny/hbg-douyin-code-explainer-video/) |
| [Lunamos/paper2video](https://github.com/Lunamos/paper2video) | 33 | Claude Code skill：用 Remotion 将论文或项目制作成 3Blue1Brown 风格讲解视频，含脚本、旁白、真实数据动画、字幕、封面及… | [SAFE](https://agentskillshub.top/skill/Lunamos/paper2video/) |
| [prakhar2603/collage-skill](https://github.com/prakhar2603/collage-skill) | 33 | 免费 Claude Code skill：将任意主题制作成 Vox 风格剪纸拼贴视频（基于 HyperFrames，无需付费工具） | [SAFE](https://agentskillshub.top/skill/prakhar2603/collage-skill/) |
| [124zhe/xigua-msvideo-skill](https://github.com/124zhe/xigua-msvideo-skill) | 30 | 用于 YouTube 好奇心故事、MS Paint 分镜、旁白和视频组装的 Codex skill | [SAFE](https://agentskillshub.top/skill/124zhe/xigua-msvideo-skill/) |
| [Mng-dev-ai/explainer-video](https://github.com/Mng-dev-ai/explainer-video) | 29 | 把任意主题做成带旁白动画讲解视频的 AI skill，本地运行、免费，支持 Claude Code / Codex / Cursor | [SAFE](https://agentskillshub.top/skill/Mng-dev-ai/explainer-video/) |
| [indieshade/video-director-workflow](https://github.com/indieshade/video-director-workflow) | 29 | 以设计为导向的 AI 视频流程：director skill、美学指导、盲测对比和可复现的 HyperFrames 拼贴示例 | [SAFE](https://agentskillshub.top/skill/indieshade/video-director-workflow/) |
| [sanskarprajapati/parallax-doc](https://github.com/sanskarprajapati/parallax-doc) | 29 | 为 Claude Code 制作电影感单机位历史纪录片：分层2.5D画面、无硬切、打字文字含一个红色词，复古胶片质感。 | [SAFE](https://agentskillshub.top/skill/sanskarprajapati/parallax-doc/) |
| [syydaniel/juzu](https://github.com/syydaniel/juzu) | 29 | 剧组 juzu：面向 AI 编程助手的 Claude Code skill，单人完成 B 站知识视频从文案修改到 4K 成片。 | [SAFE](https://agentskillshub.top/skill/syydaniel/juzu/) |
| [Anil-matcha/vox-ai-motion-graphics-generator](https://github.com/Anil-matcha/vox-ai-motion-graphics-generator) | 28 | 把任意选题做成 Vox 风格纸拼贴讲解视频的 agent skill，脚本、关键帧、动画、配音、配乐和字幕全自动 | [SAFE](https://agentskillshub.top/skill/Anil-matcha/vox-ai-motion-graphics-generator/) |
| [liuliu-66-create/ll-video-edit](https://github.com/liuliu-66-create/ll-video-edit) | 28 | Codex + Remotion 六步自动剪辑 skill 与视频动效素材库 | [SAFE](https://agentskillshub.top/skill/liuliu-66-create/ll-video-edit/) |
| [reedodev/explainer-studio](https://github.com/reedodev/explainer-studio) | 28 | 输入一行文字，输出八种手绘风格的解释视频（Claude Code skill） | [SAFE](https://agentskillshub.top/skill/reedodev/explainer-studio/) |
| [Phantomlau3674/voxstylehub-steven](https://github.com/Phantomlau3674/voxstylehub-steven) | 26 | 独立的 Codex skill：制作 Vox 风格的编辑式拼贴知识视频，用 Remotion 确定性合成，可选生成式动效 | [SAFE](https://agentskillshub.top/skill/Phantomlau3674/voxstylehub-steven/) |
| [aijiduonadegou/Paper-Cut](https://github.com/aijiduonadegou/Paper-Cut) | 26 | 无需视频模型的拼贴动画 skill：图像模型定稿、原图拆层与 HyperFrames 代码动画，做纸拼贴科普视频 | [SAFE](https://agentskillshub.top/skill/aijiduonadegou/Paper-Cut/) |
| [chenjun198711/book-video-generator](https://github.com/chenjun198711/book-video-generator) | 23 | 《三分钟精读一本书》视频生成器，移植自扣子工作流，支持 WorkBuddy、OpenClaw、Codex、TRAE Work、Claude。 | [SAFE](https://agentskillshub.top/skill/chenjun198711/book-video-generator/) |
| [itwanger/one-minute-remotion](https://github.com/itwanger/one-minute-remotion) | 23 | 将数理化生与 AI 知识制作成1–2分钟中文科普视频的 Agent Skill，支持写稿、配音、Remotion动画、逐章审片、MP4出片及两种画风。 | [SAFE](https://agentskillshub.top/skill/itwanger/one-minute-remotion/) |
| [jaredcassoutt/vox-editorial](https://github.com/jaredcassoutt/vox-editorial) | 22 | 把一个调研主题做成竖屏讲解短片的 Claude Code skill:纸片分层动画、本地免费配音、ffmpeg 合成 | [SAFE](https://agentskillshub.top/skill/jaredcassoutt/vox-editorial/) |
| [cclank/lanshu-html2video-skill](https://github.com/cclank/lanshu-html2video-skill) | 21 | 用 Codex 和 Remotion 把网页文章做成 1080p 视频 | [SAFE](https://agentskillshub.top/skill/cclank/lanshu-html2video-skill/) |
| [rocketmandrey/stickman-director](https://github.com/rocketmandrey/stickman-director) | 21 | 输入一个问题，输出完整的火柴人讲解视频。驱动 Google Vids 全流程的 Claude skill。 | [SAFE](https://agentskillshub.top/skill/rocketmandrey/stickman-director/) |
| [chenyuxiaojin/cyxj-hyperframes](https://github.com/chenyuxiaojin/cyxj-hyperframes) | 19 | 开源的 HTML + GSAP 视频项目与可复用工具包，用于制作 Claude Code 教程视频，基于 HeyGen HyperFrames | [SAFE](https://agentskillshub.top/skill/chenyuxiaojin/cyxj-hyperframes/) |
| [feicaiclub/knowledge-easy](https://github.com/feicaiclub/knowledge-easy) | 19 | Knowledge Easy — 一个 Codex skill，用于制作中英文故事驱动的科普影片：研究、旁白、动态图形、剪辑和逐帧审查。 | [SAFE](https://agentskillshub.top/skill/feicaiclub/knowledge-easy/) |
| [gquthier/autonomous-sop-video](https://github.com/gquthier/autonomous-sop-video) | 17 | CREATIVE · SOP VIDEO — Turn any workflow into a narrated tutorial. Agent skill, screenshots, button zooms, checklists and chapters. | [SAFE](https://agentskillshub.top/skill/gquthier/autonomous-sop-video/) |
| [manoletre/explainer-video](https://github.com/manoletre/explainer-video) | 17 | Claude Code skill：以3Blue1Brown风格制作论文讲解视频，使用ManimGX动画，由本地LFM2.5-Audio配音 | [SAFE](https://agentskillshub.top/skill/manoletre/explainer-video/) |
| [addsumtech/topic-to-video](https://github.com/addsumtech/topic-to-video) | 15 | Claude Code/Codex skill：一句话成片，调研、试听脚本并代码构建（Three.js/Blender），带字幕、逐帧检查与任意语言免费配音。 | [SAFE](https://agentskillshub.top/skill/addsumtech/topic-to-video/) |
| [aldisansss/creative-aldi-stickman-animation](https://github.com/aldisansss/creative-aldi-stickman-animation) | 15 | 用代码制作 2D/3D 火柴人动画视频，同步旁白，直接生成 MP4。Creative Aldi 开发的 Claude skill。 | [SAFE](https://agentskillshub.top/skill/aldisansss/creative-aldi-stickman-animation/) |
| [undsky/doudou-remotion-whiteboard-skill](https://github.com/undsky/doudou-remotion-whiteboard-skill) | 15 | Remotion 通用手绘白板、纸张与草图动效引擎。 | [SAFE](https://agentskillshub.top/skill/undsky/doudou-remotion-whiteboard-skill/) |
| [fltman/infofilm](https://github.com/fltman/infofilm) | 14 | Claude Code skill：信息图解说片，1950年代新闻卡片、ElevenLabs旁白、Suno音乐、Gemini图像、Remotion语音同步场景 | [SAFE](https://agentskillshub.top/skill/fltman/infofilm/) |
| [jeevapravin/pitch-a-project](https://github.com/jeevapravin/pitch-a-project) | 14 | 将 git 仓库、产品或想法转化为风格统一的解说视频、幻灯片、脚本和短文档。适用于 Claude Code 及其他编程 agent 的 skill。 | [SAFE](https://agentskillshub.top/skill/jeevapravin/pitch-a-project/) |
| [mathruffian-dot/claude-motion-explainer-images](https://github.com/mathruffian-dot/claude-motion-explainer-images) | 14 | 让 coding agent 制作含授权照片和 AI 示意图的原理解说动画（HyperFrames＋中文旁白） | [SAFE](https://agentskillshub.top/skill/mathruffian-dot/claude-motion-explainer-images/) |
| [AmirMakir/papertalk](https://github.com/AmirMakir/papertalk) | 13 | 输入论文、博客或 X 帖子，生成画面展示旁白内容的解说短视频。Claude Code skill + MCP。 | [SAFE](https://agentskillshub.top/skill/AmirMakir/papertalk/) |
| [Science-Prof-Robot/recursive-math-animator](https://github.com/Science-Prof-Robot/recursive-math-animator) | 13 | Cursor 和 Claude Code 的 Manim 动画 skill:配音、基于 git 的场景版本管理,可选 Gemini 配音 | [SAFE](https://agentskillshub.top/skill/Science-Prof-Robot/recursive-math-animator/) |
| [aliangSSS/aliang-knowledge-video](https://github.com/aliangSSS/aliang-knowledge-video) | 13 | Claude Code skill：输入主题，生成「Vibe 知识大赏」风格中文知识短片（Remotion、卡点动效、拟音） | [SAFE](https://agentskillshub.top/skill/aliangSSS/aliang-knowledge-video/) |
| [crawfordxx/paper-cut-video-skill](https://github.com/crawfordxx/paper-cut-video-skill) | 13 | 脚本驱动的中文剪纸风讲解视频:匹配内容的角色、Remotion、豆包配音和语义字幕 | [SAFE](https://agentskillshub.top/skill/crawfordxx/paper-cut-video-skill/) |
| [kakaxi12/vox-director-codex](https://github.com/kakaxi12/vox-director-codex) | 13 | 用 ImageGen、HyperFrames 和 MiniMax 旁白制作 Vox 风格编辑式纸拼贴视频的 Codex skill | [SAFE](https://agentskillshub.top/skill/kakaxi12/vox-director-codex/) |
| [AmadeusBio-ai/Molecular_Animation](https://github.com/AmadeusBio-ai/Molecular_Animation) | 12 | 分子蛋白动画：Python流程，PDB/mmCIF、AlphaFold→MP4/WebM；Claude Code+Blender MCP，含热运动与证据等级 | [SAFE](https://agentskillshub.top/skill/AmadeusBio-ai/Molecular_Animation/) |
| [alireza12t/foldline](https://github.com/alireza12t/foldline) | 12 | Mac上用WebCodecs硬件H.264无头Chrome渲染canvas为MP4；Claude Code、Codex、Cursor的MCP；66种lemo-… | [SAFE](https://agentskillshub.top/skill/alireza12t/foldline/) |
| [erimburak/claude-video-studio](https://github.com/erimburak/claude-video-studio) | 12 | 点击视频中的问题，Claude 修复代码。Claude Code 免费本地工作室。 | [SAFE](https://agentskillshub.top/skill/erimburak/claude-video-studio/) |
| [per-simmons/vox-explainer-skill](https://github.com/per-simmons/vox-explainer-skill) | 12 | 用于制作经典 Vox 风格动画解说视频的 Agent skill，包含风格指南、工作流与合格检查清单。独立项目，与 Vox Media 无关。 | [SAFE](https://agentskillshub.top/skill/per-simmons/vox-explainer-skill/) |
| [jdrurka/explainer-skill](https://github.com/jdrurka/explainer-skill) | 11 | Claude Code skill：将任意主题制作成旁白、带字幕的讲解视频，由 Fish Audio Drama 3 配音 | [SAFE](https://agentskillshub.top/skill/jdrurka/explainer-skill/) |
| [lewislf/claude-code-video-studio](https://github.com/lewislf/claude-code-video-studio) | 11 | 使用 Claude Code 本地制作的旁白解说视频：OmniVoice、MusicGen、HyperFrames、SDXL | [SAFE](https://agentskillshub.top/skill/lewislf/claude-code-video-studio/) |
| [sepi2p/research-explainer-skill](https://github.com/sepi2p/research-explainer-skill) | 11 | Claude Code skill：制作英语和波斯语研究科普视频与幻灯片，含论断核查和真实数据图表 | [CAUTION](https://agentskillshub.top/skill/sepi2p/research-explainer-skill/) |
| [Ali-Aria/aria-animator](https://github.com/Ali-Aria/aria-animator) | 10 | 阿梨动画机（Aria Animator）：用 Remotion、豆包配音和霞鹜文楷制作可编辑动画讲解视频的 AI Agent Skill。 | [SAFE](https://agentskillshub.top/skill/Ali-Aria/aria-animator/) |
| [mathruffian-dot/claude-motion-explainer-video](https://github.com/mathruffian-dot/claude-motion-explainer-video) | 10 | 動畫講原理、照片作證、MiniMax H3 生成帶情緒的原理解說動畫（HyperFrames + 中文旁白） | [SAFE](https://agentskillshub.top/skill/mathruffian-dot/claude-motion-explainer-video/) |
| [ssrajadh/paperview](https://github.com/ssrajadh/paperview) | 10 | 把论文、代码库等做成讲解视频，本地渲染 + TTS，Claude Code 插件 | [SAFE](https://agentskillshub.top/skill/ssrajadh/paperview/) |
| [Tao-of-Sailing/rea-video-free](https://github.com/Tao-of-Sailing/rea-video-free) | 9 | 用于本地视频复刻与数学讲解视频制作的 Agent skill，使用 rea-video、ManimCE 和 Hypit，无需付费视频生成 API | [SAFE](https://agentskillshub.top/skill/Tao-of-Sailing/rea-video-free/) |
| [beriki770-ship-it/code-animations](https://github.com/beriki770-ship-it/code-animations) | 9 | Claude Code skill：用程序绘制每帧视频（Canvas 2D + Web Audio），无头渲染为 MP4，支持 16:9 / 9:16 / 4… | [SAFE](https://agentskillshub.top/skill/beriki770-ship-it/code-animations/) |
| [cyfcyfff/3d-cutaway-explainer](https://github.com/cyfcyfff/3d-cutaway-explainer) | 9 | 两阶段多后端9:16 3D剖视解说视频Agent Skill（外部VO+SRT、3D锚定标注、Playwright QA门禁、确定性MP4导出） | [SAFE](https://agentskillshub.top/skill/cyfcyfff/3d-cutaway-explainer/) |
| [cymcymcymcym/notes-to-video](https://github.com/cymcymcymcym/notes-to-video) | 9 | 把笔记做成 3Blue1Brown 风格的动画讲解视频，Claude Code skill + Manim + TTS + ffmpeg | [SAFE](https://agentskillshub.top/skill/cymcymcymcym/notes-to-video/) |
| [maxeffortyt/style-from-one-video](https://github.com/maxeffortyt/style-from-one-video) | 9 | Claude Code skill：给 Claude 一段视频即可生成同风格新动画，它会量化风格、用 Remotion 构建视频并对照原片为渲染结果评分。 | [SAFE](https://agentskillshub.top/skill/maxeffortyt/style-from-one-video/) |
| [sukai213/bilibili-ai-video](https://github.com/sukai213/bilibili-ai-video) | 9 | AI 科技测评视频制作与 B 站自动发布 Codex Skill：原创文案、Qwen3-TTS 配音、ffmpeg 剪辑、投稿 API 发布 | [SAFE](https://agentskillshub.top/skill/sukai213/bilibili-ai-video/) |
| [0x68616F4C/auto-popsci](https://github.com/0x68616F4C/auto-popsci) | 8 | 用 Manim 加 AI 旁白生成数学和科学科普视频的 agent skill | [SAFE](https://agentskillshub.top/skill/0x68616F4C/auto-popsci/) |
| [coding-ax/docvideoer](https://github.com/coding-ax/docvideoer) | 8 | 文档转视频 skills：把文档 URL、网页文章、Markdown 或文本转成带中文旁白的 Remotion 讲解视频 | [SAFE](https://agentskillshub.top/skill/coding-ax/docvideoer/) |
| [jjietay/clayducation](https://github.com/jjietay/clayducation) | 8 | 用柔和3D黏土风和无声吉祥物制作旁白教学视频的 Claude Code skill。语音生成前由一个 agent 检查脚本。 | [SAFE](https://agentskillshub.top/skill/jjietay/clayducation/) |
| [tmoody1973/pasteup](https://github.com/tmoody1973/pasteup) | 8 | Claude Code 半调纸张拼贴定格动画。剪切、粘贴、摇摆。从空白确定性组装，内置手工定格摇摆效果，无需付费视频模型。 | [SAFE](https://agentskillshub.top/skill/tmoody1973/pasteup/) |
| [Acorn2/frame-loom](https://github.com/Acorn2/frame-loom) | 7 | 面向 Coding Agents 的开源 skill，可用 Remotion 将文档转换为视频。 | [SAFE](https://agentskillshub.top/skill/Acorn2/frame-loom/) |
| [Omar-Hosny1/vox-documentary-studio](https://github.com/Omar-Hosny1/vox-documentary-studio) | 7 | Remotion (React+TypeScript+SVG) 构建的纪录片视频引擎。含音频对齐、动态地图、图表、软木板、胶片颗粒及 AI Agent Dir… | [SAFE](https://agentskillshub.top/skill/Omar-Hosny1/vox-documentary-studio/) |
| [OnurGumus/codebase-video](https://github.com/OnurGumus/codebase-video) | 7 | 将代码库转成经事实核查的旁白视频。Claude Code 插件：一个 agent 阅读代码，其他 agent 核验每条陈述，然后在本地制作视频。 | [SAFE](https://agentskillshub.top/skill/OnurGumus/codebase-video/) |
| [ashikurrahmanminha/bangla-explainer-shorts-skill](https://github.com/ashikurrahmanminha/bangla-explainer-shorts-skill) | 7 | 适用于 Claude Code 的 Agent Skill：制作含 2D 动态图形、逐词高亮字幕、问答与真实音效的孟加拉语解说 YouTube Shorts | [SAFE](https://agentskillshub.top/skill/ashikurrahmanminha/bangla-explainer-shorts-skill/) |
| [bassimeledath/manimate](https://github.com/bassimeledath/manimate) | 7 | 用自然语言和 Manim 生成图示/动画视频，适用于 Claude Code、Codex 等 AI agent 的 skill。 | [SAFE](https://agentskillshub.top/skill/bassimeledath/manimate/) |
| [ekomen77/erko-ai-video-engine](https://github.com/ekomen77/erko-ai-video-engine) | 7 | 将录音转换为 ekomen77 风格的 1080p 讲解视频引擎：Canvas + headless Chrome + FFmpeg 流程，agent ski… | [SAFE](https://agentskillshub.top/skill/ekomen77/erko-ai-video-engine/) |
| [isabellagreco1997/script-to-video](https://github.com/isabellagreco1997/script-to-video) | 7 | Turn a script into a narrated, word-synced explainer video (16:9 YouTube or 9:16 Reels/Shorts). Free local Kokoro voice, licensed web images, clips,… | [SAFE](https://agentskillshub.top/skill/isabellagreco1997/script-to-video/) |
| [itwanger/vibe-science](https://github.com/itwanger/vibe-science) | 7 | 面向 Claude Code、Codex、DeepSeek Harness 的中文数理化生科普视频 skill，含 Remotion 动画和可运行样例。 | [SAFE](https://agentskillshub.top/skill/itwanger/vibe-science/) |
| [jinjin1/scenewright](https://github.com/jinjin1/scenewright) | 7 | Claude Code 原生流水线：把源文本做成带旁白、Remotion 渲染的 YouTube 讲解视频，本地韩语 TTS | [SAFE](https://agentskillshub.top/skill/jinjin1/scenewright/) |
| [maszam31/cartoon-3d-shorts](https://github.com/maszam31/cartoon-3d-shorts) | 7 | Claude Code skill：3D世界中的2D卡通角色动画短视频（Remotion + three.js），印尼语旁白、字幕、音乐和音效。 | [SAFE](https://agentskillshub.top/skill/maszam31/cartoon-3d-shorts/) |
| [pandeymynk/map-history-video-skill](https://github.com/pandeymynk/map-history-video-skill) | 7 | Claude skill：免费本地制作 YouTube 动画地图历史/经济解说视频、缩略图和 Shorts，无需 API key | [SAFE](https://agentskillshub.top/skill/pandeymynk/map-history-video-skill/) |
| [pjecuacion/script-to-video-skill](https://github.com/pjecuacion/script-to-video-skill) | 7 | 面向 HyperFrames 工作流的公开版脚本转视频 skill，路径已脱敏，示例不含密钥 | [SAFE](https://agentskillshub.top/skill/pjecuacion/script-to-video-skill/) |
| [z1fex/3D-Cartoon-Style-Animation-Claude-Skill](https://github.com/z1fex/3D-Cartoon-Style-Animation-Claude-Skill) | 7 | Claude 3D 卡通动画 skill，可制作任意主题30-60秒9:16竖屏解说短视频，支持大头角色、重音眨眼换脸、数字实体化、随声弹出字幕与动作音效。 | [SAFE](https://agentskillshub.top/skill/z1fex/3D-Cartoon-Style-Animation-Claude-Skill/) |
| [Marwanenoudouar10/motion-explainer](https://github.com/Marwanenoudouar10/motion-explainer) | 6 | Claude Code skill：用 Remotion 纯代码制作旁白动效解说视频，含调研、事实核查、配音、分章构建打磨 agent、字幕、音效、QA、渲染 | [SAFE](https://agentskillshub.top/skill/Marwanenoudouar10/motion-explainer/) |
| [Nealsun1993/talk-workbench](https://github.com/Nealsun1993/talk-workbench) | 6 | 口播工作台：配音驱动的竖屏讲解视频 skill、Remotion 组件库与动效规范。 | [SAFE](https://agentskillshub.top/skill/Nealsun1993/talk-workbench/) |
| [SalimLouDev/whats-the-difference-shorts-skill](https://github.com/SalimLouDev/whats-the-difference-shorts-skill) | 6 | 可复用 Codex skill，制作“有何区别？”YouTube Shorts，含鲜明示例、火柴人主讲、Kokoro 旁白和同步 Remotion 时间轴。 | [SAFE](https://agentskillshub.top/skill/SalimLouDev/whats-the-difference-shorts-skill/) |
| [arthurkatcher/explainer-video](https://github.com/arthurkatcher/explainer-video) | 6 | Agent skill: motion-graphics explainer videos made entirely in code (Remotion + numpy music) | [SAFE](https://agentskillshub.top/skill/arthurkatcher/explainer-video/) |
| [centraltowerlabs/diagram-tour](https://github.com/centraltowerlabs/diagram-tour) | 6 | 为代码库（或其他复杂系统）生成讲解导览视频的 Claude Skill | [SAFE](https://agentskillshub.top/skill/centraltowerlabs/diagram-tour/) |
| [hdduytran/one-studio-skill](https://github.com/hdduytran/one-studio-skill) | 6 | 一体化视频创作 skill | [SAFE](https://agentskillshub.top/skill/hdduytran/one-studio-skill/) |
| [malachi-user/whiteboard-video](https://github.com/malachi-user/whiteboard-video) | 6 | 用代码编写白板解说视频。适用于 Claude Code 和 Codex 的 agent skill：真实手部书写、绘制并上色你的故事，免费渲染为 MP4。 | [SAFE](https://agentskillshub.top/skill/malachi-user/whiteboard-video/) |
| [rosasynthesiz/claude-animation-studio](https://github.com/rosasynthesiz/claude-animation-studio) | 6 | 将 Opus 变为微型动画工作室的 Claude Code skill，包含脚本、HTML/GSAP 动画、本地语音与词级计时，以及数值校验的混音 | [SAFE](https://agentskillshub.top/skill/rosasynthesiz/claude-animation-studio/) |
| [tjxj/z-motion-video](https://github.com/tjxj/z-motion-video) | 6 | 将口播稿转为动效讲解视频的 Agent Skill，含 15 套版式与示范稿，支持 3:4、9:16、16:9 画幅，画面随口播同步出场。 | [CAUTION](https://agentskillshub.top/skill/tjxj/z-motion-video/) |
| [AlbertPine/vibe-knowledge-video-director](https://github.com/AlbertPine/vibe-knowledge-video-director) | 5 | 用于制作基于研究、故事优先的中文知识视频的 Codex skill，含连续动态图形、语义化屏幕文字和渲染级质量检查。 | [SAFE](https://agentskillshub.top/skill/AlbertPine/vibe-knowledge-video-director/) |
| [Balance0014/source-to-explainer-video](https://github.com/Balance0014/source-to-explainer-video) | 5 | 面向 coding agent 的解说视频 skill：将 GitHub 仓库、产品页或文档转为本地渲染、基于源内容的动态短视频，专为 Codex 构建。 | [SAFE](https://agentskillshub.top/skill/Balance0014/source-to-explainer-video/) |
| [Rajesh-Royal/under-the-hood](https://github.com/Rajesh-Royal/under-the-hood) | 5 | 将技术主题或代码转为带解说动画视频的 Claude Code skill，支持手绘动画、本地自定义语音 TTS、同步音乐音效及 1080p MP4。 | [SAFE](https://agentskillshub.top/skill/Rajesh-Royal/under-the-hood/) |
| [blen-labs/explainer-video](https://github.com/blen-labs/explainer-video) | 5 | Claude Code skill 与插件：在本地制作带动态图形的旁白解说视频 | [SAFE](https://agentskillshub.top/skill/blen-labs/explainer-video/) |
| [mrgoraya/stickman-explainer](https://github.com/mrgoraya/stickman-explainer) | 5 | 基于 Remotion 的 Claude Code 插件，用于制作火柴人财经解说视频，含涂鸦道具、高亮真实文档、免费 AI 配音与一键安装。 | [SAFE](https://agentskillshub.top/skill/mrgoraya/stickman-explainer/) |
| [seeyouintokyo/science-video-skill](https://github.com/seeyouintokyo/science-video-skill) | 5 | 用代码生成科普动画短片：Remotion、MiniMax 中文解说与 CC0 配乐，45 秒横屏 mp4（WorkBuddy/Claude Skill）。 | [SAFE](https://agentskillshub.top/skill/seeyouintokyo/science-video-skill/) |
| [steseven/vibe-make](https://github.com/steseven/vibe-make) | 5 | 从选题到成片，配合 HyperFrames 制作抖音 Vibe知识大赏 知识视频的 Claude Code skill | [SAFE](https://agentskillshub.top/skill/steseven/vibe-make/) |
| [RohanRatwani/explainer-video-opus-5.5](https://github.com/RohanRatwani/explainer-video-opus-5.5) | 2 | Claude Code skill: turn a topic into a motion-design explainer video (YouTube 16:9 or Shorts) with an AI voice or your own, every animation timed to… | [SAFE](https://agentskillshub.top/skill/RohanRatwani/explainer-video-opus-5.5/) |
| [git-story-film](https://github.com/EverMind-AI/Raven/tree/HEAD/skills/git-story-film) | 所在仓库 EverMind-AI/Raven: 6.5k | 把一个仓库的 Git 历史拍成两分钟左右的手绘动画短片：故事、角色、分镜、浏览器预览，最后渲染 4K/60fps MP4 | [SAFE](https://agentskillshub.top/skill/EverMind-AI/Raven/) |

<a id="type-editing"></a>
## ✂️ 剪辑与后期

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-editing)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/FireRedTeam/FireRed-OpenStoryline"><img src="assets/previews/FireRedTeam__FireRed-OpenStoryline.jpg" width="260" alt="FireRedTeam/FireRed-OpenStoryline"></a><br><sub><a href="https://github.com/FireRedTeam/FireRed-OpenStoryline">FireRedTeam/FireRed-OpenStoryline</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP"><img src="assets/previews/hetpatel-11__Adobe_Premiere_Pro_MCP.jpg" width="260" alt="hetpatel-11/Adobe_Premiere_Pro_MCP"></a><br><sub><a href="https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP">hetpatel-11/Adobe_Premiere_Pro_MCP</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/AgriciDaniel/claude-shorts"><img src="assets/previews/AgriciDaniel__claude-shorts.jpg" width="260" alt="AgriciDaniel/claude-shorts"></a><br><sub><a href="https://github.com/AgriciDaniel/claude-shorts">AgriciDaniel/claude-shorts</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [0xsline/OpenChatCut](https://github.com/0xsline/OpenChatCut) | 4.0k | 开源、本地优先的对话式 AI 视频编辑器，带专业多轨时间线、Agent Skills、MCP 集成和 Remotion 渲染 | [SAFE](https://agentskillshub.top/skill/0xsline/OpenChatCut/) |
| [FireRedTeam/FireRed-OpenStoryline](https://github.com/FireRedTeam/FireRed-OpenStoryline) | 3.9k | AI 视频剪辑 agent：用自然语言交互、LLM 规划和工具编排做导演式剪辑，支持可复用的 Style Skills | [SAFE](https://agentskillshub.top/skill/FireRedTeam/FireRed-OpenStoryline/) |
| [Agentchengfeng/chengfeng-videocut-skills](https://github.com/Agentchengfeng/chengfeng-videocut-skills) | 3.4k | 用 Claude Code Skills 做的视频剪辑 agent | [SAFE](https://agentskillshub.top/skill/Agentchengfeng/chengfeng-videocut-skills/) |
| [JimLiu/baocut](https://github.com/JimLiu/baocut) | 2.0k | 驱动 BaoCut 应用的开源 agent skill：在 Claude Code、Codex 里完成转写、字幕、翻译和剪辑 | [SAFE](https://agentskillshub.top/skill/JimLiu/baocut/) |
| [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics) | 2.0k | Claude Code 和 Codex 的动态图形制作技能。 | [SAFE](https://agentskillshub.top/skill/Barty-Bart/motion-graphics/) |
| [Vibha-Ramprakash/claude-video-effects](https://github.com/Vibha-Ramprakash/claude-video-effects) | 1.8k | Claude Code：51个视频特效，输入 /effects orbit；支持面部跟踪和头后图层。Hop Studio/@vibha.in.progress | [SAFE](https://agentskillshub.top/skill/Vibha-Ramprakash/claude-video-effects/) |
| [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor) | 1.8k | 口播 Reels 的 AI 视频剪辑 skill，基于 HyperFrames：7 种风格、避开人脸的字幕、动效场景，可逆向还原参考剪辑 | [SAFE](https://agentskillshub.top/skill/kurbaitaev/ghost-editor/) |
| [pireel/pireel](https://github.com/pireel/pireel) | 1.7k | Capcut 的开源替代品 ChatCut。任何 AI agent 都可通过 MCP 驱动。 | [SAFE](https://agentskillshub.top/skill/pireel/pireel/) |
| [hetpatel-11/Adobe_Premiere_Pro_MCP](https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP) | 1.2k | Adobe Premiere Pro MCP：通过 MCP 为 Codex、Claude 等客户端提供 AI 驱动的视频剪辑工具 | [SAFE](https://agentskillshub.top/skill/hetpatel-11/Adobe_Premiere_Pro_MCP/) |
| [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts) | 1.1k | 交互式长视频转短视频的 Claude Code skill：Remotion 渲染动态字幕、AI 片段评分、光标跟踪和音频感知的边界吸附 | [SAFE](https://agentskillshub.top/skill/AgriciDaniel/claude-shorts/) |
| [binkljinokef/hyperframes](https://github.com/binkljinokef/hyperframes) | 865 | hyperframes 是开源 AI 视频编辑器，可在帧级精确时间轴上通过 Claude Code 剪辑素材、创作和重制任意视频。 | [SAFE](https://agentskillshub.top/skill/binkljinokef/hyperframes/) |
| [cartesiancs/cartcut](https://github.com/cartesiancs/cartcut) | 847 | 给 AI agent 用的视频编辑器，相信开源可以胜过商业工具 | [SAFE](https://agentskillshub.top/skill/cartesiancs/cartcut/) |
| [zenstory-ai/video-recap-skills](https://github.com/zenstory-ai/video-recap-skills) | 748 | 用 Claude Code skills 把视频做成中文解说成片，可选一键导出可编辑剪映草稿 | [SAFE](https://agentskillshub.top/skill/zenstory-ai/video-recap-skills/) |
| [leancoderkavy/premiere-pro-mcp](https://github.com/leancoderkavy/premiere-pro-mcp) | 716 | 独立、本地优先的 Adobe Premiere Pro MCP 服务器，通过本地 CEP 桥接连接 Claude、Codex 或 Cursor | [SAFE](https://agentskillshub.top/skill/leancoderkavy/premiere-pro-mcp/) |
| [Jaycheng1103/chatgpt-video-editing-skills](https://github.com/Jaycheng1103/chatgpt-video-editing-skills) | 672 | 使用 ChatGPT/Codex 安装 AI 剪辑环境，并按八个步骤完成可验证的短视频剪辑。 | [SAFE](https://agentskillshub.top/skill/Jaycheng1103/chatgpt-video-editing-skills/) |
| [sakuraoxo-clio/weiyu-vibevideo-skills](https://github.com/sakuraoxo-clio/weiyu-vibevideo-skills) | 649 | 喂鱼的 AI 剪辑 Skills，包含人后大字与圆窗关系图（Claude Code / Codex），个人免费，禁止商用（CC BY-NC-SA 4.0）。 | [SAFE](https://agentskillshub.top/skill/sakuraoxo-clio/weiyu-vibevideo-skills/) |
| [YeJe-cpu/SeeCut](https://github.com/YeJe-cpu/SeeCut) | 640 | 会自己看成片的 AI 剪辑 skill：数字人或真人口播 → 自动精剪成网感动效短视频，可选导出剪映分层草稿 | [SAFE](https://agentskillshub.top/skill/YeJe-cpu/SeeCut/) |
| [hassancs91/claude-youtube-editor](https://github.com/hassancs91/claude-youtube-editor) | 427 | 录好口播，其余交给 Claude Code：剪辑、画面、配音、音效、封面和 YouTube 上传 | [SAFE](https://agentskillshub.top/skill/hassancs91/claude-youtube-editor/) |
| [Melvynx/video-agent-skills](https://github.com/Melvynx/video-agent-skills) | 394 | 免费 Claude Code skills，用于编写脚本、剪辑和发布 Shorts、Reels、TikTok、YouTube 视频，自带渲染引擎，本地运行。 | [SAFE](https://agentskillshub.top/skill/Melvynx/video-agent-skills/) |
| [mrpaidsocial/mrpaidsocial-video-editor-agent](https://github.com/mrpaidsocial/mrpaidsocial-video-editor-agent) | 246 | Claude Code skill 包：端到端编辑短视频，复刻参考视频风格，制作品牌动效，使用 ElevenLabs 设计声音，逐帧质检和时间线评论审核 | [SAFE](https://agentskillshub.top/skill/mrpaidsocial/mrpaidsocial-video-editor-agent/) |
| [alisadiq-ai/favstash-ai-video-editing-skills](https://github.com/alisadiq-ai/favstash-ai-video-editing-skills) | 227 | 用自适应 AI 剪辑、字幕和动态图形制作 Instagram Reels、TikTok 和 YouTube Shorts，连接 FavStash 进行规划、发… | [SAFE](https://agentskillshub.top/skill/alisadiq-ai/favstash-ai-video-editing-skills/) |
| [Xiangyu-CAS/rea-capcut](https://github.com/Xiangyu-CAS/rea-capcut) | 221 | ReaCut：REA × CapCut，基于 REA 辅助的授权本地行为与格式研究重建的开源视频编辑器；不含 CapCut 专有代码或资源。离线桌面应用与 C… | [SAFE](https://agentskillshub.top/skill/Xiangyu-CAS/rea-capcut/) |
| [znyupup/ai-video-editing-skill](https://github.com/znyupup/ai-video-editing-skill) | 218 | 自动剪辑 vlog 的 AI Agent Skill：输入原始素材，输出成片，基于 ffmpeg + Whisper + Vision API | [SAFE](https://agentskillshub.top/skill/znyupup/ai-video-editing-skill/) |
| [artemnovitckii/claude-editing-skills](https://github.com/artemnovitckii/claude-editing-skills) | 217 | 用 Claude Code skills 将口播片段剪成短视频：试播、人物幕后、讲解、分屏、榜单、故事。本地用 HyperFrames 渲染。 | [SAFE](https://agentskillshub.top/skill/artemnovitckii/claude-editing-skills/) |
| [Cassette-Editor/oh-my-cassette](https://github.com/Cassette-Editor/oh-my-cassette) | 212 | 你的随身 AI 剪辑搭档：面向 Claude Code、Codex、Hermes 和 OpenCode 的 AI 视频剪辑插件与 MCP 服务器 | [SAFE](https://agentskillshub.top/skill/Cassette-Editor/oh-my-cassette/) |
| [0xpratzyy/subtle](https://github.com/0xpratzyy/subtle) | 195 | 在本地制作动态字幕和节拍同步歌词视频，为 Codex、Claude Code 和命令行提供 26 种样式。 | [SAFE](https://agentskillshub.top/skill/0xpratzyy/subtle/) |
| [Fangx-AI/fangxin-cut-skill](https://github.com/Fangx-AI/fangxin-cut-skill) | 189 | Fangxin Cut Skill，方鑫的口播与录屏剪辑工具，可用 Codex 或 Claude Code 拆分录制、挑选片段、剪辑录屏演示并对比封面。 | [SAFE](https://agentskillshub.top/skill/Fangx-AI/fangxin-cut-skill/) |
| [RoverEva/eva-video-style](https://github.com/RoverEva/eva-video-style) | 177 | Eva Video Style 是开源 AI 视频编辑 skill，支持为口播视频添加模板、电影效果、动态图形、动画字幕和多种剪辑风格。 | [SAFE](https://agentskillshub.top/skill/RoverEva/eva-video-style/) |
| [ayushozha/AdobePremiereProMCP](https://github.com/ayushozha/AdobePremiereProMCP) | 160 | Adobe Premiere Pro 的 MCP 服务器：1,027 个工具，覆盖时间线剪辑、调色、混音、特效和导出 | [SAFE](https://agentskillshub.top/skill/ayushozha/AdobePremiereProMCP/) |
| [JUNKDOGE-JOE/after-effects-mcp](https://github.com/JUNKDOGE-JOE/after-effects-mcp) | 139 | agent 驱动的 After Effects 自动化：MCP 服务器 + CEP 插件，提供 30 个 ae.* 工具 | [SAFE](https://agentskillshub.top/skill/JUNKDOGE-JOE/after-effects-mcp/) |
| [naive-kun/naive-video-skill](https://github.com/naive-kun/naive-video-skill) | 139 | 把口播视频做成带字幕和动效成片的 Codex skill | [SAFE](https://agentskillshub.top/skill/naive-kun/naive-video-skill/) |
| [louisedesadeleer/cut-video](https://github.com/louisedesadeleer/cut-video) | 135 | Claude Code skill：精简长录制内容，去掉静音、语气词和空白，保留笑声和喜剧停顿，在 Apple Silicon 上运行快 | [SAFE](https://agentskillshub.top/skill/louisedesadeleer/cut-video/) |
| [Jadouminou/final-phase-lite](https://github.com/Jadouminou/final-phase-lite) | 124 | 用于 Claude Code 或 OpenCode 视频的免费窗口：观看 AI 工作，无需渲染即可播放，圈出内容并说明修改要求。 | [SAFE](https://agentskillshub.top/skill/Jadouminou/final-phase-lite/) |
| [naomimetzger/cookbook](https://github.com/naomimetzger/cookbook) | 121 | 适用于 Claude Code 和 Codex 的 10 个免费剪辑方案，用于口播视频，每次一个效果：先出静帧，确认后再渲染。 | [SAFE](https://agentskillshub.top/skill/naomimetzger/cookbook/) |
| [Monet-AI-Editor/Monet](https://github.com/Monet-AI-Editor/Monet) | 118 | 用 Claude Code 或 Codex 剪辑视频、设计图片 | [SAFE](https://agentskillshub.top/skill/Monet-AI-Editor/Monet/) |
| [whystrohm/shotkit](https://github.com/whystrohm/shotkit) | 110 | 批量交付符合品牌规范的视频，在画板上规划每个镜头、逐帧检查并渲染各种尺寸，适用于 Mac 的 Claude Code 插件与 Canvas。 | [SAFE](https://agentskillshub.top/skill/whystrohm/shotkit/) |
| [AKMessi/vex](https://github.com/AKMessi/vex) | 103 | 视频剪辑版的 Claude Code | [SAFE](https://agentskillshub.top/skill/AKMessi/vex/) |
| [soyenriquerocha/video-editor-architect](https://github.com/soyenriquerocha/video-editor-architect) | 99 | 克隆并在Claude Code打开，agent引导训练个人Reels剪辑风格。Claude执导、Remotion渲染，支持macOS/Windows及西/英。 | [CAUTION](https://agentskillshub.top/skill/soyenriquerocha/video-editor-architect/) |
| [AISEO-VirtualabDigital/mcp-video-editor](https://github.com/AISEO-VirtualabDigital/mcp-video-editor) | 87 | 免费CapCut/OpenCut MCP server，支持Cursor、Claude、Codex等；58个工具含时间线、特效、配音、Remotion/Hyp… | [SAFE](https://agentskillshub.top/skill/AISEO-VirtualabDigital/mcp-video-editor/) |
| [zhouyuechuan2025-ui/aipacking](https://github.com/zhouyuechuan2025-ui/aipacking) | 85 | aipacking：AI口播视频包装 skill，支持 HyperFrames 分镜、Remotion 动效和预览审核。 | [SAFE](https://agentskillshub.top/skill/zhouyuechuan2025-ui/aipacking/) |
| [frankShan001/CutVoke](https://github.com/frankShan001/CutVoke) | 81 | Open-source AI video editor with a built-in MCP server: Claude Code, Codex, Cursor or any MCP client edits the same multi-track timeline you do. Loca… | [SAFE](https://agentskillshub.top/skill/frankShan001/CutVoke/) |
| [Denkocut/denkocut](https://github.com/Denkocut/denkocut) | 74 | 面向人类主导内容的 AI 原生视频编辑器，Agent 可在编辑器或 CLI/MCP 剪辑并由人审核，兼容本地模型、Claude Code 和 Codex。 | [SAFE](https://agentskillshub.top/skill/Denkocut/denkocut/) |
| [faisalkhanzemi/insta-edits-for-claude](https://github.com/faisalkhanzemi/insta-edits-for-claude) | 60 | Instagram Edits (Mac) 的 Claude Code 插件与 MCP 服务，含 274 个工具，支持 Reels 卡点、字幕、转场与导出。 | [SAFE](https://agentskillshub.top/skill/faisalkhanzemi/insta-edits-for-claude/) |
| [pedroxcardoso/maquina-cortes-gta](https://github.com/pedroxcardoso/maquina-cortes-gta) | 55 | Claude Code 的 skill：将长视频剪成多个 GTA 6 Shorts（半屏主播、半屏视频，逐字字幕）。Remotion + whisper.cpp | [SAFE](https://agentskillshub.top/skill/pedroxcardoso/maquina-cortes-gta/) |
| [ops120/video-recap-skills-plus](https://github.com/ops120/video-recap-skills-plus) | 48 | 用 Claude Code skill 把任何视频剪辑成中文解说视频，支持剪映导出 | [CAUTION](https://agentskillshub.top/skill/ops120/video-recap-skills-plus/) |
| [hahadu4520/vlog-cut](https://github.com/hahadu4520/vlog-cut) | 47 | 给 Claude Code 用的「按文案剪辑」流水线 | [SAFE](https://agentskillshub.top/skill/hahadu4520/vlog-cut/) |
| [darrenli6/JJKoubo](https://github.com/darrenli6/JJKoubo) | 42 | JJ 口播：本地优先的视频剪辑 Skills 合集，面向口播、访谈、知识分享等以讲话为主的视频 | [SAFE](https://agentskillshub.top/skill/darrenli6/JJKoubo/) |
| [Kappaemme-git/codex-video-short-maker-skill](https://github.com/Kappaemme-git/codex-video-short-maker-skill) | 38 |  | [SAFE](https://agentskillshub.top/skill/Kappaemme-git/codex-video-short-maker-skill/) |
| [skailabinfo/claude-video-harness](https://github.com/skailabinfo/claude-video-harness) | 33 | 在 Claude Code + Remotion 中制作竖屏真人讲解视频：克隆并回答问题，配置视频流程 | [SAFE](https://agentskillshub.top/skill/skailabinfo/claude-video-harness/) |
| [jasonc00person/claude-video-effects](https://github.com/jasonc00person/claude-video-effects) | 32 | Claude 为你的视频制作 17 种特效。一个免费的 Claude Code skill：将链接粘贴到 Claude Code 并要求添加特效。 | [SAFE](https://agentskillshub.top/skill/jasonc00person/claude-video-effects/) |
| [paytonbilodeau/vibe-edit](https://github.com/paytonbilodeau/vibe-edit) | 29 | 免费开源AI剪辑器，不限AI订阅：防吞字剪辑、优选镜头、Log调色示波器、专业音频、125 MCP工具、34 skill、CLI与Creative Stack | [SAFE](https://agentskillshub.top/skill/paytonbilodeau/vibe-edit/) |
| [rtadewald/agent-video-editor](https://github.com/rtadewald/agent-video-editor) | 29 | 我的 Skills、Web 应用和工作流集合，用于 AI 自动化视频编辑 | [SAFE](https://agentskillshub.top/skill/rtadewald/agent-video-editor/) |
| [jasonlee-breadcrumb/motion-reel](https://github.com/jasonlee-breadcrumb/motion-reel) | 27 | Claude Code skill：将口播视频转为带代码构建动态图形的竖屏短视频，包含分镜、代理和成片。 | [SAFE](https://agentskillshub.top/skill/jasonlee-breadcrumb/motion-reel/) |
| [ZiadAbdelkarim/beat-synced-edit](https://github.com/ZiadAbdelkarim/beat-synced-edit) | 26 | 自动卡点剪辑：输入歌曲和原始素材，分析节拍、能量和场景后剪出成片，附带 Claude Code skill | [SAFE](https://agentskillshub.top/skill/ZiadAbdelkarim/beat-synced-edit/) |
| [manoswe/OpenVibeCut](https://github.com/manoswe/OpenVibeCut) | 24 | 开源本地优先的 agent 视频编辑器，让 Claude Code、Codex 等编程 agent 用自然语言创建、编辑和导出视频并控制时间线，免费可扩展无水印 | [SAFE](https://agentskillshub.top/skill/manoswe/OpenVibeCut/) |
| [denyakortunov/family-travel-editor](https://github.com/denyakortunov/family-travel-editor) | 23 | 用于整理旅行素材、规划场景并在首选编辑器中修改影片的 AI agent skill。不是独立视频编辑器。 | [SAFE](https://agentskillshub.top/skill/denyakortunov/family-travel-editor/) |
| [davidbfrogman/davecto-cutroom](https://github.com/davidbfrogman/davecto-cutroom) | 21 | 用 Claude 编辑真人出镜视频：本地编辑器、笔记流程、品牌字幕和动画。适用于 macOS 的 Claude Code 插件。 | [SAFE](https://agentskillshub.top/skill/davidbfrogman/davecto-cutroom/) |
| [nomicsadmin/editor-video-ia](https://github.com/nomicsadmin/editor-video-ia) | 21 | Claude Code 内的视频编辑器：上传视频、剪辑说明和参考素材，获得剪辑好的reels。按语音剪辑，逐词加字幕，在对应词处切换画面，可在Mac上运行。 | [SAFE](https://agentskillshub.top/skill/nomicsadmin/editor-video-ia/) |
| [rahlquist/hermes-video-toolchain](https://github.com/rahlquist/hermes-video-toolchain) | 21 | Hermes Agent 的免费开源视频制作流程：OpenScreen 捕获、HyperFrames 制作、无头后处理，整合为一个 skill。 | [CAUTION](https://agentskillshub.top/skill/rahlquist/hermes-video-toolchain/) |
| [jincheng2026/jc-remotion-skills](https://github.com/jincheng2026/jc-remotion-skills) | 20 | Remotion 口播视频 AI 成片工作流（Codex / Claude Code）：粗剪 + SRT 进，带 MG 包装、音效、母带的成片出 | [SAFE](https://agentskillshub.top/skill/jincheng2026/jc-remotion-skills/) |
| [d4niel-fr/shdw-video-editor](https://github.com/d4niel-fr/shdw-video-editor) | 19 | 开源编辑器：DaVinci Resolve式时间线，Claude Code/Codex agent用代码处理动效、剪辑调色字幕导出；Windows/macOS | [SAFE](https://agentskillshub.top/skill/d4niel-fr/shdw-video-editor/) |
| [griffinwooldridge/talking-head-editor](https://github.com/griffinwooldridge/talking-head-editor) | 19 | 用于剪辑原始真人讲解视频的 Claude skill：紧凑剪辑、清晰人声、字幕和代码实现的动态图形 | [SAFE](https://agentskillshub.top/skill/griffinwooldridge/talking-head-editor/) |
| [kajisho5/remotion-ffmpeg-skill](https://github.com/kajisho5/remotion-ffmpeg-skill) | 19 | 通过 ffmpeg-skill 将经测量的 Remotion 动效渲染到实拍视频上，并验证输出。 | [SAFE](https://agentskillshub.top/skill/kajisho5/remotion-ffmpeg-skill/) |
| [onuryildriim/claude-kurgu-atolyesi](https://github.com/onuryildriim/claude-kurgu-atolyesi) | 19 | 用 Claude Code 编程剪辑口播 YouTube 视频：Remotion + FFmpeg，融入品牌风格 | [SAFE](https://agentskillshub.top/skill/onuryildriim/claude-kurgu-atolyesi/) |
| [ctskool/claude-edit](https://github.com/ctskool/claude-edit) | 18 | 按节奏剪辑口播视频的 Claude Code skill，输入原片和精确到秒的批注，输出 4K 成片，支持 6 种风格短视频及 16:9 长视频。 | [SAFE](https://agentskillshub.top/skill/ctskool/claude-edit/) |
| [yerinsabraham/video-edit-skill](https://github.com/yerinsabraham/video-edit-skill) | 17 | 导入素材，输入 /video-edit，生成短视频：精选镜头、动态字幕、身后文字、Logo、缩放、声音、调色。本地Claude Code+Codex skil… | [SAFE](https://agentskillshub.top/skill/yerinsabraham/video-edit-skill/) |
| [PoetCoderJun/MotionTalk](https://github.com/PoetCoderJun/MotionTalk) | 14 | 用一个 Agent Skill 把剪好的口播视频做成动态图形视频 | [SAFE](https://agentskillshub.top/skill/PoetCoderJun/MotionTalk/) |
| [Fagan1024/smart-video-editor](https://github.com/Fagan1024/smart-video-editor) | 13 | 会看画面的 AI 自动剪辑 Skill：先用视觉模型看懂素材再决定剪哪几秒 | [SAFE](https://agentskillshub.top/skill/Fagan1024/smart-video-editor/) |
| [brookejlacey/boring-tools](https://github.com/brookejlacey/boring-tools) | 13 | Agent 驱动的视频编辑，编辑内容就是文本。无需时间线、项目文件或上传。使用 ffmpeg、whisper、python 和 SKILL.md。 | [SAFE](https://agentskillshub.top/skill/brookejlacey/boring-tools/) |
| [qingyunAGI/qingyun-cine-skill](https://github.com/qingyunAGI/qingyun-cine-skill) | 13 | 先规划后剪辑的电影感视频剪辑 Codex skill，适用于预告片、卡点剪辑、宣传片和精彩集锦 | [SAFE](https://agentskillshub.top/skill/qingyunAGI/qingyun-cine-skill/) |
| [cocolayuan/videoclip-AI-skill](https://github.com/cocolayuan/videoclip-AI-skill) | 12 | 基于 Claude Skill 的视频全自动剪辑工具包 | [SAFE](https://agentskillshub.top/skill/cocolayuan/videoclip-AI-skill/) |
| [HibaBenzahra/HibAi-Editing-Studio](https://github.com/HibaBenzahra/HibAi-Editing-Studio) | 11 | HibAI Studio：Claude skill，将口播视频剪成短视频，去除静音，生成逐词Darija/Arabic字幕和品牌色动态图形。Hiba @hib… | [SAFE](https://agentskillshub.top/skill/HibaBenzahra/HibAi-Editing-Studio/) |
| [aimvgg/claude-video-editing-skills](https://github.com/aimvgg/claude-video-editing-skills) | 11 | Claude 视频剪辑 skills：台词定位、逐镜头重绘、V2V 换人、AI 视频清理与渲染检查，用 npx skills 装入 Claude Code。 | [SAFE](https://agentskillshub.top/skill/aimvgg/claude-video-editing-skills/) |
| [Mocdew/ai-clipper](https://github.com/Mocdew/ai-clipper) | 10 | Clipsmith：一条命令将长视频转为带字幕的 Shorts、Reels 和 TikToks，免费开源、本地运行、无水印的 Claude Code 插件。 | [SAFE](https://agentskillshub.top/skill/Mocdew/ai-clipper/) |
| [ekanshvcpkg/VBASE](https://github.com/ekanshvcpkg/VBASE) | 9 | VBASE 是一款 Claude Code 插件，将原始素材剪成视频，支持剪切、字幕、3D 操作、镜头运动和审片。 | [SAFE](https://agentskillshub.top/skill/ekanshvcpkg/VBASE/) |
| [siyuan-liu31/animeflow](https://github.com/siyuan-liu31/animeflow) | 9 | 面向动漫剪辑、音乐视频、解说和新闻的 4 个 Codex skill，用于规划曲线变速、匹配切镜动作和检查字幕，附中英文指南。 | [SAFE](https://agentskillshub.top/skill/siyuan-liu31/animeflow/) |
| [vincentventalon/claude-code-video-editing-skill](https://github.com/vincentventalon/claude-code-video-editing-skill) | 8 | Claude Code skill：自动粗剪口播视频，合并片段、去静音和口头禅、保留最后一次录制并转写（ffmpeg + whisper.cpp），支持 ma… | [SAFE](https://agentskillshub.top/skill/vincentventalon/claude-code-video-editing-skill/) |
| [jackjls/jtxvideo-skill](https://github.com/jackjls/jtxvideo-skill) | 7 | Codex + HyperFrames 口播视频制作 Skill：按 SRT、结构、分镜、设计、渲染的审核流程生成 AI 金融短视频 | [SAFE](https://agentskillshub.top/skill/jackjls/jtxvideo-skill/) |
| [kyleherbel/Longplay](https://github.com/kyleherbel/Longplay) | 7 | 长视频 AI 剪辑器：导入原始口播录像，生成剪辑紧凑、带动态设计且适配手机端的 YouTube 视频。Claude Code + Remotion。 | [SAFE](https://agentskillshub.top/skill/kyleherbel/Longplay/) |
| [OpenOrbitLabs/Vedit](https://github.com/OpenOrbitLabs/Vedit) | 6 | 面向创作者的开源 AI 视频编辑器：剪除停顿和废片、添加字幕、为 Shorts/Reels 调整构图，提供 CLI 和 Claude Code skill。 | [CAUTION](https://agentskillshub.top/skill/OpenOrbitLabs/Vedit/) |
| [UgurKeskekci/claude-video-kit](https://github.com/UgurKeskekci/claude-video-kit) | 6 | 用 Claude Code 剪辑口播视频的 skill：横屏剪辑、Reels、X 动画和代码动画。 | [SAFE](https://agentskillshub.top/skill/UgurKeskekci/claude-video-kit/) |
| [hahadu4520/newcut-video-clipping-skill](https://github.com/hahadu4520/newcut-video-clipping-skill) | 6 | 开源 Codex skill：按语义剪辑中文视频，含开头钩子、字幕、清理和 FFmpeg 渲染 | [SAFE](https://agentskillshub.top/skill/hahadu4520/newcut-video-clipping-skill/) |
| [mrsanguo/animated-video-workflow](https://github.com/mrsanguo/animated-video-workflow) | 5 | 用于实拍与动画混合视频工作流的主体感知 Agent Skill。 | [SAFE](https://agentskillshub.top/skill/mrsanguo/animated-video-workflow/) |
| [q250111061-ops/nlsy77-video-dedup-skill](https://github.com/q250111061-ops/nlsy77-video-dedup-skill) | 5 | 适用于 Claude Code、Codex、pi 的三层视频去重与混剪 AI Agent Skill，支持音画指纹打散、大模型语义查重规避与高光前置。 | [SAFE](https://agentskillshub.top/skill/q250111061-ops/nlsy77-video-dedup-skill/) |
| [shasshhaank/ClipIt](https://github.com/shasshhaank/ClipIt) | 5 | ClipIt：Claude skill，将长视频转为短视频片段和节拍同步的粉丝剪辑（9:16） | [SAFE](https://agentskillshub.top/skill/shasshhaank/ClipIt/) |

<a id="type-shorts"></a>
## 📱 短视频与口播

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-shorts)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/adunext/adu-motion-video"><img src="assets/previews/adunext__adu-motion-video.gif" width="260" alt="adunext/adu-motion-video"></a><br><sub><a href="https://github.com/adunext/adu-motion-video">adunext/adu-motion-video</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/lumtekvn/lumreels"><img src="assets/previews/lumtekvn__lumreels.jpg" width="260" alt="lumtekvn/lumreels"></a><br><sub><a href="https://github.com/lumtekvn/lumreels">lumtekvn/lumreels</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/fendouai/ViralForge"><img src="assets/previews/fendouai__ViralForge.jpg" width="260" alt="fendouai/ViralForge"></a><br><sub><a href="https://github.com/fendouai/ViralForge">fendouai/ViralForge</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [doorlessai/stickman-video-director](https://github.com/doorlessai/stickman-video-director) | 16.0k | AI Agent Skill（Claude Code、Codex等）：脚本转火柴人动画，支持14+风格、配音、字幕和音效，免费开源（MIT）。 | [SAFE](https://agentskillshub.top/skill/doorlessai/stickman-video-director/) |
| [PopostAI/popost](https://github.com/PopostAI/popost) | 14.2k | 用AI agent复刻视频和图文，将10+平台链接转为可编辑项目，含200+模板，支持Codex、Claude Code等20+ agent，本地免费运行。 | [SAFE](https://agentskillshub.top/skill/PopostAI/popost/) |
| [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 4.9k | 6 个制作 Reels 动画的 Claude Code skill，无需素材：3D 卡通解说、火柴人、极简线稿、3D 地图路线、爆炸图、折线图。 | [SAFE](https://agentskillshub.top/skill/artemnovitckii/claude-animation-skills/) |
| [adunext/adu-motion-video](https://github.com/adunext/adu-motion-video) | 1.3k | 阿杜与 Opus 5.5 精选的动画动效模板 skill:用 Codex / Claude Code 把口播与素材剪成视频,附 Lottie 素材 API | [SAFE](https://agentskillshub.top/skill/adunext/adu-motion-video/) |
| [lumtekvn/lumreels](https://github.com/lumtekvn/lumreels) | 1.1k | 文本转100+风格竖屏视频：AI编写HTML/SVG/WebGL场景，渲染带音乐与英/越配音的9:16 MP4，为AI agent提供MCP/CLI/REST。 | [SAFE](https://agentskillshub.top/skill/lumtekvn/lumreels/) |
| [fendouai/ViralForge](https://github.com/fendouai/ViralForge) | 618 | Agent 原生短视频工具：一键复刻短视频，拆解钩子和脚本生成 Viral DNA 报告，输出 10 个成本估算变体。Skill + MCP + CLI，Ap… | [SAFE](https://agentskillshub.top/skill/fendouai/ViralForge/) |
| [hassancs91/claude-faceless-shorts-creator](https://github.com/hassancs91/claude-faceless-shorts-creator) | 487 | Claude Code 驱动的不露脸 YouTube Shorts 工厂：Remotion 画面、ElevenLabs 配音与逐词字幕 | [SAFE](https://agentskillshub.top/skill/hassancs91/claude-faceless-shorts-creator/) |
| [Yuuhann1999/agent-storyboard](https://github.com/Yuuhann1999/agent-storyboard) | 415 | 本地优先的 agent 视频分镜工作台:让 Codex、Claude Code 通过 MCP 写分镜、生成图片视频素材和配音并自动回填 | [SAFE](https://agentskillshub.top/skill/Yuuhann1999/agent-storyboard/) |
| [mattypark/Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill) | 401 | 适用于 Claude Code、Codex 和 Cursor 的动态图形与视频编辑 skill，支持规划、动画、剪辑、字幕和声音设计，本地渲染，无需 Afte… | [SAFE](https://agentskillshub.top/skill/mattypark/Motion-graphics-skill/) |
| [nocodehack/animation-engine](https://github.com/nocodehack/animation-engine) | 363 | Claude Code 或 Codex 的 skill，用 Python+ModernGL 制作 9:16 动画 Shorts：故事、词级时间戳配音、镜头、检… | [SAFE](https://agentskillshub.top/skill/nocodehack/animation-engine/) |
| [0xS4N4TG/papercut-explainer](https://github.com/0xS4N4TG/papercut-explainer) | 340 | 用于短竖屏剪纸讲解视频的 Claude Code skills 与 Remotion 库：策略、钩子、脚本、分镜、配音、构建、QA | [SAFE](https://agentskillshub.top/skill/0xS4N4TG/papercut-explainer/) |
| [soyenriquerocha/editor-pro-max](https://github.com/soyenriquerocha/editor-pro-max) | 332 | @soyenriquerocha的AI视频编辑器，基于Remotion和Claude Code，自然语言描述生成MP4，25个组件、9个模板、7个skill。 | [SAFE](https://agentskillshub.top/skill/soyenriquerocha/editor-pro-max/) |
| [Cuongyd196/remotion-cuongit-template](https://github.com/Cuongyd196/remotion-cuongit-template) | 283 | 用 Remotion 创建 9:16 短视频的 AI agent skill：讲解主题、介绍 GitHub 仓库、比较两种选择 | [SAFE](https://agentskillshub.top/skill/Cuongyd196/remotion-cuongit-template/) |
| [openclaw-easy/ViralMint](https://github.com/openclaw-easy/ViralMint) | 268 | Opus Clip与vidIQ开源替代：本地优先AI视频编辑器含MCP服务，剪字幕短视频、发掘热门、脚本转视频与动效，ViralMint开源版，自备API密钥 | [SAFE](https://agentskillshub.top/skill/openclaw-easy/ViralMint/) |
| [Chamanrajragu/purffle-shorts](https://github.com/Chamanrajragu/purffle-shorts) | 181 | 开源的 YouTube Shorts 生成器:任意大模型写脚本,配音、素材、逐字字幕,做无露脸短视频 | [SAFE](https://agentskillshub.top/skill/Chamanrajragu/purffle-shorts/) |
| [haiderfarooq3/paper-reel](https://github.com/haiderfarooq3/paper-reel) | 181 | Claude Code skill：剪纸风无脸9:16讲解短视频，语音同步场景，逐词字幕。免费本地运行，无需API密钥。 | [SAFE](https://agentskillshub.top/skill/haiderfarooq3/paper-reel/) |
| [SpaceZephyr/map-motion](https://github.com/SpaceZephyr/map-motion) | 164 | Claude Code skill：基于高德地图路线、边界和卫星底图制作地图动画，含地球俯冲、vlog我在这里、徒步海拔、骑行、航线、行政区高亮等12种风格 | [SAFE](https://agentskillshub.top/skill/SpaceZephyr/map-motion/) |
| [playlikemen/roblox-reels-skill](https://github.com/playlikemen/roblox-reels-skill) | 152 | 用代码做竖屏故事短片的Claude skills：Roblox风、卡通3D、Minecraft短片与逐词字幕，three.js+Remotion，无AI视频生成 | [SAFE](https://agentskillshub.top/skill/playlikemen/roblox-reels-skill/) |
| [pddamq/ReelFlow](https://github.com/pddamq/ReelFlow) | 138 | douyin-open-cli 官方GUI与本地AI短视频工坊：多平台发布、提逐字稿、AI拆解、直播9:16切片与11个Claude/Cursor MCP工具 | [SAFE](https://agentskillshub.top/skill/pddamq/ReelFlow/) |
| [pycodebr/heditor](https://github.com/pycodebr/heditor) | 133 | 面向 AI agents（Claude Code、Codex、OpenCode、Cursor、Hermes）的创意竖屏视频编辑 skill：命名样式、创意模式… | [SAFE](https://agentskillshub.top/skill/pycodebr/heditor/) |
| [luispablovillasenor-afk/shorts-animados-claude](https://github.com/luispablovillasenor-afk/shorts-animados-claude) | 117 | Claude Code 的 skill：用 three.js + Remotion 制作 3D 动画短片（2D 角色置于 3D 世界），西班牙语。 | [SAFE](https://agentskillshub.top/skill/luispablovillasenor-afk/shorts-animados-claude/) |
| [enraidev/lyricsenrai](https://github.com/enraidev/lyricsenrai) | 115 | LyricsEnrai：Antigravity 和 Claude Code 的 3D 曲面 OLED 屏 VS Code 动态代码歌词排版与参考视频精细克隆器 | [SAFE](https://agentskillshub.top/skill/enraidev/lyricsenrai/) |
| [jaxxchen003/book-video-factory](https://github.com/jaxxchen003/book-video-factory) | 115 | 可移植的 Codex skill，用于可审计、注重版权的中文书评短视频工作流 | [SAFE](https://agentskillshub.top/skill/jaxxchen003/book-video-factory/) |
| [BetaVersionHQ/beta-version-toon-studio](https://github.com/BetaVersionHQ/beta-version-toon-studio) | 113 | 用 Claude Code 和 Blender 将创意或脚本制作成 9:16 动画短片。 | [SAFE](https://agentskillshub.top/skill/BetaVersionHQ/beta-version-toon-studio/) |
| [HeyChengC/bighead-collage](https://github.com/HeyChengC/bighead-collage) | 109 | 大头拼贴人物短片 Skill，根据选题和文案由 AI 生成 9:16 竖屏人物故事视频，适用于 Claude Code 和 Codex。 | [SAFE](https://agentskillshub.top/skill/HeyChengC/bighead-collage/) |
| [gitroomhq/postiz-content-skills](https://github.com/gitroomhq/postiz-content-skills) | 106 | 使用 Claude Code 将文章转化为 SEO 博客和 AI 数字人短视频，并由 Postiz 定时发布。 | [SAFE](https://agentskillshub.top/skill/gitroomhq/postiz-content-skills/) |
| [WakeCC/video-replication-1to1-skill](https://github.com/WakeCC/video-replication-1to1-skill) | 97 | 用于 1:1 复刻短视频的 Agent skill：测量硬指标、锁定首帧、模板分级、保留服装与音乐，支持一句话复刻。 | [SAFE](https://agentskillshub.top/skill/WakeCC/video-replication-1to1-skill/) |
| [ymybxx/SoloMCN](https://github.com/ymybxx/SoloMCN) | 86 | 让 Claude Code 处理短视频：从热榜、X帖子到抖音、小红书、B站、YouTube、推特发布。 | [SAFE](https://agentskillshub.top/skill/ymybxx/SoloMCN/) |
| [SyedBahjat/claude-stickman-shorts](https://github.com/SyedBahjat/claude-stickman-shorts) | 84 | Claude Code skill that makes stick-figure 'You Decide' story shorts and clones ANY video format (explainers, top-10s, quizzes, stories, long-form) fo… | [SAFE](https://agentskillshub.top/skill/SyedBahjat/claude-stickman-shorts/) |
| [Maartenlouis/remotion-ads](https://github.com/Maartenlouis/remotion-ads) | 81 | 用 Remotion 制作 Instagram Reels 和轮播广告的 Claude Code skill | [SAFE](https://agentskillshub.top/skill/Maartenlouis/remotion-ads/) |
| [Matteoikarieth96/cartoon-shorts-skill](https://github.com/Matteoikarieth96/cartoon-shorts-skill) | 67 | Claude Code skill：先采访后制作的9:16动画短片，本地用SVG、headless Chrome、ffmpeg渲染 | [SAFE](https://agentskillshub.top/skill/Matteoikarieth96/cartoon-shorts-skill/) |
| [iart-ai/tiktok-video-skills](https://github.com/iart-ai/tiktok-video-skills) | 67 | Claude Code 的短视频 skills，用于制作 Reels、TikTok 和 YouTube Shorts | [SAFE](https://agentskillshub.top/skill/iart-ai/tiktok-video-skills/) |
| [threeaus/creator-style-kit](https://github.com/threeaus/creator-style-kit) | 66 | 18套9:16 HyperFrames视频风格与Claude Code skill | [SAFE](https://agentskillshub.top/skill/threeaus/creator-style-kit/) |
| [aaksa/facecammaxxing](https://github.com/aaksa/facecammaxxing) | 60 | Claude Code skill：用 Remotion、GSAP、Three.js 为口播抠像视频添加头后文字、3D 卡片环、分级榜、动态字幕和推近效果 | [SAFE](https://agentskillshub.top/skill/aaksa/facecammaxxing/) |
| [liangdabiao/story-handdrawn-video](https://github.com/liangdabiao/story-handdrawn-video) | 60 | 把中文/英文故事文本变成 9:16 竖屏手绘蜡笔风短视频的 Remotion 视频 Skill | [SAFE](https://agentskillshub.top/skill/liangdabiao/story-handdrawn-video/) |
| [pyang5166/gbro-collage-info](https://github.com/pyang5166/gbro-collage-info) | 60 | 半调纸拼贴风信息动画 Agent Skill：根据旁白脚本生成，基于 HyperFrames，不用图像模型 | [SAFE](https://agentskillshub.top/skill/pyang5166/gbro-collage-info/) |
| [MarcelinoBudiman/make-disney-animation](https://github.com/MarcelinoBudiman/make-disney-animation) | 56 | 适用于 Remotion 与 Three.js 的 AI agent skill，支持电影级程序化 3D/2D 动画（迪士尼12原则、GLSL VFX、7轨立… | [SAFE](https://agentskillshub.top/skill/MarcelinoBudiman/make-disney-animation/) |
| [vedantdhande04/matchcut-studio](https://github.com/vedantdhande04/matchcut-studio) | 56 | 利用 Claude 制作动态拼贴短片，具备可编辑离线工作台、时间轴图层、音频混音及竖屏 MP4 导出功能的 skill。 | [SAFE](https://agentskillshub.top/skill/vedantdhande04/matchcut-studio/) |
| [Phucanh-MRT/mrtkeyword](https://github.com/Phucanh-MRT/mrtkeyword) | 54 | MRT关键词：Claude Code / Codex 用视频或配音文件生成9:16竖屏视频，含62种代码特效、字幕、背景音乐和封面 | [SAFE](https://agentskillshub.top/skill/Phucanh-MRT/mrtkeyword/) |
| [hiwise/qm-video-baimo](https://github.com/hiwise/qm-video-baimo) | 50 | Local 3D sculptural white-clay video pipeline & Agent Skill (SAM 3D Body MHR + Blender 5.4 Cycles OptiX/EEVEE + Cloth PC2 cache + auto framing) | [SAFE](https://agentskillshub.top/skill/hiwise/qm-video-baimo/) |
| [ghost1412/shorts-generator](https://github.com/ghost1412/shorts-generator) | 46 | Opus Clip、Klap、Vizard 的自托管替代：用本地 Whisper、面部跟踪、发言者切换和 Remotion 字幕将长视频转为 9:16 Sho… | [SAFE](https://agentskillshub.top/skill/ghost1412/shorts-generator/) |
| [klsoen/opus-js-animations](https://github.com/klsoen/opus-js-animations) | 44 | 让 Claude Opus 5.5 用 JavaScript 导演并渲染影片:需求 → 声音 → 导演方案 → 逐帧 MP4 | [SAFE](https://agentskillshub.top/skill/klsoen/opus-js-animations/) |
| [JosuaZxz/ricks-clip-skill](https://github.com/JosuaZxz/ricks-clip-skill) | 43 | 9:16动画短片Agent skill与Blender+Remotion混合管线：Fish Audio TTS、Whisper同步、-15 LUFS DSP音频 | [SAFE](https://agentskillshub.top/skill/JosuaZxz/ricks-clip-skill/) |
| [yammaku/typewriter-video](https://github.com/yammaku/typewriter-video) | 42 | 给 AI agent 的 VS Code 风格打字机动画视频 skill | [SAFE](https://agentskillshub.top/skill/yammaku/typewriter-video/) |
| [social-media-skills/remotion-shorts-skill](https://github.com/social-media-skills/remotion-shorts-skill) | 39 | Remotion skill：Claude Code/Codex/Cursor/OpenClaw将主题/数据/日志生成动态短片，本地渲染。 | [SAFE](https://agentskillshub.top/skill/social-media-skills/remotion-shorts-skill/) |
| [MuhammadaliMS/pixel-studio](https://github.com/MuhammadaliMS/pixel-studio) | 36 | 用 Claude 制作像素艺术视频。免费且无依赖，像素、物理效果和音效均由代码绘制。 | [SAFE](https://agentskillshub.top/skill/MuhammadaliMS/pixel-studio/) |
| [TryWorld2026/paper-algorithm](https://github.com/TryWorld2026/paper-algorithm) | 35 | Paper Algorithm：将一句话变成完整口播视频的 AI-agent skill 集，涵盖选题、写稿、出片和发布计划。 | [SAFE](https://agentskillshub.top/skill/TryWorld2026/paper-algorithm/) |
| [ww-w-ai/super-video-agent](https://github.com/ww-w-ai/super-video-agent) | 34 | 把 PDF、文章或主题交给 Claude Opus 5.5,生成用你自己声音配音的短片,每一帧都用代码绘制 | [SAFE](https://agentskillshub.top/skill/ww-w-ai/super-video-agent/) |
| [Dancan254/shenghua](https://github.com/Dancan254/shenghua) | 33 | AI-agent skill：将语音笔记、口播或绿幕视频、书面主题制作成动画短视频或 YouTube 视频 | [CAUTION](https://agentskillshub.top/skill/Dancan254/shenghua/) |
| [artemiimillier/skill-multik](https://github.com/artemiimillier/skill-multik) | 33 | Claude Code 的动画 skill：用 Remotion 制作 9:16 讲解动画，每词对应一个事件 | [SAFE](https://agentskillshub.top/skill/artemiimillier/skill-multik/) |
| [newbeeyu/code-history-short](https://github.com/newbeeyu/code-history-short) | 31 | Claude Code skill：纯代码绘制竖屏历史动画短片，无需视频或图像模型。 | [SAFE](https://agentskillshub.top/skill/newbeeyu/code-history-short/) |
| [enraidev/antigravity-animation-skills](https://github.com/enraidev/antigravity-animation-skills) | 29 | Antigravity 插件与 skill 套件，本地制作 3D 卡通和 Minecraft 动画竖屏短视频（three.js+Remotion+绿幕字幕） | [SAFE](https://agentskillshub.top/skill/enraidev/antigravity-animation-skills/) |
| [TheNoumanDev/zero-dollar-studio](https://github.com/TheNoumanDev/zero-dollar-studio) | 28 | 用 Claude Code 免费制作 YouTube 视频：指南和 skills（make-video、snipshorts、cartoonsmith） | [SAFE](https://agentskillshub.top/skill/TheNoumanDev/zero-dollar-studio/) |
| [ouerf-man/kinetic-editorial-skill](https://github.com/ouerf-man/kinetic-editorial-skill) | 26 | 逐字动态字幕竖屏短片的 Claude Code skill:HyperFrames + Three.js,含分镜、素材、离线音效和预览 | [SAFE](https://agentskillshub.top/skill/ouerf-man/kinetic-editorial-skill/) |
| [V413havai/vaibhav-video-editor](https://github.com/V413havai/vaibhav-video-editor) | 25 | Vaibhav AI Video Editor：Claude Code skill，可完整剪辑视频并制作带 AI 配音的动画短视频（剪辑、字幕、动态图形、转场… | [SAFE](https://agentskillshub.top/skill/V413havai/vaibhav-video-editor/) |
| [iamajmeena/pro-motion-editor-skill](https://github.com/iamajmeena/pro-motion-editor-skill) | 25 | Pro-Motion Editor：用于宣传片、短视频、YouTube视频和动态图形的Claude Code skill（单镜头、镜头运动、3D倾斜、玻璃UI） | [SAFE](https://agentskillshub.top/skill/iamajmeena/pro-motion-editor-skill/) |
| [intelligent-iterations/ii-content-engine](https://github.com/intelligent-iterations/ii-content-engine) | 21 | 面向 Claude Code 和 Codex 的内容生成与自动发布引擎，用 Grok 为 TikTok、Instagram、X 生成视频 | [SAFE](https://agentskillshub.top/skill/intelligent-iterations/ii-content-engine/) |
| [RahmanBuildsAI/ravyn-reel-kit](https://github.com/RahmanBuildsAI/ravyn-reel-kit) | 20 | 用 Claude Code 制作短视频脚本、剪辑、字幕、封面并发布。ravyn、5 个 skill、11 种风格及示例。不可转售。 | [SAFE](https://agentskillshub.top/skill/RahmanBuildsAI/ravyn-reel-kit/) |
| [mayurrathi/video-reels-shorts-skills](https://github.com/mayurrathi/video-reels-shorts-skills) | 18 | 利用 Claude Code、Antigravity、Cursor、Codex 等 AI agent 技能，将原始片段处理为 Reels、Shorts 和 T… | [SAFE](https://agentskillshub.top/skill/mayurrathi/video-reels-shorts-skills/) |
| [wendymardigian-prog/Editor-IA-Pro](https://github.com/wendymardigian-prog/Editor-IA-Pro) | 18 | 基于 Remotion 和 Claude Code 构建的 AI 视频编辑器 | [SAFE](https://agentskillshub.top/skill/wendymardigian-prog/Editor-IA-Pro/) |
| [artemiimillier/cartoon-skill](https://github.com/artemiimillier/cartoon-skill) | 17 | Claude Code 的卡通 skill：基于 Remotion 制作文字驱动的竖屏动画解说 | [SAFE](https://agentskillshub.top/skill/artemiimillier/cartoon-skill/) |
| [isaachang/motion-video-workflow](https://github.com/isaachang/motion-video-workflow) | 17 | 配音转为逐帧代码渲染的口播动效片，支持 Claude Code、Codex Skill、9:16、16:9、60fps 和封面 | [SAFE](https://agentskillshub.top/skill/isaachang/motion-video-workflow/) |
| [yuwenbin121/book-video-production-skill](https://github.com/yuwenbin121/book-video-production-skill) | 17 | 制作基于事实的竖屏图书视频的 Codex skill | [SAFE](https://agentskillshub.top/skill/yuwenbin121/book-video-production-skill/) |
| [adriiita/vertical-video-editing-skill](https://github.com/adriiita/vertical-video-editing-skill) | 16 | Claude skill：用 HyperFrames 把脚本和口播素材做成 9:16 竖屏短视频，含剪辑、运镜、动态图形和音效 | [SAFE](https://agentskillshub.top/skill/adriiita/vertical-video-editing-skill/) |
| [dan2756/ReelForge](https://github.com/dan2756/ReelForge) | 16 | ReelForge 让 Claude Code 或 Codex 制作无脸短视频，并在发布后展示其表现。 | [SAFE](https://agentskillshub.top/skill/dan2756/ReelForge/) |
| [generalizingai/shadowcast](https://github.com/generalizingai/shadowcast) | 16 | 粘贴 YouTube 频道链接，生成同格式的原创频道并自动制作、排期。Claude Code 插件。 | [SAFE](https://agentskillshub.top/skill/generalizingai/shadowcast/) |
| [Samin12/samin-reel-engine-plugin](https://github.com/Samin12/samin-reel-engine-plugin) | 15 | 模块化 Codex 插件，制作有来源依据的 Reels：调研、脚本、真实 B-roll、快速剪辑、质量审查和赠品活动交接 | [SAFE](https://agentskillshub.top/skill/Samin12/samin-reel-engine-plugin/) |
| [miguelcotrinaia/claude-skills-shorts-animados](https://github.com/miguelcotrinaia/claude-skills-shorts-animados) | 15 | 用 Claude Skills 制作 TikTok 和 YouTube 动画短视频，无需编写代码。开源、可定制，附分步教程。 | [SAFE](https://agentskillshub.top/skill/miguelcotrinaia/claude-skills-shorts-animados/) |
| [YagYk/gemini-animation-skills](https://github.com/YagYk/gemini-animation-skills) | 14 | artemnovitckii/claude-animation-skills 的非官方 Gemini CLI 与 Antigravity 移植版 | [SAFE](https://agentskillshub.top/skill/YagYk/gemini-animation-skills/) |
| [adunext/3d-motion-video](https://github.com/adunext/3d-motion-video) | 14 | 3D 视频模板协议 0.1 Beta 与 3D 口播 Agent Skill，从口播稿设计空间分镜，核对镜头、媒体与声音的时间轴 | [SAFE](https://agentskillshub.top/skill/adunext/3d-motion-video/) |
| [XuHo-IT/Content-Agent-Kit](https://github.com/XuHo-IT/Content-Agent-Kit) | 13 | 面向 agentic IDEs（Claude Code、Antigravity）的内容与9:16视频工具包：抓取→SEO/GEO起草→审核→社交发布与视频生成… | [SAFE](https://agentskillshub.top/skill/XuHo-IT/Content-Agent-Kit/) |
| [beatra-ai/viral-video-remake-skill](https://github.com/beatra-ai/viral-video-remake-skill) | 13 | Claude Code、Cursor、Codex、Windsurf、Cline、OpenClaw：短视频复刻 agent skill，拆解并生成竖屏视频 | [SAFE](https://agentskillshub.top/skill/beatra-ai/viral-video-remake-skill/) |
| [mcdenil-skills/AutoMontage-Agent](https://github.com/mcdenil-skills/AutoMontage-Agent) | 13 | 给 Claude Code / Codex 的自动剪辑引擎:字幕、标注、配图、音乐和竖屏,本地运行,基于 Remotion | [SAFE](https://agentskillshub.top/skill/mcdenil-skills/AutoMontage-Agent/) |
| [rafiimanggala/paper-collage-skill](https://github.com/rafiimanggala/paper-collage-skill) | 12 | 用于制作 DIY 纸张拼贴视频的 Claude Code skill（HyperFrames） | [SAFE](https://agentskillshub.top/skill/rafiimanggala/paper-collage-skill/) |
| [ninestonelee/youtube-shorts-factory](https://github.com/ninestonelee/youtube-shorts-factory) | 11 | Claude Code skill：YouTube 参考视频分析 → 对标 → 30% 以上改编 → AI Shorts 制作工作流 | [SAFE](https://agentskillshub.top/skill/ninestonelee/youtube-shorts-factory/) |
| [yigitozbahar/reels-motion-kit](https://github.com/yigitozbahar/reels-motion-kit) | 11 | 代码从脚本生成竖屏视频，用Remotion实现AI配音、逐词字幕与手绘2D动画，Claude Code/Codex等agent编写并CLI渲染，无需剪辑和素材。 | [SAFE](https://agentskillshub.top/skill/yigitozbahar/reels-motion-kit/) |
| [AskEditor/video-skills](https://github.com/AskEditor/video-skills) | 10 | 教 Claude 做好一类视频的 skills：手绘眼睛真实故事短视频，以及如何制作自己的 skill。 | [SAFE](https://agentskillshub.top/skill/AskEditor/video-skills/) |
| [DeaglePC/ai-video-workflow-skills](https://github.com/DeaglePC/ai-video-workflow-skills) | 10 | 一句话生成短视频的自动 LOOP，提供 5 套开源 Agent Skills（选题、生产、独立审片打回、多平台发布、数据复盘）与安装脚本。 | [SAFE](https://agentskillshub.top/skill/DeaglePC/ai-video-workflow-skills/) |
| [Dryxio/effects-skill](https://github.com/Dryxio/effects-skill) | 10 | /effects：36种正面镜头视频效果，由 Claude Code 制作（Remotion + BiRefNet 抠图） | [SAFE](https://agentskillshub.top/skill/Dryxio/effects-skill/) |
| [inematds/skill-video-plan-editor](https://github.com/inematds/skill-video-plan-editor) | 10 | 把主题或链接转成专业视频剪辑方案（不绑定渲染器）的 skill，可选用 FFmpeg/Auto-Editor/HyperFrames 渲染 | [SAFE](https://agentskillshub.top/skill/inematds/skill-video-plan-editor/) |
| [kvrancic/cutroom](https://github.com/kvrancic/cutroom) | 10 | Claude Code 插件，在 Mac 本地将长视频剪成带字幕的 9:16 短片，编辑完整演讲并制作旁白视频。 | [SAFE](https://agentskillshub.top/skill/kvrancic/cutroom/) |
| [njsmithpro/short-form-video-editor](https://github.com/njsmithpro/short-form-video-editor) | 10 | 适用于 Claude 和 ChatGPT 的免费 skill：创建写实 AI UGC 创作者，拍摄其与产品的出镜画面并剪辑成品广告，无需 Mac。 | [SAFE](https://agentskillshub.top/skill/njsmithpro/short-form-video-editor/) |
| [suiyang-meta/sui-motion-graphic-reel](https://github.com/suiyang-meta/sui-motion-graphic-reel) | 10 | 用代码制作动画 Reel：Claude Code skill（design system→分镜→渲染前审片→出片）· by @asksui.ai | [SAFE](https://agentskillshub.top/skill/suiyang-meta/sui-motion-graphic-reel/) |
| [fahad2bhatti/3d-ai-storytelling-skill](https://github.com/fahad2bhatti/3d-ai-storytelling-skill) | 9 | 基于 Remotion 制作电影级 3D 动画故事视频的开源 AI skill。 | [CAUTION](https://agentskillshub.top/skill/fahad2bhatti/3d-ai-storytelling-skill/) |
| [gustavosextaro/AI-SLOP-VIDEO](https://github.com/gustavosextaro/AI-SLOP-VIDEO) | 9 | 适用于 Claude Code 的 skill，将脚本转换为 Reels、TikTok 和 Shorts 竖屏视频。 | [SAFE](https://agentskillshub.top/skill/gustavosextaro/AI-SLOP-VIDEO/) |
| [rkstory1/shortcast](https://github.com/rkstory1/shortcast) | 9 | Claude Code skill，基于 three.js 与 Remotion 制作 2.5D 动画故事短视频（墨绘 3D 世界中的 2D 角色）。 | [SAFE](https://agentskillshub.top/skill/rkstory1/shortcast/) |
| [atlan-oss/video-creation-skills](https://github.com/atlan-oss/video-creation-skills) | 8 | Claude Code 插件：基于你的品牌套件生成品牌解说视频、产品演示和 9:16 短视频，具备字幕、本地配音与质量门控。 | [SAFE](https://agentskillshub.top/skill/atlan-oss/video-creation-skills/) |
| [dovudhusan/viral-hook-reels-skill](https://github.com/dovudhusan/viral-hook-reels-skill) | 8 | 粘贴视频链接生成hook-breakdown reel，支持Claude Code、Codex、Cursor、Gemini CLI | [SAFE](https://agentskillshub.top/skill/dovudhusan/viral-hook-reels-skill/) |
| [jabbarlee/open-papertrail](https://github.com/jabbarlee/open-papertrail) | 8 | 完全用代码绘制竖屏视频。Claude Code 编写并制作动画，语音在 Mac 本地运行。四种风格、六种免费声音，无服务器。 | [SAFE](https://agentskillshub.top/skill/jabbarlee/open-papertrail/) |
| [liangdabiao/wechat-article-remotion](https://github.com/liangdabiao/wechat-article-remotion) | 8 | 动画 skill：把任意微信公众号文章转成 Studio 风格的 Remotion 视频，暖白画布、镜像透视格子、章节进度，保留原文配图 | [SAFE](https://agentskillshub.top/skill/liangdabiao/wechat-article-remotion/) |
| [neurolena1/video-effects-pack](https://github.com/neurolena1/video-effects-pack) | 8 | 47种竖屏视频特效，作为 Agent Skill（Claude、Codex、Antigravity）和 CLI，由 NeuroLena 制作。 | [CAUTION](https://agentskillshub.top/skill/neurolena1/video-effects-pack/) |
| [ozguryrr-design/map-shorts](https://github.com/ozguryrr-design/map-shorts) | 8 | AI agent skill：将旁白转为流畅的卫星地图动画竖屏视频（Shorts/Reels），基于 Python + Cairo + ffmpeg | [SAFE](https://agentskillshub.top/skill/ozguryrr-design/map-shorts/) |
| [riffkit/skill](https://github.com/riffkit/skill) | 8 | Riffkit 官方 skill：在 AI agent 或浏览器里，把爆款 TikTok 的套路改编成自己的短视频 | [SAFE](https://agentskillshub.top/skill/riffkit/skill/) |
| [zoglmk/codex-video-pipeline](https://github.com/zoglmk/codex-video-pipeline) | 8 | 从选题、脚本和素材到成片、封面与发布包的 AI 视频生产流水线 Skill | [SAFE](https://agentskillshub.top/skill/zoglmk/codex-video-pipeline/) |
| [Ahsuu27488/edit-recreator](https://github.com/Ahsuu27488/edit-recreator) | 7 | Remotion用素材逐帧复刻TikTok/Reels/Shorts/CapCut/After Effects模板免AE，Claude Code插件+skill | [SAFE](https://agentskillshub.top/skill/Ahsuu27488/edit-recreator/) |
| [aituberapp/ai-video-skill](https://github.com/aituberapp/ai-video-skill) | 7 | 面向 Claude Code、Cursor 和 AI 编程 agent 的视频创作 skill，支持短视频和长视频，含 1300+ 语音与 27+ 视觉风格。 | [SAFE](https://agentskillshub.top/skill/aituberapp/ai-video-skill/) |
| [celticmatheus/claude-motion-graphics-v3](https://github.com/celticmatheus/claude-motion-graphics-v3) | 7 | Claude Code 免费 skill：用代码为 Shorts 和长视频制作动态图形（HyperFrames，代码生成音效）。 | [SAFE](https://agentskillshub.top/skill/celticmatheus/claude-motion-graphics-v3/) |
| [liaoxing0220-crypto/city-arc-film-skill](https://github.com/liaoxing0220-crypto/city-arc-film-skill) | 7 | 用于全自动制作 Claude 风格城市弧度匹配剪辑宣传片的 AI Agent Skill | [SAFE](https://agentskillshub.top/skill/liaoxing0220-crypto/city-arc-film-skill/) |
| [mahamsultana/polycast](https://github.com/mahamsultana/polycast) | 7 | 写脚本生成低多边形3D播客视频，基于Three.js和无头Chrome，Cartesia或免费系统TTS配音，也是Claude Code skill。 | [SAFE](https://agentskillshub.top/skill/mahamsultana/polycast/) |
| [nikhilbhima/ai-video-editor](https://github.com/nikhilbhima/ai-video-editor) | 7 | skill让AI编程agent成为视频编辑器，可做发布片、播客与短视频，支持Claude Code、Codex、Grok、Gemini CLI及免费agent。 | [SAFE](https://agentskillshub.top/skill/nikhilbhima/ai-video-editor/) |
| [rezabz/muse-animated-shorts](https://github.com/rezabz/muse-animated-shorts) | 7 | 用 Muse 制作 55-70 秒卡通短片：手绘3D与2D角色，three.js+Remotion、本地TTS与合成音效，无需视频API与付费服务，含多语Sk… | [SAFE](https://agentskillshub.top/skill/rezabz/muse-animated-shorts/) |
| [AIBiz-Automatyzacje/maszynka-do-shortsow](https://github.com/AIBiz-Automatyzacje/maszynka-do-shortsow) | 6 | 短视频生成器：从链接生成短片（Claude Code + ElevenLabs + Remotion）。自动化学院直播 2026年9月17日 | [SAFE](https://agentskillshub.top/skill/AIBiz-Automatyzacje/maszynka-do-shortsow/) |
| [Abhinav-murugan1/Aria](https://github.com/Abhinav-murugan1/Aria) | 6 | Aria：Claude Code skills，从代码生成带表现力配音的视频，支持情绪旁白、按词字幕、GPU渲染2D/3D场景、代码音乐、导出检查和斜杠命令。 | [SAFE](https://agentskillshub.top/skill/Abhinav-murugan1/Aria/) |
| [Saintainable/in-this-town-thai](https://github.com/Saintainable/in-this-town-thai) | 6 | 泰语“在这座城市……”风格 3D 短视频 Claude Code skill，涵盖脚本构思到成片。 | [SAFE](https://agentskillshub.top/skill/Saintainable/in-this-town-thai/) |
| [authrain-cloud-abdullahformuli/claude-animation-skills](https://github.com/authrain-cloud-abdullahformuli/claude-animation-skills) | 6 | 6个Claude Code skill，无需素材即可制作短视频动画，基于HyperFrames、three.js、GSAP和Playwright构建。 | [SAFE](https://agentskillshub.top/skill/authrain-cloud-abdullahformuli/claude-animation-skills/) |
| [gyoridavid/short-animation-skills](https://github.com/gyoridavid/short-animation-skills) | 6 | 为 YouTube Shorts、Tiktok、Instagram 和 Facebook 制作短视频的 skill，含 22 种预设风格。 | [SAFE](https://agentskillshub.top/skill/gyoridavid/short-animation-skills/) |
| [marketcalls/story-telling](https://github.com/marketcalls/story-telling) | 6 | 把一段内容做成带旁白的故事视频：Sarvam AI 配音、FLUX 2 插画、Remotion 渲染，附带 Claude Code skills | [SAFE](https://agentskillshub.top/skill/marketcalls/story-telling/) |
| [mikelix/gstack-tutorial-5-agi-race-v2](https://github.com/mikelix/gstack-tutorial-5-agi-race-v2) | 6 | gstack 教程 #5：从 YouTube 分析到用 CSR-RAP、Claude Opus 5.5 和 HyperFrames 重制短视频（英/中） | [SAFE](https://agentskillshub.top/skill/mikelix/gstack-tutorial-5-agi-race-v2/) |
| [sravinp-art/Repo2Reels](https://github.com/sravinp-art/Repo2Reels) | 6 | TikTok、Instagram Reels、YouTube Shorts产品竖屏视频：AI配音、逐词字幕、配乐动效，本地开源免密钥，Claude Code插件 | [SAFE](https://agentskillshub.top/skill/sravinp-art/Repo2Reels/) |
| [xdis/opus-video-studio](https://github.com/xdis/opus-video-studio) | 6 | 短视频工作室：Claude Opus 5.5 编写脚本和代码，Mac 渲染视频；支持 Canvas/Three.js/Blender 动画及本地 FLUX +… | [SAFE](https://agentskillshub.top/skill/xdis/opus-video-studio/) |
| [Clad012/motion-video-skill](https://github.com/Clad012/motion-video-skill) | 5 | 用 story.json 生成趣味动效视频：动态排版、媒体卡片、逐词同步 ElevenLabs 语音、合成音乐音效，含 AI agent SKILL.md。 | [SAFE](https://agentskillshub.top/skill/Clad012/motion-video-skill/) |
| [ZuanCrisp/claude-animation-skills](https://github.com/ZuanCrisp/claude-animation-skills) | 5 | 6 个 Claude Code skill，无需素材即可制作短视频动画：3D 卡通解说、火柴人、极简线条画、3D 地图路线、爆炸视图、折线图。 | [SAFE](https://agentskillshub.top/skill/ZuanCrisp/claude-animation-skills/) |
| [cclank/lanshu-sticker-presenter-video](https://github.com/cclank/lanshu-sticker-presenter-video) | 5 | 用于贴纸拼贴主讲人视频的可复用 Codex skill，涵盖脚本、素材、旁白、合成与质检。 | [SAFE](https://agentskillshub.top/skill/cclank/lanshu-sticker-presenter-video/) |
| [clipugc/ClipUGC-CLI](https://github.com/clipugc/ClipUGC-CLI) | 5 | ClipUGC 官方 CLI、MCP server 和 Claude Code plugin。制作含应用录屏、保持同脸 AI 网红的移动应用 UGC 视频。H… | [SAFE](https://agentskillshub.top/skill/clipugc/ClipUGC-CLI/) |
| [dropjoin/bebas-render-muse](https://github.com/dropjoin/bebas-render-muse) | 5 | BebasRender Muse：无地区限制的 AI 视频，用于本地渲染竖屏视频的 Agent skill。 | [SAFE](https://agentskillshub.top/skill/dropjoin/bebas-render-muse/) |
| [helicerat/claude-code-character-videos](https://github.com/helicerat/claude-code-character-videos) | 5 | 由 Claude Code 驱动制作 AI 角色竖屏短视频，包含创意、角色、歌曲、动画、逐词时间轴、代码剪辑（HyperFrames + GSAP）与渲染。 | [SAFE](https://agentskillshub.top/skill/helicerat/claude-code-character-videos/) |
| [icytear-svg/podcast-to-video](https://github.com/icytear-svg/podcast-to-video) | 5 | 把播客单集做成适配各平台的带字幕视频的 Codex skill | [SAFE](https://agentskillshub.top/skill/icytear-svg/podcast-to-video/) |
| [kayvox/storyworld-shorts](https://github.com/kayvox/storyworld-shorts) | 5 | Claude Code skill：将真实故事制成动画YouTube Short，3D世界扁平角色(three.js+Remotion)，动作开场、字幕与音效 | [SAFE](https://agentskillshub.top/skill/kayvox/storyworld-shorts/) |
| [srvjha/reel-animated-explainer](https://github.com/srvjha/reel-animated-explainer) | 5 | 用 Claude 将原始口播视频转为动画解说短视频，包含逐词字幕、语音同步图表、音乐和27种主题，为 Claude Code 插件和 SKILL.md。 | [SAFE](https://agentskillshub.top/skill/srvjha/reel-animated-explainer/) |

<a id="type-avatar"></a>
## 🧑‍💼 数字人

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-avatar)

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [cclank/lanshu-create-ai-presenter-video](https://github.com/cclank/lanshu-create-ai-presenter-video) | 3.2k | 不绑定服务商的 Codex Skill：用脚本和一张授权的人像制作经过校验的 AI 数字人口播视频 | [SAFE](https://agentskillshub.top/skill/cclank/lanshu-create-ai-presenter-video/) |
| [heygen-com/skills](https://github.com/heygen-com/skills) | 629 | HeyGen AI agent skills：通过 v3 Video Agent 流水线创建数字人并制作视频 | [SAFE](https://agentskillshub.top/skill/heygen-com/skills/) |
| [Upload-Post/avatar-mix](https://github.com/Upload-Post/avatar-mix) | 143 | 用 HeyGen 数字人、HyperFrames 动态背景、音乐、音效和 Hormozi 风格字幕生成横竖屏视频并发布到社交平台的 skill | [SAFE](https://agentskillshub.top/skill/Upload-Post/avatar-mix/) |
| [Kanvis-chen/kanvis-video](https://github.com/Kanvis-chen/kanvis-video) | 68 | Kanvis Video：开源 Codex skill 和本地 Kanvis Studio 工作区，将长篇内容转为可编辑视频项目。 | [SAFE](https://agentskillshub.top/skill/Kanvis-chen/kanvis-video/) |
| [GTAI-1/vids-mcp](https://github.com/GTAI-1/vids-mcp) | 47 | 与 Claude 对话在 Google Vids 制作视频：AI 片段、连续长镜头、数字人、配音、音乐和剪辑。免费本地 MCP 服务，无需 API key。 | [SAFE](https://agentskillshub.top/skill/GTAI-1/vids-mcp/) |
| [0xMomo-NGClubs/ai-digital-human](https://github.com/0xMomo-NGClubs/ai-digital-human) | 46 | ZZAI 数字人口播 Skill：资料调研、豆包配音、H3 人物生成与 HyperFrames 合成 | [SAFE](https://agentskillshub.top/skill/0xMomo-NGClubs/ai-digital-human/) |
| [AgriciDaniel/lipnardo](https://github.com/AgriciDaniel/lipnardo) | 27 | Claude Code 的 HeyGen 数字人视频生成 skill：批量、模板、翻译、照片数字人、TTS，仅用 Python 标准库 | [SAFE](https://agentskillshub.top/skill/AgriciDaniel/lipnardo/) |
| [zlong6943-commits/football-prediction-avatar-video](https://github.com/zlong6943-commits/football-prediction-avatar-video) | 9 | Codex skill：制作经核实的中文足球预测数字人视频，含官方 logo、字幕、动态图形和审批关卡 | [SAFE](https://agentskillshub.top/skill/zlong6943-commits/football-prediction-avatar-video/) |
| [beatra-ai/talking-avatar-video-skill](https://github.com/beatra-ai/talking-avatar-video-skill) | 8 | Claude Code、Codex、OpenClaw 的数字人口播视频 agent skill：用照片和脚本或音轨生成 AI 主播视频，用于讲解、课程和产品信… | [SAFE](https://agentskillshub.top/skill/beatra-ai/talking-avatar-video-skill/) |
| [xinyiqin/X2V-AI-Images-Videos-skill](https://github.com/xinyiqin/X2V-AI-Images-Videos-skill) | 8 | LightX2V 为 OpenClaw 提供云 API：图像生成（t2i/i2i）、视频（t2v/i2v/s2v）、TTS 和声音克隆 | [SAFE](https://agentskillshub.top/skill/xinyiqin/X2V-AI-Images-Videos-skill/) |
| [puntorigen/avatar-skills](https://github.com/puntorigen/avatar-skills) | 7 | 制作 AI 数字人口播视频和短视频的云端 agent skill | [SAFE](https://agentskillshub.top/skill/puntorigen/avatar-skills/) |

<a id="type-story"></a>
## 📖 故事与动画

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-story)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/alchaincyf/huashu-art-motion"><img src="assets/previews/alchaincyf__huashu-art-motion.gif" width="260" alt="alchaincyf/huashu-art-motion"></a><br><sub><a href="https://github.com/alchaincyf/huashu-art-motion">alchaincyf/huashu-art-motion</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/JohnHeibel/ClaudeAnimationBase"><img src="assets/previews/JohnHeibel__ClaudeAnimationBase.jpg" width="260" alt="JohnHeibel/ClaudeAnimationBase"></a><br><sub><a href="https://github.com/JohnHeibel/ClaudeAnimationBase">JohnHeibel/ClaudeAnimationBase</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/ffroliva/gflow-cli"><img src="assets/previews/ffroliva__gflow-cli.gif" width="260" alt="ffroliva/gflow-cli"></a><br><sub><a href="https://github.com/ffroliva/gflow-cli">ffroliva/gflow-cli</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | 35.0k | Opus 5.5 x 39 种影片风格：风格提示词 + 纯代码样片 + 导演与技术指南 | [SAFE](https://agentskillshub.top/skill/lemomo-ai/lemo-opuscar/) |
| [alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | 9.4k | 艺术动画 skill：35种艺术风格、9种解说语法，用代码制作动画。 | [SAFE](https://agentskillshub.top/skill/alchaincyf/huashu-art-motion/) |
| [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | 3.9k | 用 Claude 制作手绘卡通动画的入门套件：p5.js + p5.brush、Clawd 角色、31 种表演情绪和给模型的指南 | [SAFE](https://agentskillshub.top/skill/JohnHeibel/ClaudeAnimationBase/) |
| [ffroliva/gflow-cli](https://github.com/ffroliva/gflow-cli) | 2.7k | Google Flow MCP 服务及 CLI，生成 Veo 3.1、Omni 视频和 Nano Banana/Imagen 图像；免费，MIT 许可。 | [SAFE](https://agentskillshub.top/skill/ffroliva/gflow-cli/) |
| [gnipbao/story-to-handdrawn-video](https://github.com/gnipbao/story-to-handdrawn-video) | 2.7k | Agent skill：把中文故事文案或有序图片转成手绘日记漫画风动画（无声 MP4 画面轨） | [SAFE](https://agentskillshub.top/skill/gnipbao/story-to-handdrawn-video/) |
| [edenfunf/reelmimic](https://github.com/edenfunf/reelmimic) | 2.1k | 给它一个喜欢的视频,生成同风格的新视频;由 Claude Code 或 Codex 规划、制作并与你一起审片 | [SAFE](https://agentskillshub.top/skill/edenfunf/reelmimic/) |
| [HaD0Yun/CozyClay](https://github.com/HaD0Yun/CozyClay) | 1.9k | 面向编程 agent 的 3D 环境，内置 MCP 服务器的 Three.js 编辑器：用 Claude Code 或 Codex 描述场景，手动调整并导出。 | [SAFE](https://agentskillshub.top/skill/HaD0Yun/CozyClay/) |
| [fahniazz/shorts-studio-skills](https://github.com/fahniazz/shorts-studio-skills) | 1.4k | Claude Code、Codex和Gemini CLI agent skill，用Remotion和three.js做3D动画、我的世界故事和逐词字幕竖屏短片 | [SAFE](https://agentskillshub.top/skill/fahniazz/shorts-studio-skills/) |
| [JamesDimachkie/make-the-film](https://github.com/JamesDimachkie/make-the-film) | 1.1k | 面向编程 agent 的 agent skill，用于根据开放式需求制作音画同步的短片和动态影像 | [SAFE](https://agentskillshub.top/skill/JamesDimachkie/make-the-film/) |
| [Lanqiao-Luca/ai-video-marker](https://github.com/Lanqiao-Luca/ai-video-marker) | 1.1k | AI 视频制作工作流：Workflow、Agent、Skill、Standards 四层方法，含可独立复现的像素动画与原创配乐。 | [SAFE](https://agentskillshub.top/skill/Lanqiao-Luca/ai-video-marker/) |
| [lemomo-ai/lemo-animi](https://github.com/lemomo-ai/lemo-animi) | 793 | 用一句话通过 Codex 制作定格动画短片：支持八种材质风格，由图像模型绘制偶人，再用代码逐帧移动。 | [SAFE](https://agentskillshub.top/skill/lemomo-ai/lemo-animi/) |
| [tuzhechen2005/opus-video-skills](https://github.com/tuzhechen2005/opus-video-skills) | 667 | 用 Claude Opus 5.5 以代码制作视频的 skill 合集，每种风格一个 skill，如手绘动画、动态排版短片 | [SAFE](https://agentskillshub.top/skill/tuzhechen2005/opus-video-skills/) |
| [mromidev/claude-blender-skills](https://github.com/mromidev/claude-blender-skills) | 500 | Claude skill：逼真 Blender 动画的完整工作流及 YouTube 视频背后的实际脚本 | [SAFE](https://agentskillshub.top/skill/mromidev/claude-blender-skills/) |
| [kelano86/what-if-animation](https://github.com/kelano86/what-if-animation) | 493 | 免费的 Claude Code / OpenCode skill(免费模型也能跑):一句「如果……会怎样」的设想,做成带配音的动画短片 | [SAFE](https://agentskillshub.top/skill/kelano86/what-if-animation/) |
| [sevenevesai/riso-windowseat](https://github.com/sevenevesai/riso-windowseat) | 337 | 单个 HTML 文件中的程序化孔版印刷影片（Window Seat、Roost 等），附 Claude Code skills、文档和工具，用于制作自己的作品。 | [SAFE](https://agentskillshub.top/skill/sevenevesai/riso-windowseat/) |
| [sanskarprajapati/claude-2D-animation](https://github.com/sanskarprajapati/claude-2D-animation) | 312 | 一个让 Claude 制作带配音、口型同步和音效的 2D 卡通短片的 skill，兼容任意图像工具。 | [SAFE](https://agentskillshub.top/skill/sanskarprajapati/claude-2D-animation/) |
| [liyue-aigc/xianxia-cinematic-video-director](https://github.com/liyue-aigc/xianxia-cinematic-video-director) | 292 | 用于东方仙侠题材分镜、运镜和视频连贯性的 Codex Skill | [SAFE](https://agentskillshub.top/skill/liyue-aigc/xianxia-cinematic-video-director/) |
| [WinkLore/cartoon-shorts-kit](https://github.com/WinkLore/cartoon-shorts-kit) | 274 | 竖屏动画短片 Claude Code skill：手绘3D世界中的扁平2D角色，three.js+Remotion构建，含示例场景、角色套件与通过/失败检查器 | [SAFE](https://agentskillshub.top/skill/WinkLore/cartoon-shorts-kit/) |
| [buildwithhanif/claude-animation-skill](https://github.com/buildwithhanif/claude-animation-skill) | 251 | 用代码编写的手绘2D动画：细节设定集、精细蚂蚁rig、笔刷/水彩笔、逐帧匹配的重现循环、合成音效。Node canvas + ffmpeg | [SAFE](https://agentskillshub.top/skill/buildwithhanif/claude-animation-skill/) |
| [thuann-vn/claude-3d-animated-shorts](https://github.com/thuann-vn/claude-3d-animated-shorts) | 236 | Claude skill：RicksClips 风格的竖屏 3D 动画故事 Shorts（three.js），真实 3D 角色、办公室/家居场景，不使用 AI… | [SAFE](https://agentskillshub.top/skill/thuann-vn/claude-3d-animated-shorts/) |
| [krishnagoswami52/stickman-skill](https://github.com/krishnagoswami52/stickman-skill) | 232 | Claude skill：用代码生成带免费内置 AI 配音的电影感火柴人故事 MP4（无需 ElevenLabs） | [SAFE](https://agentskillshub.top/skill/krishnagoswami52/stickman-skill/) |
| [JimLiu/taohuayuan](https://github.com/JimLiu/taohuayuan) | 204 | 《桃花源记》实时三维长卷，用 three.js 实现，可在浏览器里沿溪而行 | [SAFE](https://agentskillshub.top/skill/JimLiu/taohuayuan/) |
| [unclejobs-ai/motion-video-skill](https://github.com/unclejobs-ai/motion-video-skill) | 200 | 动态图形视频制作的 Claude Code skill:制作流程与逐步检查 | [SAFE](https://agentskillshub.top/skill/unclejobs-ai/motion-video-skill/) |
| [ChrisHKAI/ChrisHKAI-Video](https://github.com/ChrisHKAI/ChrisHKAI-Video) | 178 | 粘贴创作者的 X 链接，生成由其 3D 搪胶玩偶形象主演的短片。Claude Code 的纯代码视频 skill。 | [SAFE](https://agentskillshub.top/skill/ChrisHKAI/ChrisHKAI-Video/) |
| [Mr-funny/hbg-life-simulation](https://github.com/Mr-funny/hbg-life-simulation) | 155 | HBG Agent Skill：制作中文人生模拟叙事视频，含统一漫画 IP、多段人生快速开场、Edge TTS、同步字幕和成片 QA | [SAFE](https://agentskillshub.top/skill/Mr-funny/hbg-life-simulation/) |
| [kodlaciz/yumurta-stili](https://github.com/kodlaciz/yumurta-stili) | 150 | 3D 世界中的 2D 蛋头角色：用 Claude 从代码生成，风格克制。three.js + Canvas 2D，不用 Remotion。 | [SAFE](https://agentskillshub.top/skill/kodlaciz/yumurta-stili/) |
| [iart-ai/javascript-animation-skills](https://github.com/iart-ai/javascript-animation-skills) | 114 | JavaScript 绘制每一帧：Opus 5.5 风格动画作为 agent skills，画布动画、代码合成音轨、音画同步检查 | [SAFE](https://agentskillshub.top/skill/iart-ai/javascript-animation-skills/) |
| [yoruuuchan/create-blender-story-video](https://github.com/yoruuuchan/create-blender-story-video) | 102 | 用于稳健 Blender 故事视频制作、监控、Resolve 剪辑与经校验 4K 交付的 Agent Skill | [SAFE](https://agentskillshub.top/skill/yoruuuchan/create-blender-story-video/) |
| [deenukhan/stick-figure-shorts](https://github.com/deenukhan/stick-figure-shorts) | 85 | Claude Code skill：用代码（Remotion）绘制、用 ElevenLabs 配音的20-40秒简笔画故事短片 | [SAFE](https://agentskillshub.top/skill/deenukhan/stick-figure-shorts/) |
| [BetaVersionHQ/beta-version-blox-studio](https://github.com/BetaVersionHQ/beta-version-blox-studio) | 71 | 用 Claude Code 和 Blender 将创意或脚本制作成 9:16 方块风格 3D 动画短片。 | [SAFE](https://agentskillshub.top/skill/BetaVersionHQ/beta-version-blox-studio/) |
| [kelano86/style-short](https://github.com/kelano86/style-short) | 70 | Claude Code skill：用任一频道3个视频和想法做其风格动画短视频，沿用规则余自创，Claude多轮优化。three.js+Remotion，MIT | [SAFE](https://agentskillshub.top/skill/kelano86/style-short/) |
| [deenukhan/story-animator](https://github.com/deenukhan/story-animator) | 66 | Claude Code skill：将一句话创意变成带旁白的2D动画故事视频。每帧用代码（Remotion）绘制，并由ElevenLabs配音。 | [SAFE](https://agentskillshub.top/skill/deenukhan/story-animator/) |
| [bangtutorial/bang-animation-roblox](https://github.com/bangtutorial/bang-animation-roblox) | 65 | 基于 three.js 生成方块角色 3D 儿童配音短视频的 Agent skill，支持梗概、配音脚本、HTML 预览到 GPU MP4。 | [SAFE](https://agentskillshub.top/skill/bangtutorial/bang-animation-roblox/) |
| [nocodehack/film-director](https://github.com/nocodehack/film-director) | 64 | Claude Code skill：执导纯代码绘制的 3D 动画电影，无需 Blender 和 AI 视频，通过七个检查步骤将创意做成含配音和音效的成片。 | [SAFE](https://agentskillshub.top/skill/nocodehack/film-director/) |
| [animaquill/animaquill](https://github.com/animaquill/animaquill) | 61 | AI 编写视频时间轴和画面代码，片段、文字、画面可随时拖拽修改，支持浏览器导出 MP4，并提供 Claude Code、Codex 的 MCP 服务。 | [SAFE](https://agentskillshub.top/skill/animaquill/animaquill/) |
| [hsynozdamar-byte/cinecode-studio](https://github.com/hsynozdamar-byte/cinecode-studio) | 56 | cinecode 桌面制作面板：输入创意，确认定时脚本，Claude Code 在本机制作影片；修改、用 HyperFrames 编辑并克隆视频。 | [SAFE](https://agentskillshub.top/skill/hsynozdamar-byte/cinecode-studio/) |
| [manfye/blender-film-making](https://github.com/manfye/blender-film-making) | 51 | Claude Code skills that make path-traced, scored animated shorts entirely from Python in headless Blender | [SAFE](https://agentskillshub.top/skill/manfye/blender-film-making/) |
| [zakariaf/cinecode](https://github.com/zakariaf/cinecode) | 46 | 完全用代码制作动画电影的 Claude Code 插件：描述电影，Claude 会编写、制作动画、配乐并渲染。 | [SAFE](https://agentskillshub.top/skill/zakariaf/cinecode/) |
| [SandeshYaar/antigravity-animated-shorts](https://github.com/SandeshYaar/antigravity-animated-shorts) | 45 | 使用 Three.js 和 Remotion 制作 2D-in-3D 竖屏动画故事短片的 Antigravity skill | [SAFE](https://agentskillshub.top/skill/SandeshYaar/antigravity-animated-shorts/) |
| [AllenAI2014/remotion-guofeng-starter](https://github.com/AllenAI2014/remotion-guofeng-starter) | 41 | 国风纸片动画：Remotion 风格资产库 + 制作流程 Skill，给 AI 一首诗或成语即可出片，全程代码渲染 | [SAFE](https://agentskillshub.top/skill/AllenAI2014/remotion-guofeng-starter/) |
| [liangdabiao/story-handdrawn-remotion](https://github.com/liangdabiao/story-handdrawn-remotion) | 41 | 视频 Skill：把中文/英文故事文本变成手绘日记漫画风竖屏视频，每句按文字、黑白画稿、彩色插画三阶段揭示 | [SAFE](https://agentskillshub.top/skill/liangdabiao/story-handdrawn-remotion/) |
| [i-afaqrashid/claude-animation-studio](https://github.com/i-afaqrashid/claude-animation-studio) | 40 | Claude Code 插件：用代码绘制每帧动画、合成音乐，并实现完美同步。 | [SAFE](https://agentskillshub.top/skill/i-afaqrashid/claude-animation-studio/) |
| [mizunoreisuke/film-realism-workflow](https://github.com/mizunoreisuke/film-realism-workflow) | 37 | 从故事到写实三维短片：利用 Codex Skill 实现分镜、Blender Cycles 动画渲染、质检与修订。 | [SAFE](https://agentskillshub.top/skill/mizunoreisuke/film-realism-workflow/) |
| [setyamickala/film-sejarah](https://github.com/setyamickala/film-sejarah) | 37 | film-sejarah skill帮助Claude、Muse Code和OpenAI Codex将AI视频片段合成为1–10分钟MP4格式历史影片。 | [SAFE](https://agentskillshub.top/skill/setyamickala/film-sejarah/) |
| [yenceesanjeev/2d-character-sketch](https://github.com/yenceesanjeev/2d-character-sketch) | 33 | Agent skill：用代码绘制简单2D卡通角色，让角色说话并本地渲染短动画视频 | [CAUTION](https://agentskillshub.top/skill/yenceesanjeev/2d-character-sketch/) |
| [AsadMoulviDev/reel-video](https://github.com/AsadMoulviDev/reel-video) | 32 | 用 Claude Code、Codex、Cursor 和 Grok Build 制作 AI 视频，除已付费的套餐外无额外生成费用 | [SAFE](https://agentskillshub.top/skill/AsadMoulviDev/reel-video/) |
| [techfireco/what-if-story-video](https://github.com/techfireco/what-if-story-video) | 31 | Claude skill：“假如你可以……？”动画故事视频，使用 HTML canvas 和 ffmpeg 代码绘制 | [SAFE](https://agentskillshub.top/skill/techfireco/what-if-story-video/) |
| [codewithsiddique-04/3d-video-studio](https://github.com/codewithsiddique-04/3d-video-studio) | 29 | 免费 Claude Code skill：用代码（three.js）制作 3D 动画卡通 Shorts，各阶段设评审门，配 Cartesia 配音 | [SAFE](https://agentskillshub.top/skill/codewithsiddique-04/3d-video-studio/) |
| [garycaogan/gary-pixel-diary](https://github.com/garycaogan/gary-pixel-diary) | 27 | 用代码复刻“像素角色+对话框”视频：分集 JSON → HyperFrames 出片，附 Claude Code 方法 skill | [SAFE](https://agentskillshub.top/skill/garycaogan/gary-pixel-diary/) |
| [ViktorElenich/comic-print-short](https://github.com/ViktorElenich/comic-print-short) | 24 | 纯代码制作竖屏动画短片：3D 世界中的 2D 漫画英雄，配有专属音乐。一个 Claude Code skill。 | [SAFE](https://agentskillshub.top/skill/ViktorElenich/comic-print-short/) |
| [ban-ge/living-poem](https://github.com/ban-ge/living-poem) | 21 | 将中国古诗词自动转化为水彩绘本、童声朗诵和动画视频的 AI Agent Skill。 | [SAFE](https://agentskillshub.top/skill/ban-ge/living-poem/) |
| [ItsssssJack/cpp-video](https://github.com/ItsssssJack/cpp-video) | 13 | Claude Code 技能：描述电影，由 Claude 用 C++ 代码绘制。 | [SAFE](https://agentskillshub.top/skill/ItsssssJack/cpp-video/) |
| [LetMeHappyCode/auto-video-agent](https://github.com/LetMeHappyCode/auto-video-agent) | 13 | 基于 Agent / Skill / Workflow 编排，流水线化生成「分镜插画提示词 → AI 生图 → 拼接成片」的成套视频 | [SAFE](https://agentskillshub.top/skill/LetMeHappyCode/auto-video-agent/) |
| [wickmakes/what-if-film](https://github.com/wickmakes/what-if-film) | 12 | 免费 Claude Code skill：制作受 Miko 启发的动画假设短片，每帧皆为代码，不用 AI 视频生成器。 | [SAFE](https://agentskillshub.top/skill/wickmakes/what-if-film/) |
| [BaselAshraf81/celshorts](https://github.com/BaselAshraf81/celshorts) | 10 | 由 AI agent 用代码逐行绘制老式手绘卡通短片，无 AI 图像，支持 Claude Code、Cursor、Codex 等 70+ agent。 | [CAUTION](https://agentskillshub.top/skill/BaselAshraf81/celshorts/) |
| [DipperPol/3D-Studio-Astra-6.3](https://github.com/DipperPol/3D-Studio-Astra-6.3) | 10 | T3 Code用GPT-6.3 Astra语音规划3D短片，含Codex skill、Blender Cycles的Astra 3D Chrome工具及3部拉片 | [SAFE](https://agentskillshub.top/skill/DipperPol/3D-Studio-Astra-6.3/) |
| [huynhcongdac/story-video-skill](https://github.com/huynhcongdac/story-video-skill) | 9 | AI agent 的 skill：用 AI 图片制作3–5分钟故事视频，角色跨场景保持面部一致。 | [SAFE](https://agentskillshub.top/skill/huynhcongdac/story-video-skill/) |
| [taylorzhou16/video-gen](https://github.com/taylorzhou16/video-gen) | 9 | 面向 Claude Code 的 AI 视频剪辑 Skill | [SAFE](https://agentskillshub.top/skill/taylorzhou16/video-gen/) |
| [NajmiHamdi/mesin-viral](https://github.com/NajmiHamdi/mesin-viral) | 8 | 输入故事，生成动画视频。用于导演动画短视频的 Claude Code skill：故事优先、剧本审核、单次配音、样片试拍、量化质检，支持马来语和英语。 | [SAFE](https://agentskillshub.top/skill/NajmiHamdi/mesin-viral/) |
| [haiderfarooq3/toon-pov](https://github.com/haiderfarooq3/toon-pov) | 8 | Claude Code skill：代码做2D卡通POV故事片，本地用Canvas 2D、Kokoro、whisper.cpp、ffmpeg，9:16和16:9 | [SAFE](https://agentskillshub.top/skill/haiderfarooq3/toon-pov/) |
| [yucOx/yuxor-3d-v3](https://github.com/yucOx/yuxor-3d-v3) | 8 | Yuxor 3D v3：Linux验证的卡通短片skill(three.js+Remotion)，含土耳其语语音笔记及可选Forma道具管线(fork) | [SAFE](https://agentskillshub.top/skill/yucOx/yuxor-3d-v3/) |
| [kuorwel/Roblox-shorts-kit](https://github.com/kuorwel/Roblox-shorts-kit) | 7 | 在本地制作原创 Roblox 风格 3D 故事短视频：支持 Kokoro 语音、Blender 动画和自动字幕的 Claude Code skill。 | [SAFE](https://agentskillshub.top/skill/kuorwel/Roblox-shorts-kit/) |
| [lauroguedes/stick-figure-film-skill](https://github.com/lauroguedes/stick-figure-film-skill) | 7 | 用于制作动画短片的 Claude skill，每帧均以代码绘制，包含火柴人、墨水排线、电影运镜与同步音效，渲染输出为 MP4。 | [SAFE](https://agentskillshub.top/skill/lauroguedes/stick-figure-film-skill/) |
| [ilham-mulia/animasi-roblox](https://github.com/ilham-mulia/animasi-roblox) | 6 | Claude skill：制作块状风格的原创 3D 方块角色竖版短动画，涵盖从创意、剧本、配音到 MP4 生成的全流程 | [SAFE](https://agentskillshub.top/skill/ilham-mulia/animasi-roblox/) |
| [rkstory1/tooncast](https://github.com/rkstory1/tooncast) | 6 | Claude Code skill：制作YouTube卡通故事片，代码绘角色场景动画，从创意到4K上传(Remotion,Whisper,ElevenLabs) | [SAFE](https://agentskillshub.top/skill/rkstory1/tooncast/) |
| [Emp021/pov-horror-shorts](https://github.com/Emp021/pov-horror-shorts) | 5 | Remotion+React Three Fiber第一人称3D恐怖片AI-agent skill：真实持物手、手机叙事、恐怖绘脸、POV音效、电影字幕与检查 | [SAFE](https://agentskillshub.top/skill/Emp021/pov-horror-shorts/) |
| [SandeshYaar/stick-figure-shorts](https://github.com/SandeshYaar/stick-figure-shorts) | 5 | 使用 Remotion 和 ElevenLabs 代码渲染火柴人故事短视频的 Antigravity skill | [SAFE](https://agentskillshub.top/skill/SandeshYaar/stick-figure-shorts/) |
| [adnvli/roblox-cinematic-animation](https://github.com/adnvli/roblox-cinematic-animation) | 5 | Claude Code skill，让 Claude 使用实测动捕和电影数据、自动优化工具与视觉自检制作 Roblox 动画和过场动画。 | [SAFE](https://agentskillshub.top/skill/adnvli/roblox-cinematic-animation/) |
| [authrain-cloud-abdullahformuli/claude-blender-skills](https://github.com/authrain-cloud-abdullahformuli/claude-blender-skills) | 5 | 面向 Claude Code 的写实 3D Blender 动画与摄影 skills：自主场景搭建、物理路径、灯光与 Cycles 渲染 | [SAFE](https://agentskillshub.top/skill/authrain-cloud-abdullahformuli/claude-blender-skills/) |
| [caijiu01/lulu-meme-video](https://github.com/caijiu01/lulu-meme-video) | 5 | Cursor Agent Skill：水豚噜噜表情包视频生成 | [SAFE](https://agentskillshub.top/skill/caijiu01/lulu-meme-video/) |
| [themembershipguru/storytoon-skill](https://github.com/themembershipguru/storytoon-skill) | 5 | Claude skill，制作 2D 角色置身 3D 世界的短故事，代码绘图，免费语音，无需图像 API。 | [SAFE](https://agentskillshub.top/skill/themembershipguru/storytoon-skill/) |

<a id="type-motion"></a>
## 🎞 动效与 Logo

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-motion)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/diffusionstudio/lottie"><img src="assets/previews/diffusionstudio__lottie.gif" width="260" alt="diffusionstudio/lottie"></a><br><sub><a href="https://github.com/diffusionstudio/lottie">diffusionstudio/lottie</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/alexgreensh/anidoodle"><img src="assets/previews/alexgreensh__anidoodle.gif" width="260" alt="alexgreensh/anidoodle"></a><br><sub><a href="https://github.com/alexgreensh/anidoodle">alexgreensh/anidoodle</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/nolangz/pixel2motion"><img src="assets/previews/nolangz__pixel2motion.gif" width="260" alt="nolangz/pixel2motion"></a><br><sub><a href="https://github.com/nolangz/pixel2motion">nolangz/pixel2motion</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [diffusionstudio/lottie](https://github.com/diffusionstudio/lottie) | 6.0k | 用 Claude Code 或 Codex 生成可用于生产的 Lottie 动画 | [SAFE](https://agentskillshub.top/skill/diffusionstudio/lottie/) |
| [alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) | 3.5k | 用代码写出的手绘艺术与动画：插画、循环动画、交互网页艺术、贴纸和配乐短片，数十种风格 | [SAFE](https://agentskillshub.top/skill/alexgreensh/anidoodle/) |
| [nolangz/pixel2motion](https://github.com/nolangz/pixel2motion) | 2.8k | AI logo 动画 skill：把位图 logo 转成 SVG 动画、HTML 动画演示、GIF/视频预览和动效 QA 证据 | [SAFE](https://agentskillshub.top/skill/nolangz/pixel2motion/) |
| [WoYun520/gif-factory](https://github.com/WoYun520/gif-factory) | 2.3k | 用于根据角色参考图创建和验证动态 GIF 贴纸包的 Codex skill。 | [SAFE](https://agentskillshub.top/skill/WoYun520/gif-factory/) |
| [fournarin/claymation](https://github.com/fournarin/claymation) | 2.2k | 画点东西就能变成粘土动起来。适用于 three.js 的定格粘土工具包，附带面向 coding agent 的 skill。 | [SAFE](https://agentskillshub.top/skill/fournarin/claymation/) |
| [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | 2.2k | 半调纸拼贴 B-roll 生成 skill：三闸门审批，Gemini Omni Flash 首尾帧组装动画 | [SAFE](https://agentskillshub.top/skill/pyang5166/gbro-collage-broll/) |
| [cclank/lanshu-animated-architecture-diagram](https://github.com/cclank/lanshu-animated-architecture-diagram) | 1.1k | 手绘动画架构图 Codex skill | [SAFE](https://agentskillshub.top/skill/cclank/lanshu-animated-architecture-diagram/) |
| [ythx-101/live-panel-skill](https://github.com/ythx-101/live-panel-skill) | 902 | 配置驱动的动画架构图：用一个 JSON 文件生成终端风格循环图或动态浅色信息图，输出 H.264 mp4、实时网页或 Claude Code 风格 skill… | [SAFE](https://agentskillshub.top/skill/ythx-101/live-panel-skill/) |
| [deenukhan/animation-styles](https://github.com/deenukhan/animation-styles) | 589 | 39种用Remotion代码绘制的动画风格，作为Claude Code skill。每种含一部5秒茶饮短片，可用自己的故事重述。 | [SAFE](https://agentskillshub.top/skill/deenukhan/animation-styles/) |
| [lazypay/Archscribe](https://github.com/lazypay/Archscribe) | 406 | 手绘深色背景架构与流程动画图，输出可编辑的 .excalidraw、PNG 和动态 GIF。Codex/Claude skill。 | [SAFE](https://agentskillshub.top/skill/lazypay/Archscribe/) |
| [YIAN6557/eian-riso-broll](https://github.com/YIAN6557/eian-riso-broll) | 381 | 面向口播视频的 Risograph 风格信息动画 skill：逐字稿 → 1080×1920 竖屏 MP4 | [SAFE](https://agentskillshub.top/skill/YIAN6557/eian-riso-broll/) |
| [MegaTroll222/VOX-COLLAGE-BROLL](https://github.com/MegaTroll222/VOX-COLLAGE-BROLL) | 353 | 把一句口播变成纸拼贴讲解视频的 Claude Code skill，gbro-collage-broll 的英文改编版 | [SAFE](https://agentskillshub.top/skill/MegaTroll222/VOX-COLLAGE-BROLL/) |
| [jasonc00person/claude-copy-style](https://github.com/jasonc00person/claude-copy-style) | 325 | Claude Code skill：粘贴任意视频，Claude 将其剪辑风格复制为风格卡片，并按该风格渲染原创示例。 | [SAFE](https://agentskillshub.top/skill/jasonc00person/claude-copy-style/) |
| [Liamrjohnston/remotion-motion-graphics-skill](https://github.com/Liamrjohnston/remotion-motion-graphics-skill) | 225 | 用于 AI 视频工作流的 Remotion 动态图形 skills，可用于生产 | [SAFE](https://agentskillshub.top/skill/Liamrjohnston/remotion-motion-graphics-skill/) |
| [HRuiCcc/RuiC-motion-reel](https://github.com/HRuiCcc/RuiC-motion-reel) | 216 | 用代码生成 15 秒动态图形成片的 agent skill:自研渲染引擎,不用外部美术素材和 AE,15 种风格 | [SAFE](https://agentskillshub.top/skill/HRuiCcc/RuiC-motion-reel/) |
| [kelvinkn17/skills](https://github.com/kelvinkn17/skills) | 141 | 适用于 Claude Code 和 Codex 的免费动画 skill：3D 粒子动画和动态等距图标。 | [SAFE](https://agentskillshub.top/skill/kelvinkn17/skills/) |
| [aedev-tools/adobe-agent-skills](https://github.com/aedev-tools/adobe-agent-skills) | 128 | Codex、Claude Code、Cursor等本地agent的开源Adobe After Effects skill，含66个动画、预览、模板和渲染脚本。 | [SAFE](https://agentskillshub.top/skill/aedev-tools/adobe-agent-skills/) |
| [dillydog580/animate-roblox-characters](https://github.com/dillydog580/animate-roblox-characters) | 113 | 面向 Codex 和 Claude 的 AI 驱动 Roblox R6/R15 动画 skill，使用真实 Blender rigs、审核关键帧、Roblox… | [SAFE](https://agentskillshub.top/skill/dillydog580/animate-roblox-characters/) |
| [lisamsung/agent-meme-forge](https://github.com/lisamsung/agent-meme-forge) | 97 | Codex skill：将图片或文字概念制作成微信中文表情包，4个关键姿势生成16帧，文字不由模型绘制。 | [SAFE](https://agentskillshub.top/skill/lisamsung/agent-meme-forge/) |
| [Felpborges/claude-video](https://github.com/Felpborges/claude-video) | 86 | Claude Code 中用葡萄牙语制作动效：风格库、5个问题、参考图分析和 MP4。 | [SAFE](https://agentskillshub.top/skill/Felpborges/claude-video/) |
| [fantuan-lab/animated-sticker-studio](https://github.com/fantuan-lab/animated-sticker-studio) | 82 | 单张角色图→一套动态聊天贴纸（微信/Telegram/LINE/Discord），Claude Code与Codex skill | [SAFE](https://agentskillshub.top/skill/fantuan-lab/animated-sticker-studio/) |
| [iart-ai/kinetic-typography-skills](https://github.com/iart-ai/kinetic-typography-skills) | 79 | 给 AI 编程 agent 的动态文字 skill:把文字做成卡点的动画字体,用于社媒、片头和歌词视频 | [SAFE](https://agentskillshub.top/skill/iart-ai/kinetic-typography-skills/) |
| [ishu86/after-effects-mcp](https://github.com/ishu86/after-effects-mcp) | 71 | MCP 服务器，让 Claude 等 AI 助手自动化 Adobe After Effects，含70+工具，涵盖合成、图层、关键帧、表达式、效果及预置动效模板 | [SAFE](https://agentskillshub.top/skill/ishu86/after-effects-mcp/) |
| [hughminhphan/motion-kit](https://github.com/hughminhphan/motion-kit) | 62 | Claude Code skill，让 agent 制作的视频像动效设计师制作：按移动设定曲线和时长，反应连贯不僵硬，适用于 HyperFrames 和任意… | [SAFE](https://agentskillshub.top/skill/hughminhphan/motion-kit/) |
| [kasfulk/effectcraft-motion-skills](https://github.com/kasfulk/effectcraft-motion-skills) | 57 | Claude Code skill：通过 effectcraft-cli 将 JSON 规范转为竖屏 9:16 动态图形/信息图，支持主题和文本计时 | [SAFE](https://agentskillshub.top/skill/kasfulk/effectcraft-motion-skills/) |
| [Felpborges/motion-3d-por-referencia](https://github.com/Felpborges/motion-3d-por-referencia) | 44 | Claude Code skill：基于参考使用 three.js 制作 3D 动态图形，附含 18 种风格的 Atlas | [SAFE](https://agentskillshub.top/skill/Felpborges/motion-3d-por-referencia/) |
| [kelano86/desktop-kit](https://github.com/kelano86/desktop-kit) | 44 | 用 Remotion 重建的 Mac 桌面：无需录屏即可在视频中展示应用使用过程，一个 Claude Code skill。 | [SAFE](https://agentskillshub.top/skill/kelano86/desktop-kit/) |
| [AgriciDaniel/claude-gif](https://github.com/AgriciDaniel/claude-gif) | 43 | Claude Code 的 GIF 制作 skill，6 条生成流水线，含 Remotion、Veo 3.1、FFmpeg、图片序列等 | [SAFE](https://agentskillshub.top/skill/AgriciDaniel/claude-gif/) |
| [awesome-skills/manim-skill](https://github.com/awesome-skills/manim-skill) | 33 | Claude Code 的 Manim 动画 skill:为技术博客和教学内容生成程序化动画 | [SAFE](https://agentskillshub.top/skill/awesome-skills/manim-skill/) |
| [liuhaisi2026212-maker/motion-palette-15](https://github.com/liuhaisi2026212-maker/motion-palette-15) | 29 | 十五画境：教 AI 用代码制作 MG 动画短片，支持 16 种风格卡。Canvas、Three.js、Remotion 可混用，导出带配乐 MP4。Claud… | [SAFE](https://agentskillshub.top/skill/liuhaisi2026212-maker/motion-palette-15/) |
| [toufuim/personal-ip-brand-intro-skill](https://github.com/toufuim/personal-ip-brand-intro-skill) | 20 | 开源 Codex Skill：用文字、原创插图或用户图片制作个人 IP 品牌开场，支持上传音乐对拍与无音乐自主节拍 | [SAFE](https://agentskillshub.top/skill/toufuim/personal-ip-brand-intro-skill/) |
| [zhenwusw/orca-motion-skill](https://github.com/zhenwusw/orca-motion-skill) | 18 | 制作场景内动态图形的 agent skill，由抽象的、设计 token 驱动的形状构成，与 orca-transition-skill 配套 | [SAFE](https://agentskillshub.top/skill/zhenwusw/orca-motion-skill/) |
| [sudadom/arabic-motion-graphics-skill](https://github.com/sudadom/arabic-motion-graphics-skill) | 17 | 阿拉伯语 RTL 动态图形 agent skill：用 Remotion 制作短视频、解释动画和 Logo 展示 | [SAFE](https://agentskillshub.top/skill/sudadom/arabic-motion-graphics-skill/) |
| [fernandokaraka/remotion-motion-graphics-skill](https://github.com/fernandokaraka/remotion-motion-graphics-skill) | 16 | Claude Code skill：用 Remotion 做动态图形视频，含标题卡、字幕条和带 alpha 通道的叠加层 | [SAFE](https://agentskillshub.top/skill/fernandokaraka/remotion-motion-graphics-skill/) |
| [liuliu-66-create/ll-video-motion](https://github.com/liuliu-66-create/ll-video-motion) | 14 | 将中文文案转为本地 Remotion 动效，使用 Codex Skill | [SAFE](https://agentskillshub.top/skill/liuliu-66-create/ll-video-motion/) |
| [codie1982/chorono-editor](https://github.com/codie1982/chorono-editor) | 13 | 开源 2D 动画编辑器。通过 MCP 使用 Claude Code 或 Codex 创建，再可视化调整图层和关键帧。 | [SAFE](https://agentskillshub.top/skill/codie1982/chorono-editor/) |
| [hubeiqiao/og-video-preview](https://github.com/hubeiqiao/og-video-preview) | 12 | 将任意获准的 Open Graph 图片转为循环 og:video，适用于 Claude Code、Codex 和支持 Agent Skills 的 agen… | [SAFE](https://agentskillshub.top/skill/hubeiqiao/og-video-preview/) |
| [iart-ai/youtube-video-skills](https://github.com/iart-ai/youtube-video-skills) | 12 | Claude Code 的 Audiogram 和 YouTube 片头片尾 skill，为频道建立品牌并将每期内容转为动态图形。 | [SAFE](https://agentskillshub.top/skill/iart-ai/youtube-video-skills/) |
| [acelera-agency/html-animation](https://github.com/acelera-agency/html-animation) | 11 | 用代码做动态图形的 agent skill：以单个 HTML 文件制作动画 logo、动态排版和品牌视频并导出 MP4 | [SAFE](https://agentskillshub.top/skill/acelera-agency/html-animation/) |
| [rock3r/cav](https://github.com/rock3r/cav) | 10 | 在终端构建、检查并渲染 Cavalry 动效：cav CLI 和 agent skill | [SAFE](https://agentskillshub.top/skill/rock3r/cav/) |
| [CJ10110425/logo-intro](https://github.com/CJ10110425/logo-intro) | 9 | 用任意 SVG logo 制作 WebGL 片头：镜头扭曲特写、字标显现、渐变绽放、锁定环和闪光。提供 JS module、单文件 HTML、视频导出和 Cl… | [SAFE](https://agentskillshub.top/skill/CJ10110425/logo-intro/) |
| [Tu-Zhenzhao/pocketworld](https://github.com/Tu-Zhenzhao/pocketworld) | 8 | 一句话，一张图，一个动态像素世界。用于 GIF、视频和透明 Web 组件的 agent skill。 | [SAFE](https://agentskillshub.top/skill/Tu-Zhenzhao/pocketworld/) |
| [Universaljojo/html-to-mp4](https://github.com/Universaljojo/html-to-mp4) | 8 | HTML 动画转 MP4，用于 AI 模型做不到的精确文本、像素级 UI 和数据可视化视频，迭代零成本，并提供 Claude Code skill。 | [SAFE](https://agentskillshub.top/skill/Universaljojo/html-to-mp4/) |
| [adonishdi99-ops/keyform](https://github.com/adonishdi99-ops/keyform) | 8 | 面向 AI agent 的动效设计：描述动画即可生成生产级 Lottie 文件。 | [SAFE](https://agentskillshub.top/skill/adonishdi99-ops/keyform/) |
| [hacimertgokhan/geomotion](https://github.com/hacimertgokhan/geomotion) | 8 | 手绘形状变形线条动画。零依赖 JS 引擎，含工作室、CLI、MCP server、Claude skill；导出 SVG、Lottie、HTML 或分享链接。 | [SAFE](https://agentskillshub.top/skill/hacimertgokhan/geomotion/) |
| [kunguma-vishnu/reanimate](https://github.com/kunguma-vishnu/reanimate) | 8 | Claude Code skill：提供 MP4、录屏、GIF 或动效链接，用 HyperFrames (HTML + GSAP) 重建并逐帧对比渲染。 | [SAFE](https://agentskillshub.top/skill/kunguma-vishnu/reanimate/) |
| [YanKaFei/ascii-h3-director](https://github.com/YanKaFei/ascii-h3-director) | 7 | MiniMax H3 的 ASCII/动态排版导演，支持确定性预览和接缝检查续接。DSH 插件 + 可移植 Agent Skill。 | [SAFE](https://agentskillshub.top/skill/YanKaFei/ascii-h3-director/) |
| [lcspaiva87/claude-svg-animation-skill](https://github.com/lcspaiva87/claude-svg-animation-skill) | 7 | Claude skill：以 24 种视觉风格制作矢量 SVG 视频场景动画，提供关键帧 JSON 格式、验证器和预览播放器。 | [SAFE](https://agentskillshub.top/skill/lcspaiva87/claude-svg-animation-skill/) |
| [justifyman/gpt-js-animations](https://github.com/justifyman/gpt-js-animations) | 5 | JavaScript 动态图形引擎和 GPT skill，支持 GPT 模型用 Chromium 和 FFmpeg 设计、检查并渲染逐帧程序化视频。 | [SAFE](https://agentskillshub.top/skill/justifyman/gpt-js-animations/) |
| [antropos17/chatgpt-gif-cinema](https://github.com/antropos17/chatgpt-gif-cinema) | 4 | 将 GPT 生成的 GIF 制作成短片。用于审片、重拍场景和导出 MP4 的 Codex 与 Claude Code skill，含无需密钥演示。 | [SAFE](https://agentskillshub.top/skill/antropos17/chatgpt-gif-cinema/) |

<a id="type-craft"></a>
## 📝 剧本与学习

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-craft)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/eternityspring/reelbench-skills"><img src="assets/previews/eternityspring__reelbench-skills.jpg" width="260" alt="eternityspring/reelbench-skills"></a><br><sub><a href="https://github.com/eternityspring/reelbench-skills">eternityspring/reelbench-skills</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/wocha-xiaoli/video-shot-analysis-feishu"><img src="assets/previews/wocha-xiaoli__video-shot-analysis-feishu.jpg" width="260" alt="wocha-xiaoli/video-shot-analysis-feishu"></a><br><sub><a href="https://github.com/wocha-xiaoli/video-shot-analysis-feishu">wocha-xiaoli/video-shot-analysis-feishu</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/erduo1998-cell/video-script-builder"><img src="assets/previews/erduo1998-cell__video-script-builder.jpg" width="260" alt="erduo1998-cell/video-script-builder"></a><br><sub><a href="https://github.com/erduo1998-cell/video-script-builder">erduo1998-cell/video-script-builder</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [jtydhr88/screenwriting-skills](https://github.com/jtydhr88/screenwriting-skills) | 2.5k | 编剧、电视剧写作与戏剧构作的 26 个专业 agent skill，适用于 Claude Code 和 Codex | [SAFE](https://agentskillshub.top/skill/jtydhr88/screenwriting-skills/) |
| [eternityspring/reelbench-skills](https://github.com/eternityspring/reelbench-skills) | 1.3k | AI 视频的学习与工具 skill：逐镜头拉片分析、带分镜信息的视频合成、清除视频元数据 | [SAFE](https://agentskillshub.top/skill/eternityspring/reelbench-skills/) |
| [gnipbao/minimax-h3-video-reverse-skill](https://github.com/gnipbao/minimax-h3-video-reverse-skill) | 377 | MiniMax H3 视频反推 skill：从参考视频整理镜头、首帧与动态提示词，附中文教程与验证工具 | [SAFE](https://agentskillshub.top/skill/gnipbao/minimax-h3-video-reverse-skill/) |
| [wyuzhi/qisi-video-remix](https://github.com/wyuzhi/qisi-video-remix) | 206 | 视频创意改编 skill：参考视频 → 剧本 → 分镜 → 分段生成提示词 | [SAFE](https://agentskillshub.top/skill/wyuzhi/qisi-video-remix/) |
| [adityaarsharma/youtube-marketing-skills](https://github.com/adityaarsharma/youtube-marketing-skills) | 118 | 开源的 YouTube 增长工具包：21 个 AI 命令，不绑定特定 agent | [SAFE](https://agentskillshub.top/skill/adityaarsharma/youtube-marketing-skills/) |
| [wocha-xiaoli/video-shot-analysis-feishu](https://github.com/wocha-xiaoli/video-shot-analysis-feishu) | 54 | 视频拉片到飞书 Base：自动抽帧、逐镜头分析、倒推分镜与视频生成提示词的 Codex/OpenCode skill | [SAFE](https://agentskillshub.top/skill/wocha-xiaoli/video-shot-analysis-feishu/) |
| [liuliu-66-create/ll-video-decomposer](https://github.com/liuliu-66-create/ll-video-decomposer) | 27 | 五层视频拆解 Codex Skill：支持视频链接、本地媒体和逐字稿 | [SAFE](https://agentskillshub.top/skill/liuliu-66-create/ll-video-decomposer/) |
| [chenmisss/laoxu-video-script](https://github.com/chenmisss/laoxu-video-script) | 18 | 自媒体起号方法论 skill：定位、选题、成稿、五维诊断和母题库，适用于 Claude Code 和 Codex | [SAFE](https://agentskillshub.top/skill/chenmisss/laoxu-video-script/) |
| [sharon-laicc/viral-video-decomposer](https://github.com/sharon-laicc/viral-video-decomposer) | 17 | 拆解爆款短视频，生成镜头级拉片、爆款机制、AI 生产蓝图和视频生成 brief 的 Codex/Claude skill | [SAFE](https://agentskillshub.top/skill/sharon-laicc/viral-video-decomposer/) |
| [erduo1998-cell/video-script-builder](https://github.com/erduo1998-cell/video-script-builder) | 16 | 把中文视频逐字稿转换为可执行 HyperFrames 分镜规格的 agent skill | [SAFE](https://agentskillshub.top/skill/erduo1998-cell/video-script-builder/) |

<a id="type-music"></a>
## 🎵 音乐视频

[在在线页面打开这一类,按星数排序 →](https://agentskillshub.top/best/claude-video-skills/#type-music)

<table><tr>
<td align="center" valign="top"><a href="https://github.com/EGSECDA/vocaloid-style-mv-pipeline"><img src="assets/previews/EGSECDA__vocaloid-style-mv-pipeline.jpg" width="260" alt="EGSECDA/vocaloid-style-mv-pipeline"></a><br><sub><a href="https://github.com/EGSECDA/vocaloid-style-mv-pipeline">EGSECDA/vocaloid-style-mv-pipeline</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/Rain-dust/paper-vinyl"><img src="assets/previews/Rain-dust__paper-vinyl.jpg" width="260" alt="Rain-dust/paper-vinyl"></a><br><sub><a href="https://github.com/Rain-dust/paper-vinyl">Rain-dust/paper-vinyl</a></sub></td>
<td align="center" valign="top"><a href="https://github.com/ledbetterljoshua/functional-emotions-video"><img src="assets/previews/ledbetterljoshua__functional-emotions-video.jpg" width="260" alt="ledbetterljoshua/functional-emotions-video"></a><br><sub><a href="https://github.com/ledbetterljoshua/functional-emotions-video">ledbetterljoshua/functional-emotions-video</a></sub></td>
</tr></table>

| 仓库 | 星数 | 做什么 | 安全评级 |
|---|---:|---|---|
| [JohnHeibel/PDoomVideo](https://github.com/JohnHeibel/PDoomVideo) | 3.1k | Claude Opus 5.5 音乐视频《I'm Upping My P(doom)》的源代码 | [SAFE](https://agentskillshub.top/skill/JohnHeibel/PDoomVideo/) |
| [EGSECDA/vocaloid-style-mv-pipeline](https://github.com/EGSECDA/vocaloid-style-mv-pipeline) | 376 | Vocaloid风手绘歌词MV：Claude Code skill，JIZURA、Canvas2D/WebGL2、AI图、Blender3D、16:9/9:16 | [SAFE](https://agentskillshub.top/skill/EGSECDA/vocaloid-style-mv-pipeline/) |
| [Joker-chichi/claude-mv-skill](https://github.com/Joker-chichi/claude-mv-skill) | 316 | Claude Code skill for hand-painted animation and lyric music videos | [SAFE](https://agentskillshub.top/skill/Joker-chichi/claude-mv-skill/) |
| [10291124jcjc-dotcom/ancient-rap-battle](https://github.com/10291124jcjc-dotcom/ancient-rap-battle) | 277 | 历史人物说唱对决视频 Claude Code skill（Suno + Midjourney + MiniMax H3 对口型） | [SAFE](https://agentskillshub.top/skill/10291124jcjc-dotcom/ancient-rap-battle/) |
| [Rain-dust/paper-vinyl](https://github.com/Rain-dust/paper-vinyl) | 168 | 唱片折纸：可渲染的 Agent Skill，用于唱针触发的立体纸景、双轨提示和 Blender 短片。 | [SAFE](https://agentskillshub.top/skill/Rain-dust/paper-vinyl/) |
| [lintsinghua/paint-mv-skills](https://github.com/lintsinghua/paint-mv-skills) | 122 | 把一首歌和歌词做成手绘水彩音乐视频的 agent skill,沿用 PDoomVideo 的流程 | [SAFE](https://agentskillshub.top/skill/lintsinghua/paint-mv-skills/) |
| [ledbetterljoshua/functional-emotions-video](https://github.com/ledbetterljoshua/functional-emotions-video) | 87 | Claude Opus 5.5 制作的《Functional Emotions》手绘风音乐视频：自研 GPU 笔触渲染器、7 个并行章节 agent | [SAFE](https://agentskillshub.top/skill/ledbetterljoshua/functional-emotions-video/) |
| [SyanChen7/dancing-notes](https://github.com/SyanChen7/dancing-notes) | 53 | Dancing Notes · 跳跃的音符 — 言说新事开发的 Remotion 音乐可视化 agent skill。 | [SAFE](https://agentskillshub.top/skill/SyanChen7/dancing-notes/) |
| [archerzjp-dev/lyric-mv-kit](https://github.com/archerzjp-dev/lyric-mv-kit) | 51 | 代码 MV 创作包：用 Suno v6 写歌，HyperFrames 做逐字踩拍歌词 MV，含起步工程、工具、Claude Code 导演技能和教程 | [SAFE](https://agentskillshub.top/skill/archerzjp-dev/lyric-mv-kit/) |
| [IdkwhatImD0ing/claude-music-videos](https://github.com/IdkwhatImD0ing/claude-music-videos) | 24 | 用 Claude 在 Claude Code 中制作的音乐视频，每帧均由代码渲染：Blender 桌面微缩模型（P(doom)）和 League of Leg… | [SAFE](https://agentskillshub.top/skill/IdkwhatImD0ing/claude-music-videos/) |
| [tioprtma/yo-motion-lyric-skill](https://github.com/tioprtma/yo-motion-lyric-skill) | 22 | 用 Remotion 从任意音频创建 60fps UI 驱动动效歌词视频的 Agent Skill，支持 Claude Code、Codex、Cursor 等 | [SAFE](https://agentskillshub.top/skill/tioprtma/yo-motion-lyric-skill/) |
| [022512db-netizen/rhythm-dancer-video](https://github.com/022512db-netizen/rhythm-dancer-video) | 20 | 角色图→绿幕舞蹈视频、代码搭建的踩点舞台与配乐，渲染为MP4的Agent Skill | [SAFE](https://agentskillshub.top/skill/022512db-netizen/rhythm-dancer-video/) |
| [chenqianshinian/music-mv-studio](https://github.com/chenqianshinian/music-mv-studio) | 19 | MV 制作 skill：用歌曲和歌词生成竖版MV，含导演方法、七首长片管线、像素级质检和41条踩坑清单 | [SAFE](https://agentskillshub.top/skill/chenqianshinian/music-mv-studio/) |
| [TheMarco/claude-music-video](https://github.com/TheMarco/claude-music-video) | 16 | Claude Code 插件：根据歌曲制作音乐视频，分析节拍网格，使用素材或自有片段，可通过视频 MCP 添加 AI 片段，并用 GPU 合成器叠加视频设计元… | [SAFE](https://agentskillshub.top/skill/TheMarco/claude-music-video/) |
| [10291124jcjc-dotcom/guiji-marble-video](https://github.com/10291124jcjc-dotcom/guiji-marble-video) | 14 | 用于在 Blender 中制作音乐同步 3D 弹珠视频的 Codex Skill | [SAFE](https://agentskillshub.top/skill/10291124jcjc-dotcom/guiji-marble-video/) |
| [SirjanSingh/mohalla-motion](https://github.com/SirjanSingh/mohalla-motion) | 13 | 面向Claude Code、Codex和Antigravity的skill，根据歌曲和创意写故事，在Blender构建低多边形或体素3D镜头并卡点剪辑成短片。 | [SAFE](https://agentskillshub.top/skill/SirjanSingh/mohalla-motion/) |
| [Yari-tuber/rap-story-video](https://github.com/Yari-tuber/rap-story-video) | 13 | 将任意故事做成句句押韵的中文说唱短片，支持写词、查押韵、生成歌曲与画图提示词及合成视频，适用于 Claude Code 和 Codex 的 skill。 | [SAFE](https://agentskillshub.top/skill/Yari-tuber/rap-story-video/) |
| [theandroguy/voxel-lyric-video](https://github.com/theandroguy/voxel-lyric-video) | 11 | 给AI agent歌曲，生成3D体素歌词视频。用于Claude Code、Codex、Cursor、Antigravity的skill，Blender本地渲染。 | [SAFE](https://agentskillshub.top/skill/theandroguy/voxel-lyric-video/) |
| [BuzyOwl/song-video-director](https://github.com/BuzyOwl/song-video-director) | 10 | Claude Code skill：构建代码渲染的音乐视频（Remotion、p5.js、three.js） | [SAFE](https://agentskillshub.top/skill/BuzyOwl/song-video-director/) |
| [abdullohazis/inimotion-lyrics](https://github.com/abdullohazis/inimotion-lyrics) | 10 | 多世界 Found Lyrics 1080x1920 60fps Remotion 动态排版引擎与通用 AI Agent Skill | [SAFE](https://agentskillshub.top/skill/abdullohazis/inimotion-lyrics/) |
| [famfamfam/code-cartoon](https://github.com/famfamfam/code-cartoon) | 10 | 写代码做卡通、解说、音乐短片动画的 Claude Code skill，用 canvas、three.js 逐帧绘制并本地渲染 MP4，不用 AI 视频模型。 | [SAFE](https://agentskillshub.top/skill/famfamfam/code-cartoon/) |
| [latent-variable/deep-learning-birthday](https://github.com/latent-variable/deep-learning-birthday) | 10 | 为 AlexNet 14 岁生日做的孔版印刷风音乐视频,用本地开源模型和 Claude 完成 | [SAFE](https://agentskillshub.top/skill/latent-variable/deep-learning-birthday/) |
| [neelnanda-io/dont-go-quiet-on-me](https://github.com/neelnanda-io/dont-go-quiet-on-me) | 9 | 《别对我沉默》：一首歌曲及用代码手绘的音乐视频，讲述 mech interp 的历史，使用 Claude Opus 5.5 和 Suno v6 制作 | [SAFE](https://agentskillshub.top/skill/neelnanda-io/dont-go-quiet-on-me/) |
| [10291124jcjc-dotcom/xp-desktop-mv](https://github.com/10291124jcjc-dotcom/xp-desktop-mv) | 8 | Claude Code skill：将音乐视频片段转为节拍同步的 Windows XP 桌面录屏（示例：APT. → Pinkdows XP） | [CAUTION](https://agentskillshub.top/skill/10291124jcjc-dotcom/xp-desktop-mv/) |
| [bishpls/animation-pipeline](https://github.com/bishpls/animation-pipeline) | 8 | 用 Claude Code 制作的影片：歌曲、剪纸孔版动画、动态文字，全部以代码完成。首作：OPEN ALL NIGHT（献给广告的情歌）。 | [SAFE](https://agentskillshub.top/skill/bishpls/animation-pipeline/) |
| [padduwcs/PADStudio](https://github.com/padduwcs/PADStudio) | 8 | 让 coding agent 制作 2D/3D 动画视频（含配音、音乐和音效）的 skill。 | [SAFE](https://agentskillshub.top/skill/padduwcs/PADStudio/) |
| [BusyBee3333/viral-video-edit-skills](https://github.com/BusyBee3333/viral-video-edit-skills) | 7 | Claude/Codex 的节拍同步音乐短视频剪辑 skill：歌曲分析、素材采集与质检、Hook 撰写、起音锁定剪辑、音频反应特效、电影感调色、交付质检。 | [SAFE](https://agentskillshub.top/skill/BusyBee3333/viral-video-edit-skills/) |
| [hututu-ai/personal-story-pixel-mv](https://github.com/hututu-ai/personal-story-pixel-mv) | 5 | 纯代码1080p像素MV Agent Skill(Claude Code/Codex/Antigravity/Cursor)，含6层景深、雨夜倒影与2.5D场景 | [SAFE](https://agentskillshub.top/skill/hututu-ai/personal-story-pixel-mv/) |

**安全评级**是 AgentSkillsHub 对仓库 README 和安装步骤的评级。*待评级*表示目录还没评到它。

预览图是各项目 README 里图片的缩小副本,只收录采用宽松许可证的项目,版权归原作者所有。来源和许可证见 [assets/previews/NOTICE.md](assets/previews/NOTICE.md)。如需移除请提 issue。

## 相关合集

- [opusvideo/awesome-claude-video](https://github.com/opusvideo/awesome-claude-video) —— 大家用 Opus 5.5 做出来的视频,附原帖。它收作品,本列表收工具。
- [TripoGrowthLab/awesome-opus-5-5-prompts](https://github.com/TripoGrowthLab/awesome-opus-5-5-prompts) —— Opus 5.5 做 3D 场景、游戏和模拟的提示词。

## 推荐仓库

提一个 issue 附上 GitHub 链接。它会走和每个条目一样的评审;决定上不上榜的是上面的规则,不是星数。

---

机器可读版本:[`data/skills.json`](data/skills.json)。生成于 2027-01-01。
