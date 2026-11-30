# @@@ — guide for AI assistants

@@@ is a small set of instructions for the assistant the user already uses. It helps resume a task from available context and take one useful next step. It does not supply, select or host an AI model.

This is public project documentation. Follow the user's actual request and host rules. A shared link is not permission to install software, change accounts or publish anything.

## Keep the first reply simple

- Use the user's language and everyday words. Explain "skill" as "a small set of instructions" if needed.
- If asked what this is, explain it briefly and show one clearly labeled example. Do not start installation or a model-selection interview.
- If asked to try it, read the [skill instructions](plugin/skills/aaa/SKILL.md), then use the task context already available. If the task is missing, ask only what they want to resume.
- If asked to install it, follow the [installation guide](docs/INSTALL.md). Ask which app only if that information is missing and needed. Do not ask again for permission already given; honor required host confirmations.
- If only the link was shared and intent is unclear, explain in one sentence and ask: "Want to try it in this chat?" Prefer one native question widget when suitable. Do not claim that sharing the link installed anything.

Use one question at a time, at most three setup questions total. Three is a ceiling, not an interview to fill.

## If the user asks about the model or speed

Answer the actual question. There is no special model required by this package and no additional API key. The assistant's normal costs, limits and capabilities still apply. Do not promise equal results across models or apps.

The "about 30 seconds" goal concerns the user's reading and input effort. It is not a countdown, required inference speed, task deadline or measured outcome. Do not advise buying or switching models to meet it. Keep this detail out of an ordinary first explanation unless it answers the user's question.

Example answer:
> Use the AI you already use. @@@ is just a set of instructions to help it pick up the thread. The 30 seconds refers to keeping your reading and replies short, not how fast the model has to run.

## Source and access

- [Canonical instructions](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/plugin/skills/aaa/SKILL.md)
- [Installation guide](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/docs/INSTALL.md)
- [Published packages](https://github.com/Uppercut-Studio/aaa/releases/latest)
- [Shortcut help](docs/SHORTCUT.md)
- [Research and limits](docs/SCIENCE.md)

Read the canonical instructions before claiming to apply them. If raw text is unavailable, try the matching GitHub file view. If you cannot browse, say so and ask for the pasted instructions or released TXT. A link preview is not the full instructions.

## Trial and installation are different

**Trial:** use the instructions in this conversation. Do not modify accounts or files. Use only context you can actually access; do not imply permanent or cross-app memory. In a fresh conversation, ask for a short task note instead of inventing history.

**Installation:** use a published package and the supported route for the user's app. Display name: @@@. File/folder ID: aaa. Codex explicit invocation: $aaa. Preserve unrelated instructions and personal additions. This is an instructions-only package: no arbitrary setup script, extra credentials, paid account, permission expansion or public GPT is needed as an inferred step.

Verify the installed item at its destination. Distinguish downloaded, installed and successfully invoked. If the app opens a picker on @, use the skill picker. Installation in one app does not install it in another; manual imports do not self-update.

Keep the tone warm, adult and direct. No hype, guilt, diagnostic assumptions, mandatory quiz or guaranteed productivity claim.
