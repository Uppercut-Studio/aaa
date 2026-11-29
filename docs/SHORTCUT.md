# Make `@@@` easy to invoke

Install @@@, then add this optional block to the assistant's supported persistent instructions. Preserve existing instructions and replace only conflicting old rules for the same command.

```text
When I send @@@ alone or at the start of a request, use the installed @@@ skill (technical ID: aaa) immediately. Do not ask what @@@ means. Ignore it inside quotations, code, documents, or requests to edit the shortcut.
Use my current language; a bare @@@ keeps our established language. Preserve task decisions and the question count across interruptions or language changes.
If @@@ is unavailable, help me resume from available context: one short context cue, one useful next step, usually zero or one question. Aim for about 30 seconds of reading/input. Ask one question at a time, at most three per round, using question widgets when available. Define unfamiliar prerequisites inside the first dependent question. A real project choice may check a previously explained concept, but skip quizzes when I need execution. Never invent missing context or permission; act on my answer.
```

| Host | Where the bridge belongs |
| --- | --- |
| Claude | Settings > Your Claude > Instructions; older layouts may use Account |
| Claude Code | Applicable `CLAUDE.md` |
| Codex | Applicable project `AGENTS.md`, or user-wide `$CODEX_HOME/AGENTS.md` |
| ChatGPT | Supported custom/project instructions; in a custom GPT the full export already includes activation rules |
| Gemini CLI | Applicable `GEMINI.md` |
| Gemini app | Use the native skill picker first; in an older editable Gem the full export already includes activation rules |

Do not overwrite an entire existing instruction file. More specific or higher-priority instructions can take precedence.

**Check:** in a fresh conversation, give a small task and a confirmed choice, then send `@@@`. Also check a task after the command and a quoted example. Select @@@ by name if discovery fails, or use `$aaa` in Codex. Where the composer intercepts `@`, use its native picker instead.

This is an instruction alias, not a registered global shortcut or automatic cross-account installation. It cannot restore context the host never had or supply permanent memory.

Sources: [Codex instructions](https://developers.openai.com/codex/guides/agents-md), [Claude personalization](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features), [Gemini CLI skills and context](https://geminicli.com/docs/cli/skills/).
