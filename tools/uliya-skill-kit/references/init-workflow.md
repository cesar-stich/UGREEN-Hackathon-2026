# Create or update a Uliya Skill

## Required intent

Confirm before writing files:

- The Skill name in lowercase hyphenated format.
- A clear user-visible goal.

If the goal is missing, ask what the Skill must accomplish and do not create placeholder directories or files. If the name is missing, suggest a name based on the confirmed goal and ask the user to confirm it. Do not treat a template containing `replace-with-` as a finished artifact.

## Parse only parent-layer required inputs

Resolve the following:

- The target directory requested by the user.
- User entities and constraints that change the business scope, target experts, or delegation order.
- The order of single-expert or multi-expert steps.
- The real business result the previous step must return and its downstream use.
- The final output requested by the user and how partial completion is reported.

Do not unconditionally pre-collect a sub-expert's internal execution parameters. If file paths, photo IDs, camera IDs, Action options, and the like can be queried, asked about, or chosen by the target sub-expert, state the business goal in the self-contained instruction and leave it to the sub-expert.

## Target directory

- If the directory does not exist, create it only after the name and goal are confirmed.
- If the directory is empty, generate `SKILL.md`, and generate `references/**/*.md` only when there is genuine progressive disclosure value.
- If the directory already contains `SKILL.md`, treat the request as an update: first read the entry point and its directly linked references, and modify only what the user requested and what the new contract involves.
- If the directory contains unrelated files, an unknown layout, or anything that conflicts with planned deletions, stop and explain the conflict; do not silently overwrite or delete.
- Do not generate `uliya-skill.json`, manifests, sidecars, scripts, or binary resources.

## Line endings and update scope

- When creating, generate all Markdown as UTF-8 without BOM and LF following [skill-format.md](skill-format.md); after writing, deterministically check the actual bytes, normalize actual CRLF to LF before delivery or packaging, and then run the full static check.
- When the user only asks for a check, stay read-only; do not rewrite files just because CRLF is found. When checking and repairing, report the initial check first, then update according to authorization, and finally recheck and report the new hashes.
- When the user asks to update a historical Skill, normalize actual CRLF to LF in the Markdown files this authorization rewrites; do not rewrite files that are not involved, and faithfully report any line-ending warnings in the check results. When the user only asks to change a certain field, modify only the corresponding file.
- Convert all Markdown in the package only when the user explicitly requests a whole-Skill line-ending repair, package-wide cleanup, or a similar scope. In the delivery, state which files changed only in line endings and which files also changed in content; package only the files from the final recheck.
- Convert only actual CRLF; do not replace literal `\n`, `\r\n`, or other content; do not silently rewrite files outside the authorized scope.

## Continue generation

Once the name, goal, and directory are confirmed, return to the "Generate a Skill" flow in the root `SKILL.md`. Do not maintain a second copy of capability selection, expert routing, safety, or completion rules in this file.

## Failure handling

- Do not write files while the name or goal is unresolved.
- When stopping midway, explicitly list written and unwritten files and do not report it as a complete generation.
- Do not execute the NAS business described by the generated Skill.
- Report only local generation facts; static checks, upload, installation, and real-device validation can be claimed only after each actually occurs.
