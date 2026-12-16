# Capability feasibility and expert ownership rules

## Fixed workflow

```text
Understand the user's goal
→ Select CLI/Action from capability-catalog.json as feasibility evidence
→ Read the single-valued agent of the candidate CLI
→ Use that full profile's unique sub-expert as target
→ Split delegate steps along expert boundaries
→ Let the sub-expert handle CLI, parameters, approval, and completion judgment in its own workflow
```

## Choosing capability evidence

1. Search `data/capability-catalog.json` by domain, CLI, Action name, or description.
2. Read only the records actually needed for the current goal.
3. Use exact CLI/Action names; do not complete them from memory or invent aliases.
4. Read parameters, effect, approval, requirements, and completion evidence to judge whether the goal is feasible and to identify risks and waiting states that may exist inside the sub-expert.
5. If no public capability satisfies a required step, explain the gap and stop the related design.

These records do not authorize the primary expert or the generated Skill to invoke a CLI. The actual CLI invocation is selected and executed by the sub-expert from its own Registry and built-in workflows.

## Determining expert ownership

- Read the candidate CLI's `agent` and use it directly as the unique target.
- `agent` must conform to the public sub-expert boundary in [expert-orchestration.md](expert-orchestration.md); orchestrator, `music-agent`, and compact Agents are forbidden.
- A normal list/query may return that unique publicly responsible sub-expert, but must not expose other profile mounts or internal routing.
- The generated Skill does not copy CLI parameter tables, and does not require the parent layer to understand the sub-expert's internal Action result envelope.
- When a required step has no registered sub-expert to take it, report it as infeasible; do not fabricate an expert or fall back to a direct parent-layer call.
- In the generated Skill's "generation-time capability evidence", keep ``- `<cli>` → `<agent>` `` for the static check to verify the target.

## Real identifiers and parameters

- The parent-layer instruction passes the entities, scope, constraints, and output requirements the user has already provided.
- Paths, IDs, candidate selections, and Action parameters needed inside the sub-expert are queried further by the sub-expert or asked of the user.
- For multi-expert tasks, bring only the real business results returned by upstream delegation into the downstream instruction.
- Stop when a required downstream real value is not available; do not guess IDs, paths, names, or content.

## Runtime boundaries

- The parent Skill uses the public `delegate` and never executes `cli.invoke` directly.
- Do not use local scripts, direct NAS file APIs, network requests, or internal tools in place of the sub-expert.
- Do not describe the capability catalog, Skill, or reference as the source of truth for permissions, approval, or execution.
