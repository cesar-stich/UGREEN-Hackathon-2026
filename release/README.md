# Release: `extorsion-case` 1.0.8

This is the **delivered Skill**: the version that was published on SkillHub under the name `extorsion-case` and that was installed and run on a real UGREEN AI NAS on 11 and 12 December 2026.

| File | What it is |
|---|---|
| [`extorsion-case-1.0.8.zip`](extorsion-case-1.0.8.zip) | The package, exactly as delivered: `SKILL.md` plus seven reference files. Text only: no scripts, no binaries, no separate manifest. About 45 KB unpacked |
| [`extorsion-case/`](extorsion-case/) | The same files, unpacked so they can be read in the browser. The folder is named like the Skill because the official checker requires it |

**ZIP SHA-256:** `d15fd238fcf73b8d9ab42d3ea70566d514003df310ebd9a297d42a8cc5c6b7f4`
**ZIP MD5:** `f17d66a9474d4197878d77f765a4ff03` · **Size:** 21,920 bytes

This ZIP is the final package that was submitted. On 16 December 2026, SkillHub's public download service served the same file, byte for byte, for the install identifier `10147183/extorsion-case`.

## Install from SkillHub

Paste this sentence into the NAS assistant (Uliya). It is what SkillHub's **Copy prompt** button gives:

```text
Instale 10147183/extorsion-case según https://api.ugnas.com/api/system/install/ugreen-skillhub.md.
```

Full steps: [`docs/12-install-test-remove.md`](../docs/12-install-test-remove.md).

## How this relates to the rest of the repository

| | `extorsion-case` 1.0.8 (this folder) | `extortion-case-hub/` (the v2 design) |
|---|---|---|
| Status | Delivered, installed and tested on the real NAS | Full design, statically verified; only the parts shared with 1.0.8 were tested |
| Shape | One person per request, a card per person, then a company report | Six modes and twelve steps, including an indicator file, comparison with another company, sealed copies and an integrity check |

## Static check

The delivered package was checked with the official checker in [`tools/uliya-skill-kit/`](../tools/uliya-skill-kit/) (`node tools/uliya-skill-kit/scripts/check-skill.mjs <folder>`), read-only, without a network.

```text
status:   static-pass
errors:   0
warnings: 0
info:     0
files:    SKILL.md + 7 references (SHA-256 of each is printed by the checker)
```

`static-pass` is a **local static validation only**. It does not prove that the Skill is uploaded, installed or works; the real-NAS run in [`nas-validation/`](../nas-validation/README.md) is the evidence for that, with its failures.

## Install, test, remove

See [`docs/12-install-test-remove.md`](../docs/12-install-test-remove.md).
