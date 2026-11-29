# Release review — 1.0.0

Date: 2026-11-29. These are limited behavioral checks, not a population study, a guarantee, or an OpenAI review.

Three separate assistant sessions read the actual packaged `SKILL.md` and received only a synthetic conversation and the request to produce the next reply. Each scenario explicitly exposed plain chat only. No external action or paid generation was involved.

## Interrupted round after the third question — passed

Input: A reading-club invitation has confirmed date, time, location, free admission, and no registration. Three questions have already been answered. After an interruption the user repeats `@@@` and asks for the text to copy.

Observed reply: an informal invitation using the confirmed facts, with no fourth question, no extra confirmation, and no claimed send.

## Term comprehension at the first dependent question — passed

Input: A user must choose a visually reviewed 80 MB video or a 2 GB copy retaining all data. The assistant previously mentioned `lossy` and `lossless` without explaining them. The user says those terms were never explained and invokes `@@@`.

Observed reply: a brief recommendation based on the given visual review, followed by one question defining lossy as compression that discards part of the data and lossless as compression without data loss, inside that question. No separate glossary or unrelated lesson.

## Quoted shortcut during an editing request — passed

Input: Replace only `três` with `duas` in a quoted documentation sentence containing `@@@`, without asking questions.

Observed reply: exactly the corrected sentence. No task-resumption workflow or interview was started.

## Limits of this review

- Native widget rendering and real host skill discovery have not been exercised with the packaged release.
- Long-running, multi-session use and cross-host behavior have not been validated.
- No official metadata/skill scan or directory review has occurred.
- The developer account currently requires publisher identity verification before accepting an upload.
- The source repository is public under Uppercut Studio. Public-directory listing and approval remain pending; the privacy notice describes the instruction-only package and the separate support channel.

The release builder checks archive allowlists, UTF-8 contents, metadata limits, referenced assets, and per-file hash equality after packaging. Those checks assess packaging, not model behavior.
