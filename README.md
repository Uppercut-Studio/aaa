# Retomar

Pick up where you left off.

A small, instructions-only skill by **Uppercut Studio** for returning to an interrupted task. It recovers available context, preserves confirmed decisions, and focuses on one useful next step.

[Português](README.pt-BR.md)

## What it does

- Brief orientation, without recapping the entire project.
- One question at a time; at most three questions per round.
- Native question widgets when available, with a plain-chat fallback.
- A short definition inside the first question that depends on an unfamiliar term.
- A concrete return point after an interruption, without pretending to have permanent memory.

## Use

Select Retomar in a host that supports skills, or invoke `$retomar` where that syntax is supported. Then ask: "Help me pick up where we left off."

The text shortcut `@@@` is recognized only when the host has loaded or can discover these instructions. It is not a registered global keyboard shortcut. If it is not recognized, invoke Retomar by name first.

The skill answers in your language. No account connection, server, API key, or additional paid integration is included. The host's own subscription, tool availability, permissions, and usage costs still apply.

## Installation and publication

The portable plugin is in `plugin/`. The standalone skill is in `plugin/skills/retomar/`.

Download [version 1.0.0](https://github.com/Uppercut-Studio/retomar/releases/tag/v1.0.0): use `retomar-skill-1.0.0.zip` for skill upload. The plugin ZIP is the package prepared for the OpenAI publication portal; the source ZIP contains the editable project. Checksums are included in the release.

For hosts that accept skill folders, install that complete folder using the host's supported skill installation workflow. For eligible ChatGPT accounts with skill uploading, use Plugins → Skills → Add → Upload from your computer and select the standalone skill ZIP.

**Publication status:** prepared for submission; not yet uploaded, reviewed, approved, or listed in the OpenAI public directory. A publisher identity must be verified before the portal accepts the upload. No official directory link is available yet.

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
