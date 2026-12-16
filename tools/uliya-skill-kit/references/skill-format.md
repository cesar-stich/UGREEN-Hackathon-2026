# Uliya Skill format

## Default output language

- When the user explicitly specifies an output language, use it.
- Otherwise, output follows the input language: Simplified Chinese for Chinese input, English for other input.
- Do not translate technical identifiers such as Skill names, Agent IDs, commands, and parameters.

## Generated artifact structure

The only required entry point is:

```text
<skill-name>/
`-- SKILL.md
```

When detailed explanation genuinely has progressive disclosure value, you may add:

```text
<skill-name>/
|-- SKILL.md
`-- references/
    `-- <topic>.md
```

- Only ordinary Markdown files under `references/**/*.md` are allowed.
- Every reference must be linked directly from `SKILL.md`, with the link stating when to read it.
- Do not rely on multi-level indirect navigation between references.
- Do not generate `uliya-skill.json`, replacement manifests, sidecars, `scripts/`, executables, or binary resources.

## Text encoding and line endings

- Newly generated `SKILL.md` and all Markdown references use UTF-8 without BOM and LF line endings. After writing, perform a deterministic byte check; when actual CRLF is found, convert it to LF within the authorized scope, and package for delivery only after the final check.
- Line-ending conversion replaces only the actual bytes `0D 0A` with `0A`; it must not replace the literal `\n` or `\r\n` in the body, a standalone CR, other content, or files. Preserve whether the file ends with a newline.
- Reading historical files is compatible with CRLF; checking itself is read-only. When updating, follow the authorized scope in [init-workflow.md](init-workflow.md) and do not silently convert unrelated files.

## SKILL.md frontmatter

The frontmatter strictly contains exactly two single-line strings:

```yaml
---
name: <all-lowercase-hyphenated-name>
description: <explains what the Skill does and when it is triggered>
---
```

- The directory name exactly matches `name`.
- `name` uses only lowercase letters, digits, and single-hyphen segments.
- `description` states both the user-visible capability and the trigger scenario.
- Treat `description` as an index, not a task brief: highlight distinctive outputs such as reports, lists, and minutes, and the trigger expressions the user would say.
- Do not write execution order, save locations, sorting methods, or "do not ..." constraints in `description`; put that content in the body.
- Prefer declarative noun phrases; avoid starting with executable verbs such as "generate", "create", "organize", or "produce".
- Do not use multi-line YAML, complex values, empty values, or extra fields.

## Length and package limits

The following are hard limits; when exceeded, the static check status is `not-uploadable`:

- A single file must not exceed 1 MB (1,048,576 bytes).
- The total size of all files in the Skill directory must not exceed 10 MB (10,485,760 bytes).
- The recursive file count in the Skill directory must not exceed 100.
- `name` must be 2-64 characters long.
- `description` must not exceed 1024 characters.

The `SKILL.md` body is recommended not to exceed 500 lines. When exceeded, it produces only a warning suggesting that details be split into Markdown references directly navigated from the entry point; it does not block the upload decision.

## SKILL.md body

The body must state at least:

1. The final user-visible goal.
2. Required inputs that change the target experts or business scope.
3. The single-expert or multi-expert delegation order.
4. Each CLI used at generation time and its uniquely responsible sub-expert, in the format ``- `<cli>` → `<agent>` ``.
5. The target expert for each delegation and the rules for assembling a self-contained instruction.
6. How the previous step's real business result is passed to the next step.
7. Handling of `completed`, `failed`, `cancelled`, `waiting_user`, and `waiting_approval`.
8. Reporting of overall completion, partial completion, and not-executed results for multi-step tasks.
9. The parent layer must not call `cli.invoke` directly, and a request ID or waiting state must not be treated as completion.
10. Query, filter, or batch tasks state that they stop on empty results and must not expand the user's scope; write tasks state that the target location is confirmed or prepared by the sub-expert.

## Resource paths and content

- Use safe relative paths resolved from the Skill root directory.
- Absolute paths, `.`/`..` path segments, null bytes, and symbolic links are prohibited.
- Scripts, executables, binaries, credentials, and remote code are prohibited.
- A reference carries only detailed workflow guidance and does not grant CLI, permission, or approval capability.
- Final files must not retain placeholders such as `replace-with-`, `TODO`, `TBD`, or "to be determined".

## Generation boundaries

Completion of generation only means local files were written. Unless the corresponding steps actually run, do not claim a static check passed, a SkillHub upload succeeded, a NAS installation succeeded, or real Uliya device execution succeeded.
