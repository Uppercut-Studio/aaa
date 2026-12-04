# Set up @@@ once

**@@@ is a skill. You do not need to install a separate plugin.**

[Download the skill — aaa.zip](https://github.com/Uppercut-Studio/aaa/releases/latest/download/aaa.zip) · [Single SKILL.md](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/SKILL.md)

## Easiest start

Paste this into the AI app you use:

```text
Install the @@@ skill from https://github.com/Uppercut-Studio/aaa so I can type @@@ to resume my work. Follow AI_START.md, preserve my existing instructions, and verify where it is saved. If you cannot install it here, give me the shortest supported setup step and say what still needs to be done.
```

The assistant may guide you through a step it cannot perform itself. If it cannot open links, use the files above.

**No skill import in your app?** Save the [short command](SHORTCUT.md) in its custom instructions. That gives you the compact behavior without a ZIP or a new GPT. To use all the rules in the current chat, paste [the full instructions](../aaa-instructions.txt) instead.

## Pick your app

### Claude

1. Download [aaa.zip](https://github.com/Uppercut-Studio/aaa/releases/latest/download/aaa.zip).
2. Open **Customize → Skills → + → Create skill → Upload a skill**.
3. Upload the ZIP, enable the skill and try `@@@` in your task conversation.

Claude's current documentation requires its code execution/file creation capability for native skills. Account or organization settings may affect availability. If unavailable, use the saved-instructions fallback above. The package itself has no execution scripts.

### ChatGPT

Use your account's **Skills** import if available. The surrounding app menu may be called “Plugins”; the file you import is still a skill, with no plugin manifest.

If there is no Skills import, append the [short command](SHORTCUT.md) under **Settings → Personalization → Custom Instructions**. No separate GPT is needed. This is a compact fallback, not a native skill installation.

### Codex local / terminal / IDE

Ask the built-in skill installer:

```text
$skill-installer install the skill at https://github.com/Uppercut-Studio/aaa
```

Or extract `aaa.zip` into your user skills directory so the file is at `~/.agents/skills/aaa/SKILL.md`. For one project only, use `.agents/skills/aaa/SKILL.md` inside that project.

Use `$aaa` once to check discovery. For the shortest everyday call, add the [short command](SHORTCUT.md) to the applicable AGENTS.md without replacing existing rules.

### Claude Code

Extract the skill folder into `~/.claude/skills/aaa/` for your user, or `.claude/skills/aaa/` for one project. Select/invoke the discovered `aaa` skill and add the short command to the applicable CLAUDE.md if needed.

### Gemini app

Open **Customize → Skills → Create → Upload** and select [SKILL.md](https://raw.githubusercontent.com/Uppercut-Studio/aaa/main/SKILL.md). Review and create the skill. Select it in the task conversation, then try `@@@`.

If your account still uses Gems or has no Skills import, use supported saved instructions or paste the full instructions in the current chat. Menus vary by account.

### Gemini CLI

```sh
gemini skills install https://github.com/Uppercut-Studio/aaa.git --scope user
gemini skills list
```

Keep the CLI's native confirmation. Use `/skills reload` in an existing session if needed. Add the short command to your applicable GEMINI.md for easier `@@@` discovery.

## What to expect

Once the skill or saved instructions are available, send `@@@` in the conversation with your task. It should reuse available decisions and move forward. A fresh chat may need one sentence of context. If the composer intercepts `@`, select the skill by name; the package cannot change the app's input handling.

This setup does not require a special model or another API key. Your app's normal costs, permissions and limits still apply.

## Updates and removal

Choose **Watch → Custom → Releases** on GitHub if you want notices. Replace your imported skill with the new version; manual imports do not update themselves. Update a saved short-command copy only if its text changes. Keep your own additions separately.

Remove the skill in the app or remove its own local folder. To stop the custom command too, remove only the block you added to saved instructions.

## What's in the download?

`aaa.zip` contains `aaa/SKILL.md`, optional Codex display metadata and the MIT license. No plugin manifest, executable installer, server or API connection. The release also offers the single `SKILL.md`, full `aaa-instructions.txt` and checksums. GitHub supplies source archives separately.

Earlier 1.x/2.0 releases are historical. [Migration notes](MIGRATING.md). The old screenshots used mixed plugin/skill menus; they are retained as historical files, not current installation instructions.

## Official references

Checked 30 November 2026. Documentation checks are not completed installations on every app.

- [Agent Skills standard](https://agentskills.io/specification)
- [Claude skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [ChatGPT / Codex skills](https://developers.openai.com/codex/skills)
- [ChatGPT custom instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)
- [Gemini app skills](https://support.google.com/gemini/answer/17094296?hl=en)
- [Gemini CLI skills](https://geminicli.com/docs/cli/skills/)
