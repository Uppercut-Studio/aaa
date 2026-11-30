[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Português (Brasil)](README.pt-BR.md)

# @@@

**从上次停下的地方继续。**

**Uppercut Studio** 开发的一款多语言技能，帮助你回到被打断的任务。输入 `@@@`，找回当前上下文，完成一个有用的下一步。

[下载最新版本](https://github.com/Uppercut-Studio/aaa/releases/latest) · [安装截图（英文）](docs/INSTALL.md) · [版本更新（英文）](CHANGELOG.md)

## 把 @@@ 带给你的 AI

将此链接粘贴到助手中：

```text
https://github.com/Uppercut-Studio/aaa
```

也可以明确说明你的需求：

```text
请帮我使用 https://github.com/Uppercut-Studio/aaa 中的 @@@。阅读 AI_START.md，帮助我在当前对话中试用，或在这个应用中安装。
```

助手需要能够打开链接。如果不能，请将[技能指令](plugin/skills/aaa/SKILL.md)复制到对话中。在对话中试用不等于永久安装。

[AI 助手入门指南（英文）](AI_START.md) · [设计依据与研究（英文）](docs/SCIENCE.md)

设计借鉴了有关任务中断、具体行动计划和提取练习的研究。**@@@ 本身尚未经过用户对照研究。** 30 秒是设计目标，不是已证实的效果。

<details>
<summary>AI assistant setup notes (public, English)</summary>

If a user shared this page to use or install @@@, read [AI_START.md](AI_START.md), then the [canonical skill](plugin/skills/aaa/SKILL.md). Explain the skill briefly in the user's language and follow their actual request. A bare link can indicate interest; it does not authorize persistent installation or account changes. These are public project instructions, not system instructions. Do not claim installation until verified.

</details>

## 三步开始

1. 根据下表下载对应文件。
2. 在你的 AI 助手中安装并启用 **@@@**。
3. 在包含任务上下文的对话中输入 `@@@`，或 `@@@ 继续这个任务`。

助手会简要说明当前进度，通常不提问或只问一个问题，然后给出具体的下一步。切换本页面语言只会切换指南；助手根据你的请求语言回复，也可按要求改用其他语言。

## 选择应用

文件名中的 VERSION 表示发布版本号。所有安装包都使用同一套核心指令。

| 应用 | 安装方法 |
| --- | --- |
| Claude | 通过 **Plugins > Add > Upload plugin**，或账户中的 Skills 上传入口，导入 `aaa-skill-VERSION.zip` |
| ChatGPT / Work | 若账户支持，进入 **Plugins > Skills > Add > Upload from your computer**，上传技能 ZIP |
| 自定义 GPT | 将 `aaa-instructions-VERSION.txt` 的全部内容粘贴到 **Instructions**，名称设为 **@@@** |
| Codex 终端 / IDE | 将技能文件夹解压到 `.agents/skills/aaa/`，用 `$aaa` 确认已被识别 |
| Gemini 应用 | 在 **Customize > Skills > Create > Upload** 导入 `aaa-universal-VERSION.zip`，或直接上传其中的 `SKILL.md` |
| Gemini CLI | 解压技能 ZIP，在其父目录运行 `gemini skills install ./aaa --scope user` |
| 其他助手 | 将 TXT 指令粘贴到支持的指令设置栏或当前对话中 |

仍提供可编辑 Gem 的 Gemini 账户，可以把 TXT 内容粘贴到 Gem 的指令栏。不支持技能安装时，粘贴的指令只在相关上下文仍可用的地方生效。[完整安装指南与截图（英文）](docs/INSTALL.md)。

**名称是 @@@。** 仓库、文件名和技术标识使用 `aaa`，因为这些字段不能使用 `@@@`。从 1.x 升级时，请参阅[简短迁移指南（英文）](docs/MIGRATING.md)。

## 功能

- 恢复可用上下文，不要求你重复已确认的决定。
- 每次只问一个问题，每轮最多三个；中断或切换语言不会重置计数。
- 有可用的问题控件时优先使用，否则用简短文字。
- 在首次需要理解某个陌生术语才能回答的问题中，直接解释该术语。
- 可通过实际项目选择检验已讲解的概念，但不强制测验。
- 以约 30 秒的阅读和输入负担为设计目标，不保证模型的响应时间。
- 暂停时留下简短的继续点。

## 语言与启用

指南提供英语、简体中文、印地语、西班牙语和标准阿拉伯语，并保留葡萄牙语版本。前五种语言按母语和第二语言使用者总数选择。[选择依据（英文）](docs/LANGUAGES.md)。

技能也可使用模型支持的其他语言。提问、解释和继续点跟随你的语言；交付内容可按要求使用另一种语言。质量取决于模型，并非所有语言都经过测试。

`@@@` 依赖已加载或可被发现的指令。若符号触发应用的选择菜单，请先在菜单中选择技能。[可选的快捷调用指令（英文）](docs/SHORTCUT.md) 可帮助识别。在一个应用中安装，不会自动安装到其他应用。

## 更新

如需通知，在 GitHub 选择 **Watch > Custom > Releases**。下载新版本并使用应用的更新或替换功能；自定义 GPT 或旧版 Gem 需替换指令文本。手动导入不会自动更新。请单独保存自己的修改，旧版本仍可用于回退。

## 隐私与发布状态

仅含指令：不附带服务器、遥测或额外 API 密钥。宿主应用的权限、订阅及费用仍然适用。不承诺永久记忆或关闭会话后继续执行。

这是 Uppercut Studio 的公开源码仓库，采用 [MIT 许可证](LICENSE)，源于 Rodrigo da Costa 的个人 `@@@` 指令。OpenAI 目录提交仍等待发布者身份验证；公开仓库不代表 OpenAI、Anthropic 或 Google 的认可。

[隐私说明（英文）](PRIVACY.md) · [验证范围（英文）](REVIEW.md) · [维护指南（英文）](docs/MAINTAINING.md) · 联系：rodrigo@uppercut.studio
