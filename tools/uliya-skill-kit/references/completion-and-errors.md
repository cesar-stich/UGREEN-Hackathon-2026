# Completion claims and failure handling

## Parent-layer result contract

The parent Skill orchestrates based on the business facts in `summary` and `result` of the public terminal `delegation_result`, and does not assume it can read the sub-expert's internal CLI `{ok,data,error}` envelope or Action `completionEvidence`. `summary` can carry business text, and `result: {}` for `completed` is valid; you must not assert that there is no business result merely because it is empty.

See [delegation result structure examples](delegation-result-examples.md) (synthetic illustrations, not runtime-tested). The capability catalog's `example.output` is a synthetic structural illustration, not a real-device CLI receipt; judge the public delegate structure and the CLI return fields separately, and do not derive either from these examples.

The current step is complete only when all of the following conditions hold:

```text
delegation_result.status = completed
+ The result contains the real business facts required by the current step
+ There is no unfinished state still waiting for the user or approval
= Dependent next steps may proceed
```

Dispatch having been sent, the sub-expert having started, a request ID being received, or no exception being thrown does not mean business completion.

## Public terminal states

### `completed`

Check whether the result contains the real paths, IDs, text, objects, or other business values required by the current step and downstream steps. When a required value is missing, state that "the delegation is completed, but the downstream input cannot be verified"; do not guess, and do not start dependent steps.

### `failed`

Stop all downstream steps that depend on this result. Report the failed step, the target expert, the error facts that can be safely shown, and the facts already completed; do not fabricate a successful result.

### `cancelled`

State that the step is incomplete. Do not automatically switch experts or retry operations that may duplicate effects.

## Platform interruption and resume

`waiting_user` and `waiting_approval` are resumable waiting flows, not terminal stdout JSON with `kind: "delegation_result"`. The service relays the sub-expert checkpoint through `ctx.ask`, and the platform resumes the same delegation after receiving a response; the parent Skill does not construct a waiting envelope or handle private correlation IDs.

- `waiting_user`: after waiting for the user to supply additional information, resume the same delegation; do not launch a parallel replacement delegation, and do not turn the waiting question into a new parent-layer task.
- `waiting_approval`: wait for platform approval and the relay to resume the same delegation. Natural-language agreement cannot replace platform approval; resuming does not equal success, and you must still check the final terminal result.

## Empty results and partial completion

- A query that is `completed` and explicitly reports no matches: state that the query completed with no results; do not fabricate candidates or automatically relax conditions. `result: {}` alone cannot establish that there are no matches.
- The result cannot be parsed or lacks a required business value: mark the downstream input as unverified and stop dependent steps.
- Multi-step partial success: list separately the steps that completed, failed/were cancelled, are still waiting, and were not executed because their dependencies were not met. "Partial completion" is a business acceptance conclusion, not a new public terminal state.
- A retry that may duplicate effects: explain the duplication risk first; do not retry automatically.

## Saving, extraction, and indexing

- `save-text` save verification (`verified`) is not the same as index readiness (`index-ready`); a confirmed save does not prove that knowledge search can already find it.
- For `process-materials`, `extractionStatus: complete`, `coverage.modelContentComplete`, and index readiness are different facts. Completed extraction does not prove that the model-visible content is complete, nor that the search index is ready.
- When the expert has returned a verifiable Markdown (`.md`) path, pass that exact path to the responsible expert for direct reading; do not make reading a known path depend on the knowledge search index. Do not fabricate a path when it is missing.
- These are business acceptance distinctions, not fixed business fields of `delegation_result.result`. Require the facts needed for the next step in the delegation; stop when a required downstream value is missing.

## External verification boundary

Report only confirmed content when permissions, installation conditions, or runtime facts are unknown. Do not invent stable error codes or describe local static results as the real terminal outcome of the target NAS.
