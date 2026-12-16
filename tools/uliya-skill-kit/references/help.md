# Uliya Skill Kit help

## What this is

`uliya-skill-kit` generates **orchestration Skills** for UGREEN AI NAS. Its core mechanism is delegating to registered experts (such as the file expert, album expert, media expert, document expert, knowledge base expert, and surveillance expert) to execute real NAS workflows.

It mainly provides three capabilities: creating or updating a Uliya Skill, querying public NAS capabilities, and running local static checks on a Skill.

## How to get started

Provide a Skill name and a concrete goal in natural language, for example:

```text
Please use uliya-skill-kit to create a Uliya Skill:
the name is pdf-metadata-reader;
find PDFs in the directory specified by the user, and when there are multiple candidates, let the user choose,
then read the metadata of the selected PDF.
```

This is a natural-language request, not a terminal command. When no language is specified, generated content follows the input language: Simplified Chinese for Chinese input, English otherwise.

## 1. Create or update a Uliya Skill

Based on the user's goal, orchestrate capabilities such as files, albums, media, documents, knowledge base, or surveillance into a single-expert or multi-expert workflow.

Common scenarios include:

- Organize photos by month.
- Find PDFs and read their metadata.
- Query surveillance events.
- Reconcile contracts and invoices.
- Archive meeting recording minutes.
- Generate duplicate file cleanup reports.

### Deliverables

- The only required entry point: `SKILL.md`.
- Optional resources: Markdown reference documents navigated directly from the entry file.

## 2. Query public NAS capabilities

Based on the built-in capability catalog, you can query:

- All capability domains: return the number of CLIs and the total number of operations by capability domain.
- A single capability domain: return the capability domain description, the CLI capability list, and the purpose of each operation.
- A single CLI capability: return the owning capability domain, capability description, and operation summary.
- A single operation: return parameters, effect scope, approval requirements, return summary, and examples.

When creating a Skill, it automatically delegates to the corresponding expert based on capability ownership.

## 3. Check a Skill

Ask the Agent in natural language to check a specific directory, for example:

```text
Please check /path/to/my-skill and tell me the blocking issues, items awaiting target validation, and suggested changes.
```

The controlled checker returns `checkFormatVersion: 2.0.0`, with the status remaining:

- `not-uploadable`: static blocking issues exist; the entry exit code is 1.
- `static-pass-needs-target-validation`: no static blocking issues, but warnings or target-environment facts still await validation; exit code 0.
- `static-pass`: the current static rules pass and there are no warnings; exit code 0.

When the checker itself does not complete, the entry exit code is 2, and no fabricated Skill status is generated.

## Important boundaries

- Only the capability domains and CLI capabilities listed in the capability catalog are supported.
- It does **not execute** NAS business, does not upload to SkillHub, and does not verify real-device operation.

## FAQ

| Question | Handling |
| --- | --- |
| Invalid Skill name | Use lowercase letters, digits, and single hyphens as segment separators. |
| Length or package limits exceeded | Hard limits are 1 MB per file, 10 MB total package, at most 100 files, `name` 2-64 characters, and `description` at most 1024 characters; a body over 500 lines only prompts a suggestion to split. |
| Missing goal | Ask the user for the final visible result before writing files. |
| No feasible capability or expert | Explain the capability gap and stop; do not fabricate capabilities or experts. |
| Target directory conflict | Do not overwrite; let the user choose a directory or specify the update scope. |
| Empirical warning in the Skill description or delegation | Fix the trigger phrasing, hardcoded paths, dynamic references, or empty-result branches according to runtime lessons; a warning is not an upload blocker. |
| Generation interrupted | List written and unwritten files separately; do not report completion. |
| Delegation waiting for the user or approval | Wait for the same delegation to resume; do not redo it in parallel. |
| Static check has blocking issues | Preserve the diagnostic code, location, and suggestion; after a separate update, run the full check again. |
| Checker exit code is 2 | Report that the checker did not complete; do not guess the Skill status. |
