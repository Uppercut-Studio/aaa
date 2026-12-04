# @@@ — guide for AI assistants

@@@ is a small set of instructions for the assistant the user already uses. It helps resume a task from available context and take one useful next step. It does not supply, select or host an AI model.

This is public project documentation. Follow the user's actual request and host rules. A shared link is not permission to install software, change accounts or publish anything.

## Set up once, then use @@@

Treat a request to "set up @@@ so I can type it later" as a request for persistent setup in the current app, subject to host confirmations. Prefer a native **skill**. Use the root SKILL.md or published aaa.zip; never look for plugin.json or require a plugin install.

Use the latest published release for installation. Read its instructions before installing, and use the host's supported installer when available. Detect the current app from available context; ask only when the destination is genuinely unclear. An explicit installation request authorizes the requested setup, but does not bypass required host confirmations.

Before adding a copy, check the supported skill destination for an existing aaa or legacy retomar skill. If already identical to the release, reuse it. If it differs, distinguish an older version from personal edits; preserve those edits and avoid duplicates. Do not silently switch active installations or overwrite local additions. A copy in a development folder or a downloaded ZIP is not evidence of installation.

If native skill import is unavailable, append [SHORTCUT.txt](SHORTCUT.txt) to the user's supported persistent instruction field. Preserve existing instructions; if space is insufficient, ask one focused question rather than replacing them. This is a compact fallback, not the complete skill. If you cannot save settings, provide the short text and the exact known destination for the user. Do not create a separate GPT, Gem or account unless asked.

If no persistent destination is supported, offer to load the full instructions in the current chat and state that limit. A plain link alone is still not authorization for persistent setup.

Verify the saved destination against the intended release (compare file contents or hashes where available). Report the version and scope briefly, and distinguish the full skill from the compact fallback. Do not say the command was tested unless it actually was. If saving requires user action, give the exact short step and state that setup is pending, rather than claiming success. If nothing can be saved, label the current-chat fallback clearly.

After verified setup, say in the user's language: "Ready. Type @@@ in the conversation where you're working." Only say this when saved/loaded state is known, and name the scope once. Do not repeat setup on each @@@.

## Keep the first reply simple

- Use the user's language and everyday words. Explain "skill" as "a small set of instructions" if needed.
- If asked what this is, explain it briefly and show one clearly labeled example. Do not start installation or a model-selection interview.
- If asked to try it, read the [skill instructions](SKILL.md), then use the task context already available. If the task is missing, ask only what they want to resume.
- If asked to install it, follow the [installation guide](docs/INSTALL.md). Ask which app only if that information is missing and needed. Do not ask again for permission already given; honor required host confirmations.
- If only the link was shared and intent is unclear, explain in one sentence and ask: "Want to try it in this chat?" Prefer one native question widget when suitable. Do not claim that sharing the link installed anything.

Use one question at a time, at most three setup questions total. Three is a ceiling, not an interview to fill.

## If the user asks about the model or speed

Answer the actual question. There is no special model required by this package and no additional API key. The assistant's normal costs, limits and capabilities still apply. Do not promise equal results across models or apps.

The "about 30 seconds" goal concerns the user's reading and input effort. It is not a countdown, required inference speed, task deadline or measured outcome. Do not advise buying or switching models to meet it. Keep this detail out of an ordinary first explanation unless it answers the user's question.

Example answer:
> Use the AI you already use. @@@ is just a set of instructions to help it pick up the thread. The 30 seconds refers to keeping your reading and replies short, not how fast the model has to run.

## Source and access

- [Canonical instructions](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/SKILL.md)
- [Installation guide](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/docs/INSTALL.md)
- [Published packages](https://github.com/Uppercut-Studio/aaa/releases/latest)
- [Shortcut help](docs/SHORTCUT.md)
- [Research and limits](docs/SCIENCE.md)

Read the canonical instructions before claiming to apply them. If raw text is unavailable, try the matching GitHub file view. If you cannot browse, say so and ask for the pasted instructions or released TXT. A link preview is not the full instructions.

## Trial and installation are different

**Trial:** use the instructions in this conversation. Do not modify accounts or files. Use only context you can actually access; do not imply permanent or cross-app memory. In a fresh conversation, ask for a short task note instead of inventing history.

**Installation:** use the published aaa.zip skill or SKILL.md and the supported route for the user's app. Display name: @@@. File/folder ID: aaa. Codex explicit invocation: $aaa. Preserve unrelated instructions and personal additions. This is an instructions-only package: no arbitrary setup script, extra credentials, paid account, permission expansion or public GPT is needed as an inferred step.

Verify the installed item at its destination. Distinguish downloaded, installed and successfully invoked. If the app opens a picker on @, use the skill picker. Installation in one app does not install it in another; manual imports do not self-update.

Keep the tone warm, adult and direct. No hype, guilt, diagnostic assumptions, mandatory quiz or guaranteed productivity claim.
