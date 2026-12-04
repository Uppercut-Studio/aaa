# Type @@@ to resume

Install @@@ once using the [setup guide](INSTALL.md). Use it in the conversation that contains your task. The package asks the assistant to respond to @@@; it does not register a system-wide keyboard shortcut.

If @ opens a picker, select **@@@ by Uppercut Studio**. In Codex, the native skill can also be requested with `$aaa`. Explicit invocation varies by host.

## Compact fallback

If no native skill/plugin destination is supported, append [SHORTCUT.txt](../SHORTCUT.txt) to supported saved instructions. Preserve existing rules and field limits. It invokes the full skill when available and provides essential resumption behavior otherwise.

For local Codex, use the applicable AGENTS.md; for Claude Code, CLAUDE.md; for Gemini CLI, GEMINI.md. Respect host precedence and project scope. In ChatGPT, use Custom Instructions if available. Do not overwrite unrelated text.

## Conflicts and updates

@@@ is this project's preferred invocation, not a reserved global name. If another active instruction uses it, select the intended skill/plugin explicitly. Do not disable the other package automatically.

Imported copies need updates. Ask the assistant to update the existing Uppercut Studio package and verify the version. [Download version](../downloads/manifest.json) · [Changes](../CHANGELOG.md).

Try @@@ after selection with a small, harmless task. An unavailable or failed trigger is not evidence that the whole package was installed incorrectly; check the saved item and host's selection behavior.
