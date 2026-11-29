# Maintain @@@

Public name: **@@@**. Repository and technical ID: `aaa`. Version 2.0.0 renamed the former package; preserve its history and document migrations.

1. Edit the canonical `plugin/skills/aaa/SKILL.md`.
2. Update all six README editions together: English, Chinese, Hindi, Spanish, Arabic and Brazilian Portuguese.
3. Bump `plugin/plugin.json` and add that version to CHANGELOG.md.
4. Run `python scripts/build_release.py` and relevant behavior checks.
5. Save the reviewed changes to main, then select **Actions > Publish release > Run workflow**.
6. Verify success and all release files before announcing.

The workflow publishes the exact selected commit. Existing releases are not overwritten. Use patch versions for corrections, minor versions for compatible additions, major versions for incompatible behavior. Keep earlier versions available for rollback.

The plain TXT export must remain the exact canonical instruction body and fit the project's 8000-character budget. The universal ZIP places SKILL.md at its root; the skill ZIP contains a named folder. All exports are UTF-8.

OpenAI directory submission and updates require their own publisher verification and review. GitHub releases do not update the directory or users' imported copies automatically. Users can opt into **Watch > Custom > Releases**.

See [language scope](LANGUAGES.md), [release evidence](../REVIEW.md) and [license](../LICENSE).
