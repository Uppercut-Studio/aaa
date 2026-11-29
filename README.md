![RETOM@@@R — three layers, one next step](docs/brand/banner.png)

# Retomar

**Pick up where you left off. Type `@@@`.**

One small, multilingual skill by **Uppercut Studio**: recover the thread, preserve decisions, take the next useful step.

[Download the latest release](https://github.com/Uppercut-Studio/retomar/releases/latest) · [Install: Claude / ChatGPT / Codex / Gemini](docs/INSTALL.md) · [Português](README.pt-BR.md)

## Start here

1. Choose your app in the [illustrated installation guide](docs/INSTALL.md).
2. Enable Retomar and give it a task or use the existing conversation.
3. Send `@@@`. It should offer useful progress, usually with zero or one question.

For more reliable punctuation-only activation, add the short [`@@@` instruction bridge](docs/SHORTCUT.md). If the app intercepts `@` or does not discover the skill, select Retomar in its skill picker first.

## One skill, several installation paths

| App | Package / method |
| --- | --- |
| Claude | Import the skill ZIP; instructions fallback if skill import is unavailable |
| ChatGPT / Work | Import the skill ZIP where enabled |
| Custom GPT | Paste the generated instructions into **Instructions**, not just Knowledge |
| Codex terminal / IDE | Put the skill folder in `.agents/skills/retomar/` |
| Gemini app | Import `SKILL.md` or the universal ZIP through **Customize > Skills** |
| Gemini CLI | Install the skill directory or use the documented command |
| Other assistants | Paste the generated instructions into a supported instruction field or the current chat |

All packages derive from the same [canonical SKILL.md](plugin/skills/retomar/SKILL.md), using the open [Agent Skills format](https://agentskills.io/specification). The universal ZIP places `SKILL.md` at its root; the skill ZIP provides a `retomar/` folder. The plain-text export contains the exact same instruction body, without YAML metadata. The plugin ZIP is for compatible plugin hosts and the OpenAI publication portal.

**Portable instructions do not mean one universal installer.** Menus, account eligibility, permissions, widgets and model behavior differ. Native installation has not been completed and tested end to end in every host; see [validation evidence](REVIEW.md).

## Less friction after an interruption

- Brief context and one useful next step.
- One question at a time; at most three per round, including confirmations.
- Native question widgets when available, short chat otherwise.
- Unfamiliar terms explained inside the first question that depends on them.
- A real project choice can check a previously explained concept; no separate quiz.
- First interaction designed for about 30 seconds of reading/input, not guaranteed response time.
- A short return point when work pauses.

Replies follow your language, including questions, definitions and options. A language switch preserves the task and question count. The skill can separately honor the requested language of a deliverable. Language quality depends on the host model; no claim of testing every language is made.

`@@@` is an instruction alias, not a global keyboard shortcut. It needs loaded or discoverable instructions and available task context. Installing it in one app does not install it in other accounts.

## Updates

On GitHub, choose **Watch > Custom > Releases** for optional notifications. Download each new version and replace/update Retomar through your app. For a custom GPT or older Gem, replace its instruction text. Manual imports do not update themselves. Keep personal additions separately so they survive replacement. Previous releases remain available for rollback.

Maintainers: edit the canonical skill, bump `plugin/plugin.json`, add a [changelog](CHANGELOG.md) entry, run `python scripts/build_release.py` and appropriate behavioral checks, then save the source to main. Use **Actions > Publish release > Run workflow**. The workflow builds, tags and publishes that exact revision without overwriting an existing release. Check the successful run and actual assets before announcing.

Use patch versions for corrections, minor versions for compatible additions and major versions for incompatible changes. OpenAI directory updates need their own submission/review; publishing here does not update that directory.

## Origin and publication

Retomar was built from Rodrigo da Costa's existing personal `@@@` shortcut and substantially rewritten into this portable skill. It was not found as a preexisting installed Retomar product, nor copied from another public skill.

This is the official **Uppercut Studio source and release repository**, under MIT. **OpenAI public-directory submission is still pending publisher identity verification.** A public GitHub release is not approval or endorsement by OpenAI, Anthropic or Google.

## Privacy, support and license

Instructions only: no server, telemetry, account connection or additional API key. The host's own subscription, tools and usage costs still apply. No permanent memory, closed-session background work or guaranteed productivity. See [Privacy](PRIVACY.md).

[MIT license](LICENSE), copyright 2026 Uppercut Studio. Report problems through this repository's issues or rodrigo@uppercut.studio, using minimal examples without private conversation history.
