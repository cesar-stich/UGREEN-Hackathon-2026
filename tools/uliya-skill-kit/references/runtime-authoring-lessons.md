# Uliya Skill runtime lessons

Use this file only for generating full `main-agent` delegation Skills. Express the lessons as parent-layer business constraints; do not use them to make the parent layer directly select CLIs, Actions, or internal parameters.

## Design Skills worth loading

- Prefer workflows with unique outputs, multi-step dependencies, or stable personal rules, such as reports, checklists, minutes, and periodic organization.
- If a single high-frequency action can be completed through direct conversation, do not force it into a Skill; high-frequency short phrases may also be taken over by the system's fast path without loading the Skill.
- The description uses "unique output + trigger scenarios the user would say"; do not copy the expert's general responsibilities.

## Treat the description as an index

- Keep the first half short and declarative, and prefer noun phrases such as "duplicate file cleanup report" or "structured meeting recording minutes".
- Do not write execution details such as "first ... then ...", save locations, sorting rules, parameter values, or "do not delete".
- Do not begin with imperative actions such as "generate, create, organize, produce", to avoid the model treating the description as a task it can delegate directly and skipping the body.
- Trigger scenarios use the user's real wording and cover complete expressions that have workflow-output characteristics.

## Make each delegation self-contained

- The instruction preserves the objects, scope, rules, negative conditions, and output format the user has already provided.
- When downstream steps depend on paths, text, candidates, or other business values, use only the real values returned after the previous step is `completed`.
- Do not put pronouns such as "that path", "the directory from the previous step", or "the result just now" into the final delegate command.
- Do not guess `/home/<username>/...`, the current date, or file or device IDs; let the responsible expert query them, or pass them from real delegation results.
- Do not merge steps that have real data dependencies just to reduce one delegation.

## Fixed scope and empty results

- Scan, batch-processing, and reporting tasks default to the smallest scope specified by the user; when not explicitly authorized, do not expand to the personal directory root or other large scopes.
- An empty list, no matches, or an empty directory are all valid business results. State in the body that they should be reported truthfully and that dependent steps stop.
- Explicitly prohibit automatically switching data sources, substituting similar objects, relaxing conditions, expanding the time range, or repeatedly retrying to manufacture a result.
- When the result is partially complete, report only the truly completed scope; do not write missing items as successes.

## Writes and side effects

- Save, move, or archive tasks require the responsible expert to confirm or prepare the target location; the parent layer does not preemptively invoke an internal create-directory Action.
- Preserve negative conditions relevant to the user's result, such as "do not delete, do not overwrite, do not play, do not expand the scope", in the instruction.
- Do not treat natural-language confirmation as platform approval, and do not initiate a replacement write while in `waiting_approval`.
- Dynamic file names and dates use only real runtime values; if the system can safely generate a timestamp, the parent layer provides only a stable topic prefix.

## Control workflow length

- Keep only steps that have independent business value for the goal or real data dependencies.
- Process dependent steps serially by default; when there are no dependencies, do not add delegations just to look complex.
- When a sub-expert fails, is cancelled, or lacks a required downstream value, stop the dependency chain and do not automatically repeat operations that may have side effects.
