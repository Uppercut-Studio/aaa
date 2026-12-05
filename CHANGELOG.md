# Changelog

## 2.3.2 - 2026-12-04

- Updated the OpenAI directory display name and conversation starter for listing validation.
- Added a dedicated Claude directory bundle with a distinct plugin ID, a listing README, and the existing mascot pixels.
- Both directory packages use the same skill instructions and keep the `@@@` trigger.

## 2.3.1 - 2026-12-04

- Refined the mascot: replaced the leg-like shapes with a continuous snail body and joined the turquoise @ into one continuous shell spiral.
- Updated the README and plugin icon through their shared asset. Skill instructions and installation routes are unchanged.

## 2.3.0 - 2026-12-04

- Added a square mascot icon and directory metadata for OpenAI and Claude plugin importers.
- Added public terms, five localized listing translations, review prompts and honest publication status.
- Kept the stable aaa identity, canonical skill and minimal skill-only ZIP unchanged.
- Builder validates icon dimensions, both manifests and public submission contents. Directory review and verified publisher identity remain separate steps.

## 2.2.0 - 2026-12-04

- One combined aaa.zip now contains both Agent Skills and Agent Plugins entry points, generated from a single canonical SKILL.md. A minimal aaa-skill.zip remains available for strict skill uploaders.
- Added the portable Agent Plugins 1.0 manifest and an explicit implicit-invocation setting. Stable package/skill ID remains aaa, display name @@@, publisher Uppercut Studio.
- Reworked all six landing pages with the existing mascot, one setup request and a table matching the visible importer. Add opening Plugin Creator is now handled directly.
- Public downloads include version and SHA-256 metadata. The builder verifies identical skill content in every entry point and refuses drift.
- Clarified updates, installed-versus-selected state and shortcut conflicts. @@@ is not a globally reserved command.
- Previous 2.1.0 archives remain historical; they are not the plugin-import download.

## 2.1.0 - 2026-11-30

- Standalone Agent Skill: canonical SKILL.md now lives at the repository root. Removed the plugin wrapper and plugin-specific manifest from the current source.
- One primary download: aaa.zip. Single SKILL.md and plain instructions remain available; no plugin or universal ZIP selection.
- Added a compact SHORTCUT.txt (under 1,500 characters) for supported saved instructions. It invokes the full skill when available and offers essential resumption behavior otherwise.
- Setup guidance prefers native skills, then saved instructions, then a clearly labeled chat-only fallback. No separate GPT or plugin is required.
- Corrected Claude setup to its documented Skills upload flow, added direct Gemini CLI repository install, and retained app-specific scope limits.
- Clarified command activation, model independence and the internal reading/input target. Guidance uses a light, adult tone.
- Existing imports require manual update; old releases are preserved. No all-host installation or universal trigger guarantee is claimed.

## Documentation update — 2026-11-30

- Rewrote all six landing guides around one example and one copyable chat-trial request, using lighter everyday language.
- Clarified that @@@ is instructions for an existing assistant, with no special model or additional API key. Kept host costs, context and activation limits visible.
- Moved the 30-second reading/input goal out of the main pitch; explicitly separated it from model speed or a task-completion deadline.
- Simplified AI link onboarding and moved detailed installation and research out of the first-use path.
- Recorded a synthetic review of 100 hypothetical profiles: 50 developers and 50 amateur vibecoders. These are editorial scenarios, not real-user evidence or 100 independent model trials.
- This is a documentation update. Published 2.0.0 packages and canonical task behavior are unchanged.

## 2.0.0 - 2026-11-29

- Public name is now **@@@**; technical skill ID, repository path and package filenames are **aaa**.
- Repository renamed with history and old-link redirects preserved. The changed technical ID requires the [1.x migration steps](docs/MIGRATING.md).
- English, Simplified Chinese, Hindi, Spanish and Standard Arabic guides share an easy language switch. Portuguese remains available as an extra.
- Arabic guide uses right-to-left layout. The same canonical multilingual instructions serve every package; language changes preserve the task and question count.
- Removed the former wordmark from current instructions. Updated installation, maintenance and shortcut guidance.
- Manual updates and optional GitHub release notices remain; no automatic cross-app installation or vendor-directory approval is implied.

## 1.2.0 - 2026-11-29

- Explicit multilingual rules: follow the user's language, localize questions and definitions, preserve the literal command, and honor a separate deliverable language.
- Language changes and interruptions preserve task decisions and the three-question budget.
- One canonical Agent Skills source now produces a root-level universal ZIP and an identical plain-text instruction export, alongside the existing skill, plugin and source packages.
- Documented native Gemini app/CLI installation, custom GPT instructions, account-dependent fallbacks and per-host updates. These are packaging/documentation checks, not proof of successful installation in every host.
- Redesigned RETOM@@@R masthead: three overlapping colored layers with depth and a language-neutral header.
- Two fresh multilingual behavior checks passed; all-language support and real-user completion time are not guaranteed.

OpenAI public-directory submission still awaits publisher identity verification. Releases remain public under Uppercut Studio's MIT license.

## 1.1.0 — 2026-11-29

- First interaction targets meaningful progress with about 30 seconds of reading and input: one decision, one tap or a few words, usually zero or one question.
- Previously explained concepts can be checked through a real project choice. Unfamiliar prerequisites still receive definitions inside the first dependent question.
- Learning checks share the three-question budget, accept uncertainty, and never block progress or become a separate quiz.
- Release automation, version history, and opt-in release notifications are documented. This does not add telemetry, automatic updates inside conversations, or background work to the skill.
- Added a visual identity, illustrated installation guide, and a persistent-instruction bridge for more reliable `@@@` activation, with quoted-command exclusions.

The timing target is a design goal, not a measured performance guarantee. OpenAI directory submission remains pending publisher verification.

## 1.0.0 — 2026-11-29

- Initial public release: brief context recovery, one question at a time, at most three per round, native widget preference, first-dependent-question definitions, and interruption recovery.
- MIT license; public source and installable archives by Uppercut Studio.
