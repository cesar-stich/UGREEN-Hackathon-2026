# uliya-skill-kit 0.8.0

Version 0.8.0 completes full alignment of the English release package with the Chinese source and adds line-ending diagnostics to the static checker.

## English release package

- Every English document is aligned with the Chinese source file by file (same line and heading counts), including the 3272-line public capability reference.
- English examples and the template now use the checker-recognized section contract: `# Goal`, `# Required input`, `# Generation-time capability evidence`, `# Orchestration`, and `# Completion and failure`; capability evidence uses the `- \`<cli>\` → \`<agent>\`` format.
- The English package keeps its own language policy: an explicitly requested language wins; otherwise Chinese input produces Chinese output and other input produces English output. Expert display names follow the output language.
- The English capability reference no longer inherits Chinese real-device counts; the regional text-search rule is retained.
- All 7 English examples pass the static check; a regression test now checks English examples.

## Line-ending diagnostics

- The checker reports `LINE_ENDING_CRLF` (pure CRLF) and `LINE_ENDING_MIXED` (mixed within one file) as non-blocking warnings; pure LF produces no warning, and different files using different line endings are not a mixed file.
- Checking stays read-only: it never rewrites files or literal `\n` / `\r\n` text. The result JSON shape and `checkFormatVersion` `2.0.0` are unchanged.

## Capability catalog

- Unchanged: 9 public CLIs, 84 public Actions, and 521 parameter declarations; catalog structure version `2.2.0`, the same as 0.7.7.

## Scope and verification

- This release covers documentation, examples, and static checking only; nothing was uploaded to SkillHub, installed on a NAS, or verified on a real device.
