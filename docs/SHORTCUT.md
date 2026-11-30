# Type @@@ when you need to resume

Save the [short command](../SHORTCUT.txt) in your assistant's persistent instructions once. After that, use `@@@` in chats where those instructions apply.

This calls the full skill when installed and provides a compact fallback when it is not. The fallback covers the essentials; it is not the complete skill.

## Copy once

Open [SHORTCUT.txt](../SHORTCUT.txt), copy its text, and **append** it to your existing instructions. Keep your other preferences.

| App | Where to save |
| --- | --- |
| ChatGPT | Settings → Personalization → Custom Instructions |
| Claude | Your account's personal instructions/preferences |
| Codex local | Your applicable AGENTS.md; for user-wide setup, the active Codex home instructions |
| Claude Code | Your applicable CLAUDE.md |
| Gemini CLI | Your applicable GEMINI.md |
| Gemini app | Use its saved skill; if your account offers personal instructions, add the command there |
| Other assistants | A supported persistent instruction field, otherwise the current chat |

The block is under 1,500 characters, but it must share the field's space with your other instructions. Never replace existing instructions just to make it fit. Project or app rules may take priority.

## Check once

In a conversation with a task, send `@@@`. It should give a short reminder and advance or ask one useful question. If `@` opens a picker, select the skill by name instead. Codex's explicit skill call is `$aaa`.

Saved instructions are per app/account. They cannot make the app load missing context, register a global keyboard shortcut, or guarantee that every model follows them every time.

[Installation](INSTALL.md) · [OpenAI custom instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) · [Codex instructions](https://developers.openai.com/codex/guides/agents-md) · [Claude personalization](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)
