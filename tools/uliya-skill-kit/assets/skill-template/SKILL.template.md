---
name: replace-with-skill-name
description: Replace with the user-visible capability and trigger scenario of this Uliya Skill.
---

# Goal

Describe the result ultimately visible to the user.

# Required input

- List only inputs that change the business scope, target expert, or delegation order.
- Internal paths, IDs, or Action parameters of child experts are queried or clarified further by those child experts.

# Generation-time capability evidence

- `replace-with-cli` → `replace-with-agent-id`

This mapping is only used to check the single delegation target in the full profile; it does not direct the parent layer to call the CLI.

# Orchestration

1. Identify the registered child expert responsible for the current business result.
2. Use `delegate --target replace-with-agent-id --instruction 'Complete the real NAS business task requested by the user; strictly preserve the entities, scope, constraints, negative conditions, and output requirements already given by the user; when necessary input that would change the business scope is missing, ask first and do not guess data or expand the scope.'` to start the delegation.
3. The instruction preserves the user's entities, scope, constraints, negative conditions, and output requirements.
4. In a multi-expert flow, pass only the real business result returned by the previous step to the next step; stop when a required result is missing.
5. When a query or filter returns an empty result, stop truthfully; do not switch to similar data, relax conditions, or expand the scope.
6. The write target is confirmed or prepared by the responsible child expert; do not guess personal paths, and use only real results for dates and dynamic identifiers.

# Completion and failure

- `completed`: confirm that it contains the real business facts required by the current step before continuing.
- `failed`: stop dependent steps and report the completed facts and the failure reason.
- `cancelled`: report that it is not complete; do not automatically retry operations that may duplicate effects.
- `waiting_user`: wait for the same delegation to resume; do not start parallel replacement tasks.
- `waiting_approval`: wait for platform approval to resume; do not treat natural-language consent as completed approval.
- When partially complete, report completed, failed/cancelled, waiting, and unexecuted steps separately.
