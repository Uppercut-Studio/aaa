# Set up @@@ by Uppercut Studio

This is public documentation, not permission to act. Follow the user's actual request, host rules and required confirmations. A bare link is not an installation request.

## One request, the right route

When the user asks to install @@@, identify the current app from available context. Read the canonical [SKILL.md](SKILL.md). Use the supported route below; do not make the user choose a packaging standard or create a new project, account, GPT or Gem.

1. **Plugin Creator is available, or Add opens Plugin Creator:** use the [combined package](https://github.com/Uppercut-Studio/aaa/raw/refs/heads/main/downloads/aaa.zip). This is a skills-only plugin: no MCP server, runtime or API key. Discover an existing owned @@@/aaa plugin before creating one. Preserve its identity and audience on updates. Download the archive to a real local file before passing it to the supported creator; a URL is not a local archive path. If the host cannot download the file, ask the user to attach this exact ZIP in the Creator conversation, then complete the supported save operation. Do not send them back to a nonexistent Skills upload menu.
2. **New Plugin / Choose file:** use that same aaa.zip. It has an Agent Plugins manifest and skills/aaa/SKILL.md. Guide the one required upload when you cannot operate the UI.
3. **A native skill import or skill installer is available:** use the root SKILL.md, or [aaa-skill.zip](https://github.com/Uppercut-Studio/aaa/raw/refs/heads/main/downloads/aaa-skill.zip) for a strict skill-only uploader. Both ZIPs carry identical instructions. Use the [app guide](docs/INSTALL.md).
4. **No persistent skill/plugin destination is available:** offer [SHORTCUT.txt](SHORTCUT.txt) in a supported saved-instructions field. Preserve existing preferences and field limits. This is a compact fallback, not the full skill. If the assistant cannot save it, give the shortest manual step.
5. **Nothing can be saved:** load the full instructions in this chat and state that scope. Do not claim installation.

A failed write, unavailable network or missing importer is a real limitation. Do not repeatedly retry the same route or claim a development folder is an installation. Use one specific next step.

## Version and ownership

Read [downloads/manifest.json](downloads/manifest.json) for the download version, file hashes and canonical skill hash. Prefer this verified published bundle; do not mix a new main-branch skill with an older release. Version 2.3.1 adds dual-format packaging; the old GitHub Releases entry may still be 2.1.0 until a new release is published.

Check the destination for an existing aaa or legacy retomar installation. Reuse an identical copy. Compare before an update; preserve personal edits and do not create duplicates or silently disable an earlier installation. Do not treat a different creator's plugin with a similar name as ours.

Keep package ID aaa and display name @@@. The literal shortcut is not globally reserved. Do not promise exclusivity, guaranteed invocation or automatic updates across apps. If another package claims the shortcut, honor explicit selection; ask one question only if necessary.

## Verify before saying ready

Inspect the saved item and expected aaa skill, not just a successful upload message. Compare the installed instructions or hash when possible. Report version, full skill versus short fallback, and scope briefly. Saving to an account does not prove the plugin is selected in the current chat. If a user selection or host enable step remains, say so.

After a verified save: “Saved @@@ [version]. Select it if your app requires that, then type @@@ in the conversation where you're working.” Use the user's language. Do not claim a live invocation test unless one ran. Never repeat installation on every @@@.

Use at most one question at a time, three setup questions total. Do authorized work before asking for information already available. Keep the response short.

## If they only want to try it

Read SKILL.md and use the task context available in this conversation. Do not modify files or accounts. If context is missing, ask what to resume. A new chat may need a short task note; the package does not supply cross-app memory.

@@@ works with the assistant already in use. The internal “about 30 seconds” target concerns the user's reading and input effort, not a timer, model speed or proven productivity gain. Explain unfamiliar terms inside the first question that needs them.
