# Find a PDF and read its metadata

## Scenario and generation-time evidence

The user provides a file scope and PDF conditions. At generation time the catalog uses `ug-filesystem/find` and `ug-document/metadata` to prove the two-step goal is feasible, mapping them to `file-agent` and `document-agent` respectively.

## SKILL.md

```markdown
---
name: pdf-metadata-reader
description: Use when the user needs to find PDFs within a NAS file scope and read the metadata of the selected real file.
---

# Goal

Find PDFs that meet the conditions and return the metadata of the real file selected by the user.

# Required input

- Provide a scope the user can understand as a starting point and the PDF conditions.
- Pass file name, date, size, or depth as constraints only when the user specifies them.
- Do not require the user to provide internal file IDs or document Action parameters in advance.

# Generation-time capability evidence

- `ug-filesystem` → `file-agent`
- `ug-document` → `document-agent`

These mappings are only used to check the single delegation target in the full profile; they do not direct the parent layer to call the CLI.

# Orchestration

1. Use `delegate --target file-agent --instruction 'Find real PDF files within the smallest scope specified by the user, preserving the name, time, and directory constraints given by the user; do not expand the scope; when candidates are not unique, let the user choose, and return the real path or a passable identifier of the selected file; explicitly return an empty result when there is no match.'`, requiring a real selected file path or passable identifier.
2. Multiple candidates, disambiguation, and file selection are handled by the `file-agent` workflow.
3. Only after the first step is `completed` and returns a real selected file, use `delegate --target document-agent --instruction 'Read the metadata of the real PDF file already confirmed by the file expert, and return the fields requested by the user; when the file cannot be accessed or a field is missing, report it truthfully and do not guess or switch to another file.'`.
4. The second-step instruction references only the real return value from the first step; do not guess the path or ID.

# Completion and failure

- When the first step is `failed`, `cancelled`, returns no result, or lacks a real selected file, do not start the second step.
- When either step is `waiting_user` or `waiting_approval`, wait for the same delegation to resume.
- When the file is found but the metadata step fails, report partial completion and do not describe it as overall success.
- Claim overall completion only when both required steps are `completed` and the results contain real business facts.
```

## Orchestration notes

This is a strictly serial two-expert flow; the second step depends on the real file result returned by the first step.
