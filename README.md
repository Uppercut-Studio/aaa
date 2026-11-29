![Retomar — retome de onde parou](docs/brand/banner.png)

# Retomar

Pick up where you left off.

A small, instructions-only skill by **Uppercut Studio** for returning to an interrupted task. It recovers available context, preserves confirmed decisions, and focuses on one useful next step.

[Português](README.pt-BR.md)

[Download](https://github.com/Uppercut-Studio/retomar/releases/latest) · [Installation with screenshots](docs/INSTALL.md) · [Enable @@@](docs/SHORTCUT.md) · [What's new](CHANGELOG.md)

## What it does

- Brief orientation, without recapping the entire project.
- One question at a time; at most three questions per round.
- Native question widgets when available, with a plain-chat fallback.
- A short definition inside the first question that depends on an unfamiliar term.
- A concrete return point after an interruption, without pretending to have permanent memory.
- A first interaction designed for about 30 seconds of reading and input, usually zero or one question.
- A short application of a previously explained concept when it helps the actual project decision; no separate quiz or learning gate.

## Use

Select Retomar in a host that supports skills, or invoke `$retomar` where that syntax is supported. Then ask: "Help me pick up where we left off."

The text shortcut `@@@` is recognized only when the host has loaded or can discover these instructions. It is not a registered global keyboard shortcut. If it is not recognized, invoke Retomar by name first.

The skill answers in your language. No account connection, server, API key, or additional paid integration is included. The host's own subscription, tool availability, permissions, and usage costs still apply.

## Installation and publication

The portable plugin is in `plugin/`. The standalone skill is in `plugin/skills/retomar/`.

Download the [latest published release](https://github.com/Uppercut-Studio/retomar/releases/latest): choose its `retomar-skill-VERSION.zip` for skill upload. The plugin ZIP is prepared for the OpenAI publication portal; the source ZIP contains the editable project. Checksums accompany each release. Source on main can be newer than the latest successfully published package.

For hosts that accept skill folders, install that complete folder using the host's supported skill installation workflow. For eligible ChatGPT accounts with skill uploading, use Plugins → Skills → Add → Upload from your computer and select the standalone skill ZIP.

**Publication status:** prepared for submission; not yet uploaded, reviewed, approved, or listed in the OpenAI public directory. A publisher identity must be verified before the portal accepts the upload. No official directory link is available yet.

## Updates and notifications

Users: on this repository choose **Watch → Custom → Releases** and save. GitHub notification delivery follows your account settings. This is opt-in; installing Retomar does not subscribe anyone. Download each new skill ZIP and use your host's supported update/replace workflow; manual ZIP installs do not self-update. Start a new conversation if the host still has the old instructions loaded. The changelog explains what changed; previous releases remain available for rollback.

Maintainers: edit the skill, increment `plugin/plugin.json` version, and add that version to [CHANGELOG.md](CHANGELOG.md). Run the local builder and relevant behavioral checks before saving to main. Choose **Actions → Publish release → Run workflow** to validate, build, tag that exact commit, and publish the ZIPs. It leaves existing releases untouched. **Actions → Publish release → Run workflow** can retry the current version. Check the successful run and actual release before announcing it. GitHub Actions must be enabled and permit the workflow's release write permission.

Use patch versions for corrections, minor versions for compatible behavior additions, and major versions for incompatible workflow changes. Never silently replace a published ZIP. OpenAI directory updates still require uploading the new plugin package and the applicable review; GitHub publication does not update that directory or installed copies automatically.

## Reproduce a release

Run `python scripts/build_release.py`. It validates the package's local submission constraints, checks paths and assets, and creates deterministic ZIPs and SHA-256 hashes in `dist/`. The skill frontmatter can additionally be checked with OpenAI's skill-creator `quick_validate.py`.

Local checks do not replace the portal's security scans, eligibility checks, or human review. Behavioral cases and observed results live in `REVIEW.md`; they are excluded from the installable plugin.

For updates, change the appropriate version, rerun checks and behavioral cases, upload a new ZIP to the same portal plugin, and publish only after the applicable checks/review. Do not change its stable `retomar` identifier for routine updates.

## Privacy and support

See [Privacy](PRIVACY.md). Contact: rodrigo@uppercut.studio. Please send minimal, redacted examples when reporting a problem.

## License and contributions

[MIT](LICENSE), copyright 2026 Uppercut Studio. Reuse and modification are welcome with the copyright and license notice retained. Report reproducible problems or propose changes through this repository's issues and pull requests. Do not post private conversation history in public issues.

## Official references

- https://developers.openai.com/plugins/build/skills
- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/deploy/submission
- https://developers.openai.com/plugins/plugin-guidelines

Built for compatible skill hosts. No endorsement, verification badge, directory approval, or ranking is claimed.
