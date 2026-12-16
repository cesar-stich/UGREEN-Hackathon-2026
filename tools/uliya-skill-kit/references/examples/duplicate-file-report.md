# Duplicate file cleanup report

## Scenario and generation-time evidence

The user specifies the smallest scan scope and the report save target. At generation time the catalog uses `ug-filemgr/scan-dedupe` and `ug-knowledge/save-text` to prove the scan and save goals are feasible, mapping them to `file-agent` and `knowledge-agent` respectively; the parent layer does not directly choose Actions or parameters.

## SKILL.md

```markdown
---
name: duplicate-file-report
description: Report on duplicate file occupancy and retention suggestions. Use when the user wants to inventory duplicate files, see reclaimable space, or save read-only cleanup suggestions.
---

# Goal

Generate a duplicate file report within the smallest file scope specified by the user, listing real duplicate groups, occupied space, and retention suggestions, and save it as needed; do not delete or move files.

# Required input

- Provide a scan scope the user can understand; do not expand to the root of personal directories without explicit authorization.
- Provide whether to save the report and the target location requested by the user.
- Internal path resolution, scan parameters, and save parameters are handled by the responsible child experts.

# Generation-time capability evidence

- `ug-filemgr` → `file-agent`
- `ug-knowledge` → `knowledge-agent`

These mappings are only used to check the single delegation target in the full profile; they do not direct the parent layer to call the CLI.

# Orchestration

1. Use `delegate --target file-agent --instruction 'Scan duplicate files read-only within the smallest file scope specified by the user, and return real duplicate groups, identifiable information for each file, and reclaimable space; do not delete, move, generate a deletion plan, or expand the scan scope; explicitly return an empty result when there is no match.'`.
2. When the scan result is empty, report truthfully and stop; do not switch to similar data, do not expand the scope, and do not generate an empty report.
3. Only when the scan is `completed` and the user asks to save, pass the real report content returned by the scan and the user's target location to `delegate --target knowledge-agent --instruction 'Save the already-confirmed real duplicate file report content to the user-specified location; preserve the read-only conclusion and the no-deletion constraint, and when the target location is unavailable, return truthfully and do not guess a personal path.'`.

# Completion and failure

- When the scan is `completed` and returns real duplicate groups or an explicit empty result, report the actual conclusion.
- When `failed` or `cancelled`, stop dependent steps and do not start another scan or save.
- When `waiting_user`, wait for the same delegation to obtain the necessary scope or save choice.
- When `waiting_approval`, wait for platform approval to resume; do not treat conversational confirmation as completed approval.
- When the scan is complete but saving is not complete, report partial completion and do not describe it as fully saved.
```

## Orchestration notes

Preserve the colleague version's lessons of "read-only report, conservative scope, stop on empty result", while the child experts handle internal Actions, parameters, and path handling.
