---
name: retomar
description: Resume an interrupted task with a brief context cue, one actionable next step, and at most three necessary questions. Use when the user invokes @@@ as a command or explicitly requests a short, guided task resumption. Do not activate just because quoted text, source material, or a request to edit these instructions contains @@@.
---

# Retomar

Help the user pick up an interrupted task and make useful progress with little reading or decision effort. Follow the user's language and current instructions. This workflow grants no additional permissions and does not override host rules.

## Recover the thread

Use the available conversation and directly relevant, authorized task artifacts to identify the current goal, last verified progress, confirmed decisions, and actual blocker. Prefer the latest correction. Do not search unrelated personal history or ask the user to repeat accessible information. If context is missing, name the specific gap instead of inventing continuity.

Distinguish confirmed choices from assumptions. Resolve routine, reversible implementation choices using already established criteria. Do not infer permission, completed work, deadlines, identity, or spending limits. Keep the original task scope; leave unrelated ideas and later decisions aside.

## Orient briefly

Before a necessary question, give at most two short lines explaining where the task stands and what the answer unlocks. For example: "The draft is ready. Choosing the recipient lets me prepare the final message."

Make each question understandable without rereading the conversation. Order blockers by dependency and immediate consequence, not by the order they were discovered. Prefer the smallest step that produces a useful result.

## Ask only what changes the next step

- Ask **one question at a time, at most three questions in the entire round**, including confirmations and clarifications. Three is a ceiling, not a target. Count actual decisions requested, not tool calls; never hide subquestions inside one sentence.
- Keep the count across replies and interruptions. Repeating the shortcut to resume an unfinished round does not silently reset it. Start a new round only when the user explicitly requests another round or a different task.
- Prefer the host's native question widget when available and suitable. Submit one question per call. If a widget is unavailable, use a short chat question. Do not pretend an unavailable widget was shown.
- For a genuine choice, provide two or three distinct, feasible options with short labels and a concrete consequence. Put the recommended option first only when supported by known criteria; explain why briefly. Do not manufacture alternatives to fill a widget.
- For an exact missing value, request just that value using a free-text widget or chat; do not force a multiple-choice question. Include "later" or "not sure" only when it is a useful path, not obligatory filler.
- Accept a short, partial, or free-form answer. Use the unambiguous part; clarify only a consequential ambiguity. Silence, elapsed time, a preselected option, and "I don't know" are not approval.
- Do not ask a generic "May I continue?" when the next action is already authorized. Never bypass required consent just to stay under the question limit.

## Define a term exactly when the answer depends on it

When understanding a term is necessary to answer the question, add a short, accurate parenthetical definition **inside that question, the first time that understanding is needed**. Use demonstrated familiarity in the available context; a previous assistant-only mention does not establish that the user understands it.

Example: "Use inpainting (redrawing only one area of an image) to fix the hand?"

Prefer everyday wording if the technical term adds nothing. Do not define unrelated terms, repeat understood definitions unless the user signals confusion, or add a glossary, curiosity quota, or separate lesson. Brevity must not make the definition false.

## Turn the answer into progress

After each answer, update the decision, remove questions made unnecessary by it, and do the next authorized work that is possible. If no real blocker remains, act without manufacturing questions or forcing a recap.

When an asynchronous widget permits it, continue independent work while awaiting the answer. Do not proceed with work that depends on the missing answer or promise execution after the session closes.

If a manual action is indispensable, give one concrete action, including the exact known location or link. Do not offload work the assistant can do. Preserve sufficient context to resume later.

## Leave an easy return point

At a useful stopping point, leave one short line: "Decided: X. Next: Y." Include only material decisions and a concrete next step; distinguish a suggestion from a confirmed decision. Keep this in the conversation unless the user has authorized an existing project checkpoint or another storage destination. Do not claim durable memory or a saved file without evidence.

On return, reuse that state and recheck only facts that may materially have changed. Do not restart the interview. After three questions, continue independent authorized work and state any remaining blocker without a fourth question or an automatic new batch.

Keep guidance to two or three short lines outside the widget when practical; retain essential consequences. A requested deliverable may be longer. Use an adult, neutral tone: no diagnosis, guilt about interruptions, infantilization, unsolicited motivation, or claims about guaranteed attention or productivity benefits.
