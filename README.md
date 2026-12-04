[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Português (Brasil)](README.pt-BR.md)

# @@@

**A skill for your existing AI. Set it up once, then type `@@@`.**

## Install with one request

Copy this into your AI chat:

```text
Install the @@@ skill from https://github.com/Uppercut-Studio/aaa so I can type @@@ to resume my work. Follow AI_START.md, preserve my existing instructions, and verify where it is saved. If you cannot install it here, give me the shortest supported setup step and say what still needs to be done.
```

One request starts setup; some apps still require a manual save or upload. The AI should confirm whether it installed the full skill, saved the short fallback, or only loaded it in this chat.

[Set up @@@](docs/INSTALL.md) · [Download the skill](https://github.com/Uppercut-Studio/aaa/releases/latest/download/aaa.zip) · [No skill import? Save the short command](docs/SHORTCUT.md)

**Lost the thread? Pick it back up.**

@@@ is a small set of instructions for the AI assistant you already use. It helps you remember where you stopped, keep what you decided, and take the next step.

**No special model to choose. No extra API key.** Your AI app's usual costs and limits still apply.

## What it looks like

*Example, after the instructions are loaded in a chat about your app:*

> **You:** @@@
>
> **AI:** The login page is ready. Next is checking whether sign-in works. Open the preview and try signing in once.

If a decision is missing, it asks one short question. If it can do the next step with your existing permission, it does it.

## Try it in your current chat

Paste this into the conversation where you've been working:

```text
Use @@@ from https://github.com/Uppercut-Studio/aaa in this chat. Read AI_START.md and the skill instructions, then help me pick up my current task.
```

Your assistant needs to open links. If it cannot, copy the [instructions](SKILL.md) into the chat instead. This tries @@@ in that conversation; it does not install it for every future chat.

Once loaded, send `@@@` whenever you lose the thread. It uses context the assistant can actually access. In a new chat, add a short note about your task.

[Keep it for later: installation guide](docs/INSTALL.md) · [Download](https://github.com/Uppercut-Studio/aaa/releases/latest)

## Less to read. Less to repeat.

- A short reminder and one useful next step.
- Usually no question or just one. Never more than three per round.
- Clickable choices when the app supports them.
- Unfamiliar words explained where you need them.
- Your language, with no need to restart when you switch.

It may help you apply something you've already learned during a real project choice. No separate quiz.

## Quick answers

**Which model?** Start with the assistant you already use. @@@ supplies instructions, not its own AI model. Results depend on the app, model and available context.

**Does it need a fast model?** No speed requirement. “About 30 seconds” is an internal goal for how little you need to read or answer, not a timer, benchmark or promise about AI speed.

**Does typing @@@ always work?** The instructions must be loaded first. If your app opens a picker on `@`, select the skill there. Codex also supports `$aaa` when the skill is installed. [Shortcut help](docs/SHORTCUT.md).

**Updates?** Choose **Watch → Custom → Releases** for optional GitHub notices. Update your imported copy when a new release appears; manual imports do not update themselves.

---

By **Uppercut Studio** · [MIT](LICENSE) · [Privacy](PRIVACY.md)

Research-informed design; benefits of this skill have not been measured in a controlled user study. [Research and limits](docs/SCIENCE.md) · [Synthetic copy review](docs/COPY_REVIEW.md).

The name is **@@@**; the address uses **aaa**. This is the studio's official repository, not an endorsement by an AI provider. OpenAI directory submission is still pending publisher verification.

[For AI assistants](AI_START.md) · [Changes](CHANGELOG.md) · [Maintenance](docs/MAINTAINING.md)
