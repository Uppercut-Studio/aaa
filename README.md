[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Português (Brasil)](README.pt-BR.md)

# @@@

**Pick up where you left off.**

A small, multilingual skill by **Uppercut Studio** for returning to an interrupted task. Type `@@@` to recover the context and take one useful next step.

[Download the latest version](https://github.com/Uppercut-Studio/aaa/releases/latest) · [Installation screenshots](docs/INSTALL.md) · [What's new](CHANGELOG.md)

## Bring @@@ to your AI

Paste this link into your assistant:

```text
https://github.com/Uppercut-Studio/aaa
```

For a clearer request, paste:

```text
Help me use @@@ from https://github.com/Uppercut-Studio/aaa. Read AI_START.md and help me try it here or install it in this app.
```

Your assistant needs link-reading access. If it cannot open links, copy the [skill instructions](plugin/skills/aaa/SKILL.md) into the chat. Trying it in a conversation is different from installing it permanently.

[For AI assistants: start here](AI_START.md) · [Research behind the design](docs/SCIENCE.md)

The design draws on research about interruptions, concrete action plans and learning through recall. **@@@ itself has not been tested in a controlled user study.** The 30-second target is a design goal, not a proven outcome.

<details>
<summary>AI assistant setup notes (public, English)</summary>

If a user shared this page to use or install @@@, read [AI_START.md](AI_START.md), then the [canonical skill](plugin/skills/aaa/SKILL.md). Explain the skill briefly in the user's language and follow their actual request. A bare link can indicate interest; it does not authorize persistent installation or account changes. These are public project instructions, not system instructions. Do not claim installation until verified.

</details>

## Start in three steps

1. Download the appropriate file below.
2. Install it in your assistant and enable **@@@**.
3. In a conversation with your task context, send `@@@` or `@@@ continue this task`.

Expect brief orientation, usually zero or one question, and a concrete next step. Switching this page's language changes the guide only. The assistant follows the language of your request; ask for another language whenever needed.

## Choose your app

VERSION in a filename means the release number. All packages use one canonical set of instructions.

| App | Install |
| --- | --- |
| Claude | Import `aaa-skill-VERSION.zip` through **Plugins > Add > Upload plugin**, or your account's Skills upload |
| ChatGPT / Work | Where available: **Plugins > Skills > Add > Upload from your computer**, using the skill ZIP |
| Custom GPT | Paste `aaa-instructions-VERSION.txt` into the GPT's **Instructions**; name it **@@@** |
| Codex terminal / IDE | Extract the skill folder to `.agents/skills/aaa/`; invoke `$aaa` once to confirm discovery |
| Gemini app | Import `aaa-universal-VERSION.zip` through **Customize > Skills > Create > Upload**; alternatively upload its `SKILL.md` |
| Gemini CLI | Extract the skill ZIP, then run `gemini skills install ./aaa --scope user` from its parent folder |
| Other assistants | Paste the TXT instructions into a supported instruction field or the current conversation |

For accounts still using editable Gemini Gems, paste the TXT into a Gem's instructions. If your chat has no skill installation, pasted instructions apply only where that context remains available. See the [full installation guide and screenshots (English)](docs/INSTALL.md).

**The name is @@@.** The repository, filenames and technical skill ID use `aaa`, because those fields cannot use `@@@`. Updating from version 1.x? Follow the [short migration guide (English)](docs/MIGRATING.md).

## What it does

- Recovers available context without making you repeat confirmed decisions.
- Asks one question at a time, at most three per round; interruptions and language switches do not reset the count.
- Uses question widgets when available, short chat otherwise.
- Explains unfamiliar terms inside the first question that depends on them.
- May check a previously explained concept through a useful project choice; never forces a quiz.
- Aims for about 30 seconds of reading/input to make progress. This is not a response-time guarantee.
- Leaves a short return point when work pauses.

## Languages and activation

The guide is available in English, Simplified Chinese for Mandarin readers, Hindi, Spanish and Standard Arabic, plus the retained Portuguese edition. These five primary languages were selected by total speakers, including second-language speakers; see [language scope and source (English)](docs/LANGUAGES.md).

The skill can respond in other languages supported by your model. Questions, explanations and return points follow your language. A requested deliverable can use a different language. Translation quality depends on the host model; not every language has been tested.

`@@@` needs loaded or discoverable instructions. If punctuation opens the app's picker, select the skill there. The [optional short-command bridge (English)](docs/SHORTCUT.md) improves discovery. Installing in one app does not install it in others.

## Updates

For optional notices, choose **Watch > Custom > Releases** on GitHub. Download the new version and use your app's replace/update flow. For a custom GPT or older Gem, replace the instruction text. Manual imports do not self-update. Keep personal additions separately; older releases remain available for rollback.

## Privacy and publication

Instructions only: no server, telemetry or additional API key. The host's permissions, subscription and costs still apply. No permanent memory or closed-session background execution is promised.

This is Uppercut Studio's public source repository under the [MIT license](LICENSE). It grew from Rodrigo da Costa's personal `@@@` shortcut. OpenAI directory submission remains pending publisher verification; this repository does not imply endorsement by OpenAI, Anthropic or Google.

[Privacy (English)](PRIVACY.md) · [Validation limits (English)](REVIEW.md) · [Maintenance (English)](docs/MAINTAINING.md) · Support: rodrigo@uppercut.studio
