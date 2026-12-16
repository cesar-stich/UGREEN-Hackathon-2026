# Uliya Skill Development Standard

This document is written for developers encountering Uliya, the runtime platform, and NAS for the first time. You do not need to understand the internal implementation first; just clarify "what the user wants to accomplish", then choose existing capabilities from the capability catalog, and you can start writing a Skill.

## 1. Learn four concepts first

### NAS

NAS is a network storage device. It can not only store files, but also manage photos, play audio and video, process documents, query monitoring events, and more. A Skill can use only the capabilities the device has already exposed publicly.

### Uliya and the runtime platform

You can first understand Uliya as the entry point where users converse and use Skills, and the runtime platform as the system responsible for understanding tasks, invoking Skills, and organizing the execution process. When developing a Skill, you do not need to modify them; just write the goal and rules clearly.

### Skill

A Skill is a task description that uses `SKILL.md` as its entry point. It tells the system: under what circumstances to use this Skill, what result to ultimately deliver, which experts need to cooperate, and what to do when encountering empty results, failures, or approvals.

A Skill should preferably solve only one clear class of problem, such as "organize the downloads directory" or "create an album from travel photos".

### Capability catalog and experts

The capability catalog lists the currently available NAS operations. Similar operations form a capability domain, such as files, albums, media, or surveillance. Each CLI capability is actually executed by the corresponding expert.

Developers should only choose capabilities that really exist in the catalog; do not guess what else the system supports based on names.

### Boundaries of the current contract and examples

The directory structure version is `2.2.0`, independent of the installation package version. This catalog was checked against uclaw `release_2026930` (commit `95ba55b48fce0446ff6ec358c4f62a1af6c6b1db`) for 9 CLIs and 84 public operations; it does not mean the target device has deployed the same version. A parameter's `required` indicates base Schema requiredness; conditional requiredness, mutual exclusion rules, and selector completion requirements still require reading the description. Paths, IDs, and references in example commands are all synthetic placeholders and must not be used directly for NAS operations.

`process-materials` replaces the old `collect-evidence` and handles only `query/path/extension`, not the old `full`. After saving Markdown, direct reading of a known path does not depend on the knowledge search index; save-readback verification, material extraction completion, complete model body text, and index searchability are different conditions. For details, see [Completion and failure handling](../references/completion-and-errors.md).

The catalog's `example.output` values are synthetic structural illustrations used to show the shape of the `data` field; they are not real CLI device receipts; paths, IDs, and references in example commands are all synthetic placeholders. The actual return is subject to the target environment; do not infer from the examples that fields must exist or remain fixed. For delegate results used by the parent layer, see [Delegation result structure examples](../references/delegation-result-examples.md): all are untested synthetic illustrations, and waiting states follow platform interruption and resumption rather than ordinary terminal JSON.

## 2. Complete a Skill in four steps

### Step 1: Write the user goal clearly

First state the final result in one sentence; do not start with technical steps.

Good example:

> Find photos at the time and place specified by the user, and after user confirmation create a new album.

Not clear enough example:

> Call the photo tool to process data.

### Step 2: Confirm feasibility in the capability catalog

Open the [public capability catalog](../references/cli-capabilities.md) and look it up in the following order:

This is the entry point for developers to confirm the capability scope; if a machine-readable complete record is needed, you can view `data/capability-catalog.json` in the project.

1. Which capability domain the requirement belongs to.
2. Which CLI capability or capabilities are needed.
3. Which Action each step uses.
4. Whether the operation modifies data, whether approval is required, and what evidence is available after completion.

If a key step has no corresponding capability, explicitly state that it is not supported for now; do not fabricate operations.

### Step 3: Write `SKILL.md`

The minimal directory has only one file:

```text
travel-photo-album/
`-- SKILL.md
```

Only when the description is very long and on-demand reading is genuinely needed, add a Markdown reference file:

```text
travel-photo-album/
|-- SKILL.md
`-- references/
    `-- photo-selection.md
```

`SKILL.md` must directly link every reference file. Do not add scripts, executables, binary files, passwords, or keys.

### Step 4: Run the static check

The check finds problems in format, paths, delegation, security boundaries, and empty-result handling. Fix blocking errors first, then handle warnings. After the static check passes, you still need to verify installation and real business flows in the target environment.

## 3. First Skill example

The following uses "create a travel album" to illustrate what a minimal Skill should contain.

### SKILL.md frontmatter

`frontmatter` is the information area at the beginning of the `SKILL.md` file, surrounded by two `---`. Field names are system conventions, so `name` and `description` remain in English; field contents may use Chinese.

```yaml
---
name: travel-photo-album
description: Find photos by the time, place, and people specified by the user, and create a travel album after confirmation. Suitable for requests to organize photos from a trip.
---
```

- `name`: use 2-64 lowercase letters, digits, or single hyphens, and keep it consistent with the directory name.
- `description`: state only what it can produce and when to use it; do not stuff in complete execution steps.

### Body example

```markdown
# Create a travel album

## Goal

Find photos by the time, place, and people conditions given by the user, and create an album after user confirmation.

## Required input

- Album name.
- At least one photo filter condition, such as time, place, or people.

## Execution rules

1. Delegate the album expert to find real photos that meet the conditions.
2. When there is no result, explain truthfully and stop; do not relax conditions or use similar photos as substitutes.
3. Show candidate photos to the user and confirm the selection scope.
4. Create the album using only the confirmed photos.

## Completion criteria

Report completion only after receiving a real album-creation success result. Waiting for confirmation, waiting for approval, or receiving only a request ID does not count as completion.
```

When writing in practice, also record which public CLI capabilities this Skill uses and the experts corresponding to those capabilities. The specific identifiers are subject to the capability catalog.

## 4. Writing rules

### One Skill solves only one clear goal

Do not put unrelated tasks such as "organize files, play music, query surveillance, translate documents" into the same Skill. The clearer the goal, the easier it is for the system to use it in the right scenario.

### Use only capabilities in the capability catalog

The capability catalog is the currently supported scope. Do not infer unlisted CLIs or Actions from product names, UI buttons, or other materials. When the catalog has no key capability, stop the related design and explain the gap.

### Let the corresponding expert perform real NAS operations

The main Skill is responsible for splitting tasks, arranging order, and passing real results; it does not directly execute low-level CLIs. Each task description handed to an expert must fully state the user's object, time or directory scope, constraints, expected result, and empty-result rules; do not write only "process the result of the previous step".

Multi-step tasks must state which real result from the previous step the next step uses, such as a photo ID, file path, or event record. When that result cannot be obtained, stop the dependent steps.

### Do not fabricate results

Do not generate file paths, photo IDs, album IDs, monitoring events, person identities, or completion states out of thin air. If there is no result, report that there is no result; if the result is incomplete, explain what is missing.

### Explicitly handle every state

- `completed`: there is real completion evidence, so completion can be reported.
- `failed`: explain the failed step and the completed part; do not continue depending on the failed result.
- `cancelled`: explain that the task was cancelled.
- `waiting_user`: tell the user what still needs to be provided or selected.
- `waiting_approval`: tell the user which approval is being awaited; do not say it is already complete.

### Protect user data

When deleting, moving, overwriting, creating, modifying permissions, or handling sensitive information such as faces or license plates, you must follow the approval requirements of the capability catalog and the platform. Do not hard-code passwords, tokens, API keys, private keys, or developer personal absolute paths, and do not bypass parameter validation, approval, or auditing.

## 5. Check and release

Before submitting, confirm at least:

- The directory name exactly matches `name`.
- `description` lets the system determine when to use this Skill.
- All CLIs and Actions can be found in the current capability catalog.
- Every expert task description can be understood on its own.
- Query and filter tasks state empty-result handling.
- Steps that modify data state confirmation, approval, and completion evidence.
- `SKILL.md` directly links all references, and the links use safe package-relative paths.
- The document contains no credentials, personal absolute paths, fabricated results, or unreplaced placeholders.

The main current static check limits are: a single file no larger than 1 MB, the entire Skill no larger than 10 MB, no more than 100 files, `name` is 2-64 characters, and `description` is no more than 1024 characters. A `SKILL.md` body over 500 lines produces a warning; it is recommended to move content that genuinely needs on-demand reading into a reference.

Passing the check only means the file structure and static rules pass; it does not mean the Skill has been uploaded to SkillHub, installed on the target NAS, compatible with the target device, or has completed real-device business verification.

Release versions follow SemVer. Existing version directories must not be overwritten; when revising documents or fixing compatibility issues, create a new patch version, and generate `SHA256SUMS` for the release package for post-download verification.
