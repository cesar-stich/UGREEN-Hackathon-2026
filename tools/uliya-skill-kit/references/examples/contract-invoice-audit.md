# Contract and invoice reconciliation report

## Scenario and generation-time evidence

The user specifies contracts, an invoice scope, reconciliation rules, and an optional save target. At generation time the catalog uses `ug-document/reconcile` and `ug-knowledge/save-text` to prove the reconciliation and save goals are feasible, mapping them to `document-agent` and `knowledge-agent` respectively.

## SKILL.md

```markdown
---
name: contract-invoice-audit
description: Reconciliation report for amount discrepancies and missing items between contracts and invoices. Use when the user wants to check contracts, invoice amounts, differences, or missing invoices.
---

# Goal

Generate a real reconciliation report for contracts and invoices within the scope specified by the user, listing amount discrepancies, contracts without invoices, invoices without contracts, and items that cannot be confirmed, and save it as needed.

# Required input

- Provide a user-understandable scope for contracts and invoices.
- Preserve the currency, tolerance, period, and report fields given by the user; when they are not given, do not invent business standards yourself.
- Provide whether to save and the target location requested by the user; internal file selection and Action parameters are handled by the responsible child experts.

# Generation-time capability evidence

- `ug-document` → `document-agent`
- `ug-knowledge` → `knowledge-agent`

These mappings are only used to check the single delegation target in the full profile; they do not direct the parent layer to call the CLI.

# Orchestration

1. Use `delegate --target document-agent --instruction 'Perform real reconciliation on the contracts and invoices within the scope specified by the user, preserving the period, currency, tolerance, and field requirements given by the user; separately list amount discrepancies, contracts without invoices, invoices without contracts, and items that cannot be confirmed, do not estimate missing amounts, and do not expand the file scope; explicitly return an empty result when there are no matching files.'`.
2. When reconciliation is empty, report truthfully and stop; do not look in other directories or relax file conditions.
3. Only when reconciliation is `completed` and the user asks to save, pass the real report content to `delegate --target knowledge-agent --instruction 'Save the already-confirmed real contract and invoice reconciliation report to the user-specified location; preserve discrepancies, missing items, and items that cannot be confirmed, and when the target location is unavailable, return truthfully and do not guess paths or rewrite amounts.'`.

# Completion and failure

- When reconciliation is `completed` and the result contains real discrepancies, an explicit match, or an explicit empty result, report the actual conclusion.
- When `failed` or `cancelled`, do not start dependent saving and preserve the facts already completed.
- When `waiting_user`, wait for the same delegation to complete file disambiguation or the necessary choice.
- When `waiting_approval`, wait for platform approval to resume; do not treat natural-language consent as completed approval.
- When reconciliation is complete but saving fails, is cancelled, or is waiting, report the completed and uncompleted parts separately.
```

## Orchestration notes

Preserve the colleague version's lessons of not estimating amounts, listing missing items separately, and stopping on empty results, while avoiding the parent layer understanding extraction templates, file paths, and save Actions.
