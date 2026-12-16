# Query monitor events in a specified time range

## Scenario and generation-time evidence

The user provides a time range and optional monitoring conditions. At generation time the catalog uses `ug-surveillance/event-timeline` to prove the goal is feasible, and maps the workflow to `security-monitor-agent`; the generated Skill does not call that CLI directly.

## SKILL.md

```markdown
---
name: monitor-event-query
description: Use when the user needs to query monitoring events within a specified time range, optionally filtered by camera, location, or event conditions.
---

# Goal

Return real monitoring events that match the user's time range and filter conditions.

# Required input

- The start time and end time must be provided.
- Clarify with the user first when the meaning of the time or the time zone would change the range.
- Pass cameras, locations, event types, and result limits as constraints only when the user has already provided them.

# Generation-time capability evidence

- `ug-surveillance` → `security-monitor-agent`

This mapping is only used to check the single delegation target in the full profile; it does not direct the parent layer to call the CLI.

# Orchestration

1. Delegate to `security-monitor-agent`, with an instruction that includes the user's time range, existing filter conditions, the requirement not to expand the range, and the requirement to return real event results.
2. Use `delegate --target security-monitor-agent --instruction 'Query real monitoring events within the user-specified time range, and preserve the camera, location, event type, and result limit already given by the user; do not expand the time or filter range, do not substitute similar events, and explicitly return an empty result when there is no match.'`.
3. Camera IDs, time conversion, and internal Action parameters are queried or clarified by the monitoring expert; the parent layer does not guess.

# Completion and failure

- When `completed` and the result contains real query facts, return the events or an explicit no-match result to the user.
- When `failed` or `cancelled`, report that the query was not completed; do not fabricate events or relax conditions.
- When `waiting_user` or `waiting_approval`, wait for the same delegation to resume; do not start a replacement query.
- When the result lacks verifiable monitoring-event facts, do not claim the query is complete.
```

## Orchestration notes

This is a single-expert read-only query. The parent layer only accepts the business result of the delegation and does not read the child expert's internal CLI envelope.
