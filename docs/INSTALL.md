# Set up once. Type @@@ when you need it.

**Skill = the instructions. Plugin = a package that can carry the skill.** @@@ uses one source for both.

## Start with one request

Copy the request at the top of the [home page](../README.md) into your AI. It should choose the supported route and verify the saved item.

## Match the screen you see

| Your screen | What to do |
| --- | --- |
| **Add** opens **Plugin Creator** | Send the setup request there. If it asks for a file, attach [aaa.zip](https://github.com/Uppercut-Studio/aaa/raw/refs/heads/main/downloads/aaa.zip). |
| **New Plugin → Choose file** | Upload [aaa.zip](https://github.com/Uppercut-Studio/aaa/raw/refs/heads/main/downloads/aaa.zip), then **Add plugin**. |
| **Upload a skill** | Upload [aaa-skill.zip](https://github.com/Uppercut-Studio/aaa/raw/refs/heads/main/downloads/aaa-skill.zip). |
| **Upload SKILL.md** | Use the [single skill file](../SKILL.md). |
| No skill or plugin import | Save the [short instructions](SHORTCUT.md), or use the full text in this chat. |

These routes are alternatives. Install one copy, not both.

## ChatGPT / Codex app

If **Skills → Add** opens Plugin Creator, that is the route: give it the setup request. A creator with the supported package-saving tool can save the package to your account. A chat without that tool cannot promise to install it.

If the UI provides **New Plugin → Choose file**, use the combined aaa.zip, not the old 2.1.0 skill-only ZIP. Once saved, select/enable @@@ if the host requires it. Open a task conversation and send @@@. The app may open its picker on @; select our @@@ entry there.

The compact fallback is supported saved/custom instructions. Preserve unrelated text. A saved fallback is not equivalent to a full skill import.

## Claude

Use **Customize → Skills → + → Create skill → Upload a skill** and upload aaa-skill.zip. Claude's code-execution/file-creation setting and organization policy may affect availability. This skill contains no scripts to run. If your interface is a plugin uploader instead, use aaa.zip with a compatible Agent Plugins importer; do not assume all Claude plugin clients accept the same manifest.

## Codex local / terminal / IDE

Ask the available skill installer to install the repository root:

```text
$skill-installer install the skill at https://github.com/Uppercut-Studio/aaa
```

Or extract aaa-skill.zip so the file is at `~/.agents/skills/aaa/SKILL.md`. For one project, use `.agents/skills/aaa/SKILL.md`. Check discovery with `$aaa`; add the [short command](SHORTCUT.md) to the applicable AGENTS.md only if needed, preserving existing rules.

## Claude Code

Extract aaa-skill.zip into `~/.claude/skills/aaa/`, or `.claude/skills/aaa/` for a single project. Select the discovered skill. The available invocation syntax is controlled by the host.

## Gemini

Use **Customize → Skills → Create → Upload** and select the single SKILL.md. Review and create the skill. If Skills is unavailable for your account, use supported saved instructions or the current-chat fallback.

For Gemini CLI:

```sh
gemini skills install https://github.com/Uppercut-Studio/aaa.git --scope user
gemini skills list
```

Keep native confirmations. Reload skills in an existing session if required. The repository root is the canonical skill.

## Why one download cannot control every app

The combined aaa.zip includes a root SKILL.md and plugin.json plus skills/aaa/SKILL.md. It meets the documented structures for both formats. Some hosts filter files or use a different plugin format; use the minimal skill archive there. Format validation is not a completed installation on every app.

The package cannot create an absent upload button, install into another user's account, reserve @@@ globally, or bypass an app's permissions.

## Updates

[Current download version and hashes](../downloads/manifest.json) · [Changes](../CHANGELOG.md)

Ask: “Update @@@ by Uppercut Studio from https://github.com/Uppercut-Studio/aaa, preserve my additions and verify the saved version.”

Managed plugin updates depend on the host. Manually imported ZIPs and saved text do not update themselves. Use **Watch → Custom → Releases** for GitHub release notices, or check CHANGELOG.md. A source/download update does not send a Release notice until a release is published.

## Official references

Checked 4 December 2026. These are format and documentation checks, not proof of every host's installation.

- [Agent Skills](https://agentskills.io/specification)
- [Agent Plugins](https://agent-plugins.org/specification)
- [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Codex Skills](https://developers.openai.com/codex/skills)
- [Gemini Skills](https://support.google.com/gemini/answer/17094296?hl=en)
- [Gemini CLI](https://geminicli.com/docs/cli/skills/)
