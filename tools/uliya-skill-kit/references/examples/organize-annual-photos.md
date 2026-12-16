# Organize photos from a specified year by month

## Scenario and generation-time evidence

The user specifies a year and an optional photo range. At generation time the catalog uses `ug-photo/timeline` to prove the goal is feasible and maps the workflow to `photo-agent`; approval and internal Action completion judgment are handled by the photo expert.

## SKILL.md

```markdown
---
name: annual-photo-timeline
description: Use when the user needs to organize photos from a specified year into timeline groups by month in Uliya.
---

# Goal

Organize the target photos of a specified calendar year into timeline groups by month.

# Required input

- The target calendar year must be provided.
- Pass people, albums, directories, locations, or file types only when the user asks to narrow the scope.
- Do not pre-collect photo IDs, album IDs, or internal Action parameters at the parent layer.

# Generation-time capability evidence

- `ug-photo` → `photo-agent`

This mapping is only used to check the single delegation target in the full profile; it does not direct the parent layer to call the CLI.

# Orchestration

1. Explain to the user that the target year, scope, and organization are a task that may change how albums are organized.
2. Use `delegate --target photo-agent --instruction 'Organize real photos by the user-specified year and photo range, strictly using the month grouping method requested by the user; do not expand the photo range, do not guess the target location; explicitly return an empty result when there are no matching photos, and follow platform approval before any write.'`, with the instruction preserving the year, scope, grouping method, and the constraint not to expand the range.
3. `photo-agent` handles photo queries, internal parameters, and workflow approval.

# Completion and failure

- Claim completion only when `completed` and the result contains a real organization result.
- When `waiting_approval`, wait for the same delegation to resume; do not treat conversational consent as platform approval.
- When `waiting_user`, wait for the information the photo expert needs; do not redo the work in parallel.
- When `failed` or `cancelled`, report that it is not complete; when partially complete, report the organized and unorganized ranges separately.
```

## Orchestration notes

This is a single-expert state-changing workflow. The parent layer does not bypass the photo expert to handle the CLI, approval, or completion evidence directly.
