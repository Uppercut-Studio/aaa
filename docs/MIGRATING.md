# Moving to 2.2.0

If the old aaa.zip says “Plugin archive must contain…”, download the new [combined package](https://github.com/Uppercut-Studio/aaa/raw/refs/heads/main/downloads/aaa.zip). The 2.1.0 ZIP was skill-only. Renaming it does not fix the missing plugin structure.

- Existing native skill: update it from aaa-skill.zip; keep your own additions.
- Existing plugin: update that same plugin from aaa.zip. Do not create a second copy.
- Add opens Plugin Creator: use the home page request there, attaching aaa.zip only if the creator cannot fetch it.
- Saved instructions: retain the shortcut if it still matches your preferences. It is a fallback, not the full imported skill.

Retomar is the historical name; current display name is @@@ and file/package ID is aaa. Old releases are retained for history. Choose which existing copy to keep before disabling or removing anything.

A source download, installed skill, selected plugin and successful invocation are different states. Verify the destination and enabled/selected state before claiming the command works.
