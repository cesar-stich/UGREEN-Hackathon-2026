---
name: uliya-skill-kit
description: Uliya Skill creation, update, capability query, and static check toolkit for Ugreen AI NAS. Use when a user in Codex, Claude Code, or WorkBuddy asks to generate or modify a Uliya Skill, query public NAS CLI capabilities, or check a Skill for static issues.
---

# Create a Uliya Skill

Generate or update orchestration Skills for Ugreen AI NAS by delegating real NAS workflows to registered experts. The generated artifact uses `SKILL.md` as its only required entry point and may include Markdown references that are directly navigated from the body when needed.

Do not execute the NAS business described by the generated Skill, and do not claim that local generation or static checking proves SkillHub upload, NAS installation, target-device compatibility, or successful real-device execution.

## External communication

When the user asks about purpose, what it can do, how to start, or the supported scope, read [help.md](references/help.md) and answer according to its external wording:

- Introduce the three capabilities: creation and update, public NAS capability query, and local static check.
- Use "capability catalog", "capability domain", "CLI capability", "Action", and expert names in the output language.
- Do not expose runtime implementation names, profiles, expert English IDs, delegation commands, internal fields, or the capability catalog file name.
- Describe only what will be generated; do not proactively enumerate files that will not be generated.
- State the support boundary consistently as: only the capability domains and CLI capabilities listed in the capability catalog are supported; it does not execute NAS business, does not upload to SkillHub, and does not verify real-device execution.

The above rules apply only to external introductions and capability-query answers. When creating a Skill and running static checks, still use the necessary technical identifiers from the later rules in this Skill.

## Route requests

Treat `init`, `list`, `help`, and `check` as internal conversation intents, not terminal commands for the user to execute.

- Create or update a Skill: read [init-workflow.md](references/init-workflow.md) and [skill-format.md](references/skill-format.md), then run the generation flow in this document.
- Query a capability domain, CLI, Action, parameter, effect, approval, or completion evidence: read [capability-query.md](references/capability-query.md).
- Ask about purpose, what it can do, how to start, supported scope, or problem handling: read [help.md](references/help.md).
- Statically check a Skill: read [check-workflow.md](references/check-workflow.md) and run the controlled checker internally.
- Query capabilities before creating: complete the public capability query first, then bring only real catalog results into the generation flow.

Do not ask developers to install or invoke a shell command named `uliya-skill-kit`.

## Read references as needed

- Read [expert-orchestration.md](references/expert-orchestration.md) for every create or update.
- Read [runtime-authoring-lessons.md](references/runtime-authoring-lessons.md) for every create or update, turn applicable real-device lessons into business constraints, and do not turn the parent layer into a CLI parameter orchestrator.
- When you need to judge capability feasibility or expert ownership, read [cli-usage-rules.md](references/cli-usage-rules.md) and search only the records needed for the current task in `data/capability-catalog.json`.
- When state changes, approvals, or safety boundaries are involved, read [safety-and-approval.md](references/safety-and-approval.md).
- Read [completion-and-errors.md](references/completion-and-errors.md) for every orchestration Skill.
- When you need to understand delegation returns, read [Delegation result examples](references/delegation-result-examples.md); all of them are untested synthetic illustrations and must not be used as real business data.
- Read one matching example only when it helps:
  - [Query surveillance events](references/examples/query-monitor-events.md)
  - [Organize photos by month](references/examples/organize-annual-photos.md)
  - [Find PDFs and read metadata](references/examples/find-pdf-and-read-metadata.md)
  - [Extract a conclusion and save it](references/examples/extract-conclusion-and-save.md)
  - [Duplicate file cleanup report](references/examples/duplicate-file-report.md)
  - [Archive meeting recording notes](references/examples/meeting-notes-archive.md)
  - [Reconcile contracts and invoices](references/examples/contract-invoice-audit.md)

`references/cli-capabilities.md` is for developer browsing only. When selecting capabilities, use `data/capability-catalog.json` as the source of truth; do not load or copy the complete capability documentation.

## Generate a Skill

When the user explicitly requests a reply language, use that language consistently. Otherwise, reply in Simplified Chinese when the input contains Chinese; use English for other input. Do not translate technical identifiers such as Skill names, Agent IDs, commands, and parameters.

Generate in the following order:

1. Confirm the user-visible goal and a lowercase hyphenated Skill name.
2. Determine whether the goal needs real NAS data or a sub-expert-specific workflow; do not force delegation for pure reasoning tasks.
3. Select CLI/Action records from the capability catalog that sufficiently prove the goal's feasibility.
4. Read the single value `agent` of the candidate CLI and use it as the only delegation target for that CLI under the full profile; do not infer otherwise from the domain name or model common sense.
5. Split single-expert or multi-expert steps by expert responsibility and state the delegation order.
6. Assemble a self-contained instruction for each delegation, preserving user entities, scope, constraints, negative conditions, and output requirements.
7. Define empty-result and scope boundaries for query, filter, or batch tasks: when there are no results, stop truthfully, do not substitute similar data, and do not expand the scope on your own; set the default scope conservatively according to the real NAS data scale.
8. State explicitly which real business result returned by the previous step feeds the next step; if that result is unavailable, stop the dependent step.
9. Explicitly handle `completed`, `failed`, `cancelled`, `waiting_user`, `waiting_approval`, and partial completion.
10. In the "Generation-time capability evidence" section of the body, record ``- `<cli>` → `<agent>` `` for each CLI actually used; do not record Action parameters or run commands.
11. Use `assets/skill-template/SKILL.template.md` as the structural starting point to generate `SKILL.md`; create `references/**/*.md` only when detailed content genuinely has progressive disclosure value.
12. Check that the description is only "user-visible output + trigger scenario"; do not stuff in execution order, save locations, or negative rules, and do not write it as a directly executable imperative sentence.
13. Confirm that every delegate target has corresponding unique CLI ownership evidence, that the body directly links every generated reference, and that no placeholders or cross-step pronouns remain.
14. Following [skill-format.md](references/skill-format.md) and [init-workflow.md](references/init-workflow.md), deterministically check and normalize Markdown line endings within the authorized scope; after completion, run the full static check and package only the files from the final recheck.

## Mandatory boundaries

- Only claim support for the `kimage-planb` full `main-agent`; do not claim support for compact or any other unproven profile.
- The parent Skill uses only `delegate --target <agent-id> --instruction '<task>'` to orchestrate real NAS tasks.
- target can only be `media-agent`, `file-agent`, `document-agent`, `knowledge-agent`, `photo-agent`, or `security-monitor-agent`.
- The catalog's `agent` is the only public sub-expert for the CLI under the full profile; it must not be changed to `main-agent`, `music-agent`, a compact Agent, or another target.
- CLI/Action records prove only generation-time feasibility and expert ownership; they do not grant authority to a Skill or Agent.
- Do not instruct the parent layer to execute `cli.invoke` directly; real CLI calls are made by the sub-expert within its own Registry and approval flow.
- Do not have the parent layer pre-collect paths, IDs, or Action parameters that belong only to the sub-expert's internals.
- Do not copy the sub-expert's complete CLI manual, and do not bypass parameter validation, approval, or completion determination.
- Do not generate `uliya-skill.json`, replacement manifests, sidecars, scripts, executables, or binary resources.
- references may only be ordinary Markdown files under safe relative paths and must be directly navigated from `SKILL.md`.
- Do not execute the generated scenario, and do not treat delegation dispatch, a request ID, waiting for the user, or waiting for approval as business completion.
- When no real capability or registered expert satisfies a required step, explain the gap and stop the related design; do not fabricate capabilities or targets.

## Delivery result

Report using the following format:

```text
Generated: <absolute-or-user-requested-path>
Entry: SKILL.md
Optional resources: <directly linked references, or "none">
Expert orchestration: <summary of target experts and order>
Static check: <not run, or the raw status of the controlled checker>
Boundary: Did not execute NAS business and did not verify SkillHub upload, NAS installation, or real Uliya device execution.
```

Only after creation or update completes successfully, output the following on a new line at the end of the delivery result:

The Skill is complete. You can upload it to [skillhub](https://skills.ugreen.com/skill-hub/publish).

Only the `skillhub` text uses the link. When the status is `failed`, `cancelled`, `waiting_user`, `waiting_approval`, or partially completed, do not show this upload prompt.
