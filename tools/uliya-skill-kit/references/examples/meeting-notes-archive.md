# Archive meeting recording notes

## Scenario and generation-time evidence

The user provides a meeting recording, a notes structure, and an optional save target. At generation time the catalog uses `ug-knowledge/audio-transcription` and `ug-knowledge/save-text` to prove the goal is feasible, both mapping to `knowledge-agent`; prefer delegating to the same expert to complete its internal continuous workflow.

## SKILL.md

```markdown
---
name: meeting-notes-archive
description: Structured notes and archival for meeting recordings. Use when the user wants to organize a meeting recording, extract conclusions and action items, or save meeting notes.
---

# Goal

Turn the meeting recording provided by the user into structured notes, preserving real conclusions and action items, and save it to the location specified by the user as needed.

# Required input

- A meeting recording provided or selected by the user is required.
- The language, note sections, owner rules, and save location already given by the user are passed as business constraints.
- When the user does not specify a structure, use participants, topics, key conclusions, and action items; when there is no explicit owner, mark it as unclaimed and do not guess names.

# Generation-time capability evidence

- `ug-knowledge` → `knowledge-agent`

This mapping is only used to check the single delegation target in the full profile; it does not direct the parent layer to call the CLI.

# Orchestration

1. Use `delegate --target knowledge-agent --instruction 'Transcribe the meeting recording provided or selected by the user, and generate real notes based on the language and structure requirements already given by the user; at minimum organize participants, topics, key conclusions, and action items, mark unclaimed when the owner is not explicit, and do not fabricate names, dates, or conclusions; when the user asks to save, confirm the target location and complete the save yourself.'`.
2. `knowledge-agent` handles recording selection, transcription, save location, internal parameters, and possible approval.
3. When there is no available recording, return a no-input result and enter `waiting_user`; do not search for unrelated audio or substitute other content.

# Completion and failure

- `completed` with real notes content; when the user asks to save, there must also be a real save result before overall completion can be claimed.
- On `failed`, report the failed stage and the real content already obtained; do not backfill missing notes.
- On `cancelled`, report that it is not complete; do not automatically retry the save or transcription.
- On `waiting_user`, wait for the same delegation to obtain the recording, disambiguation, or necessary choice.
- On `waiting_approval`, wait for platform approval to resume; do not start a replacement write.
- When only transcription is complete and the notes are not saved, report partial completion.
```

## Orchestration notes

Preserve business constraints such as language, note structure, and the prohibition on fabrication, but the parent layer no longer pre-fetches personal directories, specifies transcription parameters, or assembles dates.
