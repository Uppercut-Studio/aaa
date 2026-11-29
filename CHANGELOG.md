# Changelog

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
