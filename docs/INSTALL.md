![RETOM@@@R](brand/banner.png)

# Install Retomar

[Português: visão geral](../README.pt-BR.md) · [Latest downloads](https://github.com/Uppercut-Studio/retomar/releases/latest)

Choose your app below. VERSION means the release number in the download filename. All packages use the same instructions. Screenshots are real captures from 29 November 2026; menus and eligibility can differ by account.

## Claude

1. Download `retomar-skill-VERSION.zip`.
2. Open **Plugins > Add > Upload plugin**. Older layouts use **Customize > Skills**.

![Claude upload menu](images/claude-01-upload.jpg)

3. Select the ZIP through **browse**, then **Upload**.

![Claude upload form](images/claude-02-file.jpg)

4. Check Retomar is present and enabled. In a conversation with task context, select it and send `@@@`.

If your interface accepts a single file instead, extract the ZIP and choose `retomar/SKILL.md`. If skill import is unavailable, use the instructions-only fallback below.

## ChatGPT / Work mode

1. Download `retomar-skill-VERSION.zip`.
2. Open **Plugins > Skills > Add > Upload from your computer**.

![ChatGPT add skill](images/codex-01-skills.jpg)

3. Select the ZIP, complete import, and check the installed item. This feature depends on your account.

![ChatGPT upload form](images/codex-02-upload.jpg)

These screenshots show ChatGPT, not terminal Codex. They document the upload path, not a completed installation in this account.

## Custom GPT / ChatGPT without skill import

If your account can create a GPT, open the [GPT editor](https://chatgpt.com/gpts/editor). Name it **Retomar** and paste all of `retomar-instructions-VERSION.txt` into **Instructions**. Save using the visibility you intend. Do not place the instructions only in Knowledge, and do not enable unrelated tools or actions.

Open that GPT, provide the task context, and send `@@@`. A new GPT conversation does not automatically contain the task from another chat. This package creates no public GPT-store listing automatically.

If you cannot create a GPT, paste the same instructions into the current chat and ask the assistant to apply them. This is session context, not a persistent installation.

## Codex terminal / IDE

Extract `retomar-skill-VERSION.zip`. Put its `retomar` folder inside the project's `.agents/skills/`, so the final path is `.agents/skills/retomar/SKILL.md`. Open a session in that project and invoke `$retomar` to confirm discovery.

This local installation is separate from importing into ChatGPT. Do not overwrite unrelated skills or instruction files.

## Gemini app

1. Download `retomar-universal-VERSION.zip` (with `SKILL.md` at the ZIP root).
2. Open [Gemini](https://gemini.google.com), then **Customize > Skills > Create > Upload**. If Customize is hidden, check **More**.
3. Choose the ZIP, or extract and choose `SKILL.md` directly. Review the imported skill and select **Create**.
4. In the task conversation, type `/` (or `@` in the updated interface) and select Retomar. Then use `@@@` when its instructions are available.

Google documents a transition from Gems to skills beginning in November 2026, with different schedules for account types. If your account still provides editable Gems, create a Gem named Retomar and paste `retomar-instructions-VERSION.txt` into its instructions. If neither is available, use the session fallback above. No Gemini installation is claimed to have been completed during this release review.

## Gemini CLI

Extract the skill ZIP and install its local folder:

```sh
gemini skills install ./retomar --scope user
gemini skills list
```

Run from the directory containing the extracted `retomar` folder. Review the native confirmation. In an open Gemini session, use `/skills reload` after updates. A workspace installation may take precedence over a user installation.

Alternatively, place that folder at `.gemini/skills/retomar/` in the project. Gemini CLI also recognizes `.agents/skills/`. Ask to use Retomar by name before relying on `@@@`.

## Make the short command reliable

Add the short [instruction bridge](SHORTCUT.md) to the host's persistent instructions where supported. Keep existing rules; replace only conflicting old `@@@` rules. This is optional and does not grant tools or permissions.

**Quick check:** give a small task and one confirmed decision, then send `@@@`. The assistant should reuse the decision and advance. Check `@@@ continue this task` too. Quoting the command or asking to edit its rules must not launch a task interview.

The command is an instruction alias, not a universal parser shortcut. If the app intercepts `@`, use its native skill picker. The 30-second target concerns reading/input effort, not tool or model speed.

## Update or remove

For optional notices: **GitHub > Watch > Custom > Releases**. Download a new release and use your app's replace/update flow. For Gemini skills, use **More options > Replace skill** where offered. For a custom GPT or older Gem, replace its instruction text. For local folder installs, replace only Retomar's folder; for CLI-managed installs, use the current CLI's supported reinstall flow.

Keep personal additions separately. Start a fresh conversation if old instructions remain loaded. Imported files do not self-update. Remove through the app's skill manager, or remove only the locally installed Retomar folder; remove the bridge too if you no longer want `@@@`.

## Package contents and verification

- `retomar-skill-VERSION.zip`: skill folder for compatible hosts/local installs.
- `retomar-universal-VERSION.zip`: same `SKILL.md` at the root plus MIT license; no executable installer.
- `retomar-instructions-VERSION.txt`: exact instruction body for text-based hosts.
- `retomar-plugin-VERSION.zip`: portable plugin metadata, icon and skill; prepared for OpenAI submission.
- `retomar-source-VERSION.zip`: editable project.
- `SHA256SUMS.txt`: checksums for release files.

Package validation is automated. Real host installations, all-language performance and native widget rendering are not all verified. [Review evidence](../REVIEW.md).

## Official documentation

Checked 29 November 2026:

- [Agent Skills format](https://agentskills.io/specification)
- [Claude skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [OpenAI skills](https://developers.openai.com/plugins/build/skills)
- [Creating a GPT](https://help.openai.com/en/articles/8554397-creating-a-gpt)
- [Codex skills](https://developers.openai.com/codex/skills)
- [Gemini app skills](https://support.google.com/gemini/answer/17094296?hl=en)
- [Gems transition](https://support.google.com/gemini/answer/18560919?hl=en)
- [Gemini CLI skills](https://geminicli.com/docs/cli/skills/)
