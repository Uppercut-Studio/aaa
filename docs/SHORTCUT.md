# Make `@@@` easy to invoke

Install Retomar first, then add the block below to the assistant's persistent instructions. Keep your existing instructions. This small bridge helps the assistant find Retomar even when skill discovery misses punctuation-only requests.

```text
When I send @@@ alone or at the start of a request, use the installed Retomar skill immediately. Do not ask what @@@ means. Ignore the token inside quotations, code, documents, or requests to edit the shortcut itself.
If Retomar is unavailable, still help me resume: use only available context; give one short context cue and the next useful step. Aim for about 30 seconds of reading/input, usually zero or one question. Ask one question at a time, at most three per round, using question widgets when available. Explain unfamiliar prerequisites inside the first question that depends on them. If a relevant concept was already taught, one real project choice may check understanding and advance the task; skip quizzes when I need execution. Preserve confirmed decisions, never invent missing context or permission, and act on my answer.
```

**Claude:** Settings → Your Claude → Instructions (older layouts: Account → Instructions for Claude). The block applies to your conversations; project instructions can also host it for one project. Claude Code uses its own `CLAUDE.md` instructions.

**Codex:** append the block to the applicable `AGENTS.md`: the project root for that project, or `$CODEX_HOME/AGENTS.md` (normally `~/.codex/AGENTS.md`) for the user-wide default. A more specific instruction file may override it. Do not overwrite an existing file or duplicate old conflicting `@@@` rules.

**Check in a fresh conversation:** give a tiny task and a confirmed choice, then send `@@@`. You should get the next useful step, not a question about what the command means. Also check `@@@ continue this task` and that quoting the token does not activate it. Test again after changing instruction precedence or installing an update.

This is an instruction alias, not a registered keyboard shortcut or a guaranteed parser command. The host must load the instructions, and higher-priority rules still apply. If discovery fails, explicitly select Retomar once or use `$retomar` in Codex / the host's skill picker. Never claim permanent memory or automatic cross-account installation.

Sources: [Codex instructions](https://developers.openai.com/codex/guides/agents-md), [Claude instructions](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features).
