# Query public NAS capabilities

## External answers

Tell users consistently "based on the built-in capability catalog", without revealing the catalog's file name, storage path, or field structure. Answers use the following localized concepts:

- Describe `domain` as "capability domain".
- Describe CLI as "CLI capability".
- Describe `Action` as "operation".
- Describe `effect` as "effect", and `approval` as "approval requirement".
- For expert ownership, use only localized names such as file expert, album expert, media expert, document expert, knowledge base expert, and surveillance expert.

Do not show users implementation concepts such as profiles, English expert IDs, delegation targets, internal field names, or "generation-time feasibility". When routing needs explaining, state consistently: "When creating a Skill, it automatically delegates to the corresponding expert based on capability ownership."

## Internal query basis

Read `data/capability-catalog.json` for every query and search only the records needed for the current question. Do not answer from memory, and do not maintain a copy of capabilities in this file.

The catalog's single-value `agent` is the public responsible sub-expert for that CLI under the full profile and may be returned as routing information for third-party developers. Do not expose other profile mounts, internal correlation IDs, `ug-ai`, Host CLI, or HERMES Actions. `references/cli-capabilities.md` is for human browsing only; the JSON is the query source of truth.

## Query matching depth

### All capability domains

Return localized names, descriptions, CLI counts, and total Action counts by capability domain.

### Single capability domain

Match by capability domain name or description, and return the domain description, the corresponding CLI capabilities, and the name and one-sentence purpose of each Action.

### Single CLI capability

Match by exact name first, then by description. Return the CLI capability name, its capability domain, its description, and an Action overview.

### Single Action

After resolving the owning CLI capability, return the exact CLI capability and Action name, parameters, effect, approval requirements, return summary, and example. When the internal record is unknown, truthfully tell the user "unknown".

When the question only needs a capability domain or CLI capability overview, do not dump all Action details.

## Unique mapping during creation or update

Read the single-value `agent` field of the candidate CLI to:

- Confirm whether the required capability is mounted to a sub-expert delegable by the full `main-agent`.
- Obtain the unique delegate target directly, without filtering across multiple AgentProfile mounts yourself.
- Stop the design when `agent` is missing, ownership is not a full-profile sub-expert, or it does not match the frozen mapping.

The generated body keeps only the concise ``- `<cli>` → `<agent>` `` evidence and the final delegate target; do not copy Action parameter tables or mount information from other profiles.

## No results or ambiguity

- State the query conditions for which there is no exact result.
- Do not fabricate aliases, capabilities, or experts.
- Provide only real candidates found by name or description, and mark them as candidates.
- When an Action with the same name appears under multiple CLIs, always include the parent CLI; when the description still cannot disambiguate, let the user choose.

## Important boundaries

- Only the capability domains and CLI capabilities listed in the capability catalog are supported.
- **Do not execute** NAS business, do not upload to SkillHub, and do not verify real-device execution.
