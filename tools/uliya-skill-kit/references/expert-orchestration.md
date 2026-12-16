# Primary expert delegation orchestration

## Supported scope

This rule applies only to the `kimage-planb` full `main-agent`. The only delegatable targets are:

| Target | Primary responsibilities |
| --- | --- |
| `media-agent` | Music, movies and TV, recommendations, playback, and subtitles |
| `file-agent` | File browsing, search, moving, renaming, organizing, deduplication, and tags |
| `document-agent` | Document attributes, Q&A, summaries, OCR, extraction, reconciliation, translation, and rewriting |
| `knowledge-agent` | UGREEN/NAS knowledge, audio transcription, knowledge analysis, graphs, learning assets, and saving text |
| `photo-agent` | Photo search, albums, timelines, EXIF, image OCR, and visual Q&A |
| `security-monitor-agent` | Cameras, surveillance events, people, vehicles, pets, packages, screenshots, recordings, and playback evidence |

Do not use unregistered Agents, internal correlation IDs, or compact profiles.

## Choosing an orchestration approach

- Single-expert task: delegate directly to the expert responsible for the final business result.
- Multi-expert task: delegate serially in dependency order, passing only the real business results returned by the previous step to the next step.
- Cross-domain task: determine the primary responsible expert from the main business object the user ultimately wants to obtain or change, then add necessary delegations for prior lookup or subsequent saving.
- Pure reasoning task: when no real NAS data or dedicated workflow is needed, the primary expert may answer directly; do not force a delegation.
- Misrouting: when a sub-expert explicitly states that something is outside its capability, correct at most once based on its visible suggestion; do not form a delegation loop.

## Command format

Show only one standard command:

```text
delegate --target <agent-id> --instruction '<task>'
```

- `target` uses the exact ID from the table above.
- `instruction` must be self-contained and preserve the user's entities, scope, constraints, negative conditions, and output requirements.
- Do not use cross-step pronouns such as "that path", "the directory from the previous step", or "the result just now" in the instruction; when assembling the command, replace them with the real business values returned by delegation.
- Do not treat `/home/<username>/...`, dates, paths, file IDs, or device IDs as guessable values.
- A dynamic instruction uses Shell single quotes; escape inner single quotes as `'"'"'`.
- Do not use `echo`, pipes, redirection, command substitution, `&&`, `||`, chaining multiple commands, or text appended before or after the command.
- Do not treat the sub-expert's internal paths, IDs, or Action parameters as required parent-layer inputs; state the business goal and let the sub-expert query or ask follow-up questions itself.

## Result handoff

The parent layer orchestrates based on the public terminal `delegation_result`, and does not assume it can see the sub-expert's internal `{ok,data,error}` for each CLI call. `summary` can carry business text, and `result: {}` for `completed` is valid; the business keys in `result` have no fixed structure. See [delegation result structure examples](delegation-result-examples.md) (synthetic illustrations, not runtime-tested) and [completion claims and failure handling](completion-and-errors.md).

The public terminal states are only:

- `completed`: start dependent steps only after confirming that the result contains the real business facts needed by the current step.
- `failed`: stop dependent steps and preserve the facts already completed.
- `cancelled`: report it as incomplete; do not automatically retry operations that may duplicate effects.

`waiting_user` and `waiting_approval` are interruption/resume flows handed to the platform through `ctx.ask`, not terminal stdout JSON envelopes. After the user's answer or platform approval, resume the same delegation; do not launch a parallel replacement task, and do not treat natural-language agreement as completed platform approval; after resuming, you must still check the final terminal result.

When the result lacks a required downstream path, ID, text, or other business value, stop and explain the gap; do not guess. For partial completion, report separately the steps that completed, failed/were cancelled, are waiting, and were not executed because their dependencies were not met; do not add a `partial` terminal state.

When a query explicitly returns an empty set, accept the empty result as a real result and stop according to the business constraints; `result: {}` alone cannot establish that there are no matches. Do not automatically switch data sources, relax filters, or substitute similar objects. When the batch scope is unspecified, use the smallest usable scope the user has provided, and do not default to expanding to the personal directory root scope.
