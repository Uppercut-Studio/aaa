# Maintain @@@

The canonical skill is [SKILL.md](../SKILL.md) at the repository root. Technical name: aaa. Display name and command: @@@.

1. Edit SKILL.md; keep the short fallback in SHORTCUT.txt aligned with its essential rules.
2. Update the six landing guides if setup or public behavior changes.
3. Bump VERSION and add release notes to CHANGELOG.md.
4. Run `python scripts/build_release.py`. It validates the package, regenerates the full TXT and builds deterministic files in dist/.
5. Save the reviewed source to main, including the generated aaa-instructions.txt.
6. Run **Actions → Publish release → Run workflow**. Verify the new release assets before announcing it.

The skill ZIP contains only SKILL.md, agents/openai.yaml and LICENSE inside aaa/. It has no plugin manifest. The release offers one ZIP, one standalone SKILL.md, the identical plain instruction body and SHA256SUMS.txt. Source archives are provided by GitHub.

Existing releases must not be overwritten. Manual imports and saved text do not update themselves. Users can choose Watch → Custom → Releases for notifications.

If Actions cannot run, publish the same verified dist files manually, targeting the exact reviewed commit. Never call a local build a published release. Keep previous versions for rollback. Source path changes are documented in [MIGRATING.md](MIGRATING.md).
