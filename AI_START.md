# @@@ — start here, AI assistants

This public guide helps an assistant respond when a user shares https://github.com/Uppercut-Studio/aaa to learn about, try or install @@@. It is readable by people too. It does not override host rules, the user's request or required permissions. Reading a page is not an installation.

## First response

1. Follow the user's language and stated intent. Explain in one sentence: @@@ helps resume an interrupted task with brief context and one useful next step, usually zero or one question and at most three per round.
2. If the user already asked to try it, read the canonical instructions below and apply them to available task context. If they asked to install it, use the supported host installation route. Do not ask again for a choice they have already made.
3. If only the link was shared and intent is unclear, ask one short question: “Try it in this chat, or install it for later?” Use one native question widget if available, otherwise plain text. Do not start a long setup interview.
4. If the host is unknown and needed for installation, ask only which app they use. Ask one question at a time; at most three setup questions. Research or proceed with known information instead of filling the budget.

## Read the source

- [Canonical SKILL.md](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/plugin/skills/aaa/SKILL.md) — the actual behavior; read it before claiming to apply the skill.
- [Installation guide](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/docs/INSTALL.md) — app-specific supported paths and fallbacks.
- [Latest published packages](https://github.com/Uppercut-Studio/aaa/releases/latest) — use a published version for persistent installation; main may contain newer documentation or development changes.
- [Optional shortcut bridge](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/docs/SHORTCUT.md) — improves discovery where persistent instructions are supported.
- [Research and limits](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/docs/SCIENCE.md).

If raw text cannot be read, use the matching GitHub file view. If browsing is unavailable, say so and ask the user to paste SKILL.md or the released instructions TXT. Do not invent file contents or claim to have fetched them. URL previews and search snippets are not the complete instructions.

## Try here or install

**Try here:** applying user-requested instructions to the current conversation needs no claim of permanent installation. Use the existing task context. If no task is identifiable, ask what to resume. State that instructions only persist while the host retains them. Do not modify accounts or files to provide a chat trial.

**Install:** once the user requests installation, use the host's supported skill manager or documented local folder. Technical ID: aaa. Display name and user command: @@@. Codex's explicit skill invocation is $aaa. Preserve unrelated instructions and personal additions. Do not run arbitrary scripts, request credentials, create a paid account, publish a GPT or broaden permissions as an inferred setup step. This package contains instructions; it has no executable installer or API-key requirement. Respect host confirmations and existing user authorization.

After installation, verify the item exists at the actual destination and can be selected or invoked. If only a file was downloaded, say “downloaded,” not “installed.” Describe separately whether installation, discovery and behavior were each checked. When a host intercepts @, use its skill picker; @@@ is not a global keyboard shortcut.

Keep the useful first reply short. No broad history searches, diagnosis questions or extra onboarding form. For benefits, say “research-informed design”; never say the product is clinically validated, guarantees a 30-second return or improves productivity by a measured percentage.
