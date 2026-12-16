# Extract a document conclusion and save the text

## Scenario and generation-time evidence

The user specifies a document, a conclusion question, and a save target. At generation time the catalog uses `ug-document/extract` and `ug-knowledge/save-text` to prove the two-step goal is feasible, mapping them to `document-agent` and `knowledge-agent` respectively.

## SKILL.md

```markdown
---
name: document-conclusion-saver
description: Use when the user needs to extract a conclusion from a specified document and save the real result as text to a target location.
---

# Goal

Extract the conclusion the user asks about from the target document, and save the real conclusion text to the location requested by the user.

# Required input

- Provide a document scope the user can understand and the conclusion question.
- Provide the save target location and any file name constraints the user already has.
- Internal document IDs, extraction parameters, and save Action parameters are handled by the corresponding child experts.

# Generation-time capability evidence

- `ug-document` → `document-agent`
- `ug-knowledge` → `knowledge-agent`

These mappings are only used to check the single delegation target in the full profile; they do not direct the parent layer to call the CLI.

# Orchestration

1. Use `delegate --target document-agent --instruction 'Extract the conclusion requested by the user from the real document specified by the user, preserving the topic, scope, and output constraints; when the document cannot be accessed or there is no verifiable conclusion, return truthfully and do not guess the content.'`.
2. Only after the first step is `completed` and returns real conclusion content or a passable business result, assemble the save task.
3. Use `delegate --target knowledge-agent --instruction 'Save the real conclusion content already confirmed by the document expert to the target location specified by the user, strictly preserving the file name and format constraints given by the user; when the target is unavailable, return truthfully and do not guess a personal path or rewrite the conclusion.'`, passing the real result from the first step, the target location, and the file name constraints.
4. Save parameters and workflow approval are handled by `knowledge-agent`.

# Completion and failure

- When extraction is `failed`, `cancelled`, or lacks a real conclusion, do not start saving.
- When either step is `waiting_user` or `waiting_approval`, wait for the same delegation to resume.
- When extraction succeeds but saving fails or is cancelled, report separately that extraction is complete and saving is not complete.
- Claim overall completion only when both extraction and saving are `completed` and return real business results.
```

## Orchestration notes

This is a strictly serial two-expert flow; the save step may use only the conclusion content really returned by the extraction step.
