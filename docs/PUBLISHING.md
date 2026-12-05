# Official directory publication

Package version 2.3.2 uses **Uppercut Task Resume** as the directory name and **Uppercut Studio** as the publisher. The skill ID is `aaa` and the trigger is `@@@`.

## Current status

| Destination | Status |
| --- | --- |
| Public GitHub source and downloads | Versioned installation packages |
| Owner's ChatGPT plugin | Private installation; not a public directory listing |
| OpenAI directory (ChatGPT and Codex) | Uppercut Studio verified and 2.3.1 uploaded as a draft. The portal currently blocks skills-only review requests. |
| Claude directory | Dedicated source folder prepared for portal validation. |

Directory search visibility begins only after provider approval and publication. There is no global ownership of the characters @@@. The package keeps the same ID across updates; resolve shortcut conflicts without replacing the user's other instructions.

## Upload package

Use [aaa.zip](https://github.com/Uppercut-Studio/aaa/raw/refs/heads/main/downloads/aaa.zip). It contains the square PNG mascot, Agent Plugins manifest, Claude manifest and the identical canonical skill. The minimal skill ZIP remains for skill-only uploaders.

The public ZIP is built from public repository source. Do not export the owner's private installation as a public submission: a host may rewrite publisher metadata to the personal account.

## OpenAI: ChatGPT and Codex

Follow the [official submission guide](https://developers.openai.com/plugins/deploy/submission):
1. Open Plugins in the developer dashboard using the intended organization/project.
2. Complete business verification and select **Uppercut Studio** as the verified developer identity.
3. Upload aaa.zip. Check the imported icon, description, support, privacy and terms links.
4. Confirm all countries supported by the directory. The owner selected worldwide availability; countries is an explicit empty array in the ZIP.
5. Review the declarations, submit, and publish after approval.

This is a skills-only package: no MCP server, credentials, reviewer account or MCP demo is needed. Review prompts are included. No paid transactions are offered. Host subscription costs are separate. Localized metadata is bundled; whether it appears in directory UI depends on provider support.

## Claude

Open the [official submission portal](https://claude.ai/directory/manage/new) and choose Plugin bundle. Use this public GitHub repository and set the plugin path to `directory/claude`. The directory plugin ID is `uppercut-task-resume`. The release builder copies the canonical `SKILL.md` byte for byte into this folder. It copies the mascot pixels from `assets/icon.png` for the directory icon, and the original PNG retains its C2PA provenance. The folder’s README links to the public policy and support pages.

[Claude manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference) · [Official publication overview](https://claude.com/resources/articles/build-plugins-for-claude)

## Validation and remaining work

- Builder checks versions, image dimensions, package paths, public manifests, checksum integrity and identical skill content.
- The package has no .app.json, Apps SDK dependency, MCP process or executable hooks.
- Review prompts are examples, not a claim that live model trials passed.
- Claude CLI validation and fresh installation in every host have not been run here.
- Legal attestations and directory review remain pending. Worldwide availability has been selected by the owner.
- Rebuild on each version change and commit the generated downloads and Claude folder. Upload the ZIP as a new version of the existing OpenAI draft. Claude reviews the updated folder from its tracked branch. Manual imports require an update.
- GitHub Releases may lag the versioned downloads; watch Releases only for notifications of actual published releases.

The package's terms describe the already selected MIT license and host boundaries. They do not add a separate subscription or payment agreement.
