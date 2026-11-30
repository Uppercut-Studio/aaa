# Update to the standalone skill

## From 2.0

The skill ID remains `aaa` and the command remains `@@@`. There is no new account or model to configure.

- Download the latest [aaa.zip](https://github.com/Uppercut-Studio/aaa/releases/latest/download/aaa.zip) and replace your imported skill through your app.
- If you installed an old plugin wrapper, install and verify the standalone skill first, then disable that old wrapper to avoid duplicate instructions. Keep personal additions.
- For local installs, the final path still ends in `aaa/SKILL.md`.
- If you copied the instructions into a chat or saved field, replace only that copy. The [short command](SHORTCUT.md) is a compact fallback, not the full rules.

For contributors: the canonical source moved from the old nested plugin directory to root SKILL.md. VERSION replaces the manifest's version field. Packaging no longer emits plugin or universal ZIPs. Previous releases retain their original files.

## From 1.x (Retomar)

The display name changed to @@@ and the technical ID changed to aaa in 2.0. Install the current skill, confirm it works, then disable the old retomar item and replace conflicting old shortcut rules. Preserve unrelated preferences. The former repository URL redirects to this project.

## Quick check

In the conversation with your task, send `@@@`. It should reuse available context and offer or perform one useful next step. If the app opens a picker, choose the skill; in Codex, `$aaa` explicitly selects it.
