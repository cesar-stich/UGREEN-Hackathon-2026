# Check a Uliya Skill

## Required target

Obtain one explicit target Skill directory. If it is missing, ask; do not search nearby directories, do not guess paths, and do not batch-check other Skills.

## Run the controlled checker

Locate `scripts/check-skill.mjs` relative to the currently installed `uliya-skill-kit`, and call it internally with one target directory:

```text
node scripts/check-skill.mjs "<target-skill-directory>"
```

This is an internal Agent action, not a terminal command for developers to execute. Do not execute the target Skill, connect to a NAS, or pass off free-text review as the checker's result.

Exit codes:

- `0`: the check completed with status `static-pass` or `static-pass-needs-target-validation`.
- `1`: the check completed with status `not-uploadable`; the JSON diagnostics are the result.
- `2`: the checker itself did not complete; report a tool failure and do not generate a Skill status.

## Interpret results

The checker first requires the capability catalog's `2.2.0` single-value `agent` contract, then verifies generation-time CLI evidence, the unique sub-expert, and the delegate target. The result contract version remains `2.0.0`. Preserve the raw result:

1. Report the overall `status`.
2. Show all errors first, then warnings; info may be summarized.
3. Keep diagnostic codes and severity unchanged.
4. Preserve relative files, reliable line numbers, causes, and suggestions.
5. State whether anything is blocking and whether target-environment validation is still needed.
6. Report the SHA-256 of every file covered by this check.

0.3.0 adds the following empirical warnings without changing the upload-blocking decision:

- The description lacks a trigger scenario, contains execution details, or is written as an imperative task.
- The delegate instruction hardcodes a specific `/home/<username>` path.
- The delegate instruction has leftover dynamic placeholders or cross-step references.
- Query, filter, or batch flows lack explicit empty-result handling.

These rules flag target-environment risks and may need manual confirmation combined with business semantics; do not upgrade them to errors, and do not claim successful real-device validation merely because there are no warnings.

0.5.0 adds the following quantitative checks:

- Hard error: a single file exceeds 1 MB, the total package exceeds 10 MB, or the file count exceeds 100.
- Hard error: `name` is outside the 2-64 character range, or `description` exceeds 1024 characters.
- Non-blocking warning: the `SKILL.md` body exceeds 500 lines.

Sizes are counted in bytes, with 1 MB equal to 1,048,576 bytes; the file count and total size recursively cover the entire Skill directory, not only the Markdown that passes the format check.

The line-ending check covers the `SKILL.md` and Markdown references that were read: pure CRLF reports a `LINE_ENDING_CRLF` warning, and the same file mixing CRLF and LF reports a `LINE_ENDING_MIXED` warning. Pure LF produces no warning; different files using different line endings does not constitute intra-file mixing. Neither warning is blocking, and neither means the target environment must be faulty; the checker does not replace files or literal `\n` / `\r\n`.

Do not rewrite a warning as a pass, and do not describe `static-pass` as successful upload, installation, compatibility, or execution.

## Read-only and hash boundaries

The checker must not create, modify, rename, or delete files in the target directory. The result applies only to the exact hashes of the `SKILL.md` and Markdown references it reports; if any checked file changes, the result becomes invalid.

## Repair requests

When the user explicitly asks to check and repair:

1. Run and report the initial read-only check first.
2. Treat the repair as a separate update request, following the generation and safety rules.
3. Modify only the files and scope authorized by the user.
4. Rerun the full check after updating.
5. Keep the original failures and corrected results in the delivery.

There is no automatic repair mode, and nothing is silently rewritten.

## Boundaries

The checker validates only local static contracts. It does not upload to SkillHub, does not check the target NAS firmware, applications, feature toggles, permissions, or preconditions, does not install the Skill, and does not run it in Uliya.
