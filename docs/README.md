<div align="center">

# Guided tour

### From the problem to the proof, in twenty-two short pages

[← Back to the project page](../README.md)

</div>

---

## What you are looking at

**Extortion Case Hub** is a text-only AI Skill for the UGREEN AI NAS. A bus company puts each person's evidence (voice notes, photos, chats, payment captures) in a private folder on its own NAS. The Skill then reads one person at a time, seals every file with a fingerprint (SHA-256), writes a short report per person, and finally crosses those reports to show what several people **share**: the same account, the same photo, the same audio.

It never investigates, accuses or contacts anyone. A match is a shared fact, never proof.

The delivered version is named **`extorsion-case`** (1.0.8). In December 2026 it was tested on a real NAS with a **synthetic** case: a fictional bus line, "Línea 47", with six people and 48 evidence files.

<img src="assets/evidence-wall.jpg" alt="Wall with the 48 synthetic evidence files of the test case, one row per person" width="100%">

---

## The map

```mermaid
flowchart LR
    P["1 · The problem"] --> S["2 · What the Skill does"]
    S --> C["3 · The simulated case"]
    C --> G["4 · Evidence gallery"]
    S --> N["5 · NAS features it uses"]
    N --> R["6 · The run on the NAS"]
    G --> R
    R --> X["7 · Expected vs obtained"]
    X --> W["8 · What people share"]
    X --> D["9 · Promised vs delivered"]
    D --> L["10 · Limits and fixes"]
    L --> F["11 · Safety and privacy"]
    F --> I["12 · Install, test, remove"]
    I --> K["13 · Credits · 14 · FAQ"]
    X --> Q["15 · The saved cards"]
    Q --> PP["16 · The six people"]
    PP --> AN["17 · Anatomy of the reports"]
    L --> SR["18 · Skeptical review"]
    SR --> TM["19 · Threat model"]
    L --> RM["20 · 1.0.9 proposal"]
    RM --> PL["21 · Pilot plan"]
    S --> DD["22 · Design decisions"]
```

| | Page | Read it to learn | Time |
|---|---|---|:---:|
| 1 | [The problem](01-the-problem.md) | Why extortion of transport matters, with sourced figures and the gap this project tries to fill | 4 min |
| 2 | [What the Skill does, and never does](02-what-the-skill-does.md) | The steps, the match rules, the escalation ladder, version history | 5 min |
| 3 | [The simulated case](03-the-simulated-case.md) | The cast, the 20-stop route, three weeks day by day, what was planted and why | 8 min |
| 4 | [The evidence gallery](04-evidence-gallery.md) | Every file, person by person, as tiles; how the folders look on the NAS | 6 min |
| 5 | [Which NAS features it uses](05-how-it-uses-the-nas.md) | Capability by capability: used, partly used, only designed, not used, with proof | 6 min |
| 6 | [The run on the real NAS](06-the-run-on-the-nas.md) | What happened, step by step, with screenshots, animations and timings | 7 min |
| 7 | [Results: expected vs obtained](07-results-expected-vs-obtained.md) | Every scenario, per person, and the 22-point checklist of the company report | 8 min |
| 8 | [What the people share](08-what-people-share.md) | Account, photo, audio, video, alias, phrase, phone: what was found and what was missed | 5 min |
| 9 | [Promised vs delivered](09-promised-vs-delivered.md) | What the project said it would do, and what the NAS showed | 4 min |
| 10 | [Limits, failures and fixes](10-limits-failures-and-fixes.md) | What went wrong, why, and what would fix it | 5 min |
| 11 | [Safety, privacy and misuse](11-safety-privacy-and-misuse.md) | How harm is limited, and where the limits are | 5 min |
| 12 | [Install, test, remove](12-install-test-remove.md) | Reproduce it on your own NAS, and take it away again | 6 min |
| 13 | [Credits and licences](13-credits-and-licenses.md) | Every third-party material with source and licence | 3 min |
| 14 | [FAQ and glossary](14-faq-and-glossary.md) | Short answers and the local terms | 3 min |
| 15 | [The saved cards](15-the-saved-cards.md) | The nine files the NAS saved, audited byte by byte against the real evidence and the answer sheet | 8 min |
| 16 | [The six people](16-the-six-people.md) | Each person's story, evidence and card, with what the Skill got right and wrong | 7 min |
| 17 | [Anatomy of the reports](17-anatomy-of-the-reports.md) | A real card and the company report, part by part | 6 min |
| 18 | [A skeptical review](18-skeptical-review.md) | The ten hardest objections, answered with the evidence | 5 min |
| 19 | [Threat model](19-threat-model.md) | Risks to people, what the Skill does about each and what it cannot do; the legal frame in Peru | 5 min |
| 20 | [A proposal for 1.0.9](20-roadmap-1.0.9-proposal.md) | One change per failure seen on the NAS (not yet tested) | 3 min |
| 21 | [Pilot plan](21-pilot-plan.md) | How a pilot with one real line would work, with consent (not yet done) | 3 min |
| 22 | [Design decisions](22-design-decisions.md) | How the Skill got its shape, version by version, and why each rule exists | 4 min |

All figures on these pages come from one place: [`NUMBERS.md`](../NUMBERS.md).

---

## Pick your path

| If you want to... | Go to |
|---|---|
| See the evidence and the screens quickly | [4](04-evidence-gallery.md) → [6](06-the-run-on-the-nas.md) |
| Judge whether it works | [7](07-results-expected-vs-obtained.md) → [16](16-the-six-people.md) → [15](15-the-saved-cards.md) → [18](18-skeptical-review.md) |
| Understand the outputs | [17](17-anatomy-of-the-reports.md) |
| Know the risks to people | [19](19-threat-model.md) → [11](11-safety-privacy-and-misuse.md) |
| Know which parts of the NAS it relies on | [5](05-how-it-uses-the-nas.md) |
| Check that the claims match the proof | [9](09-promised-vs-delivered.md) |
| Try it yourself | [12](12-install-test-remove.md) |
| Check licences and data safety | [11](11-safety-privacy-and-misuse.md) → [13](13-credits-and-licenses.md) |

---

## Files outside these pages

| Location | What it holds |
|---|---|
| [`../release/`](../release/README.md) | The delivered Skill, `extorsion-case` 1.0.8: ZIP, unpacked files, checksum and check result |
| [`../nas-validation/`](../nas-validation/README.md) | The run report, the [file-by-file results](../nas-validation/PER-FILE-RESULTS.md) and the [nine saved files](../nas-validation/outputs/README.md) |
| [`../datos-prueba/nas-day-english/`](../datos-prueba/nas-day-english/README.md) | The exact synthetic case that was run on the NAS, with its answer sheets (never upload those to a NAS) |
| [`../design-v2/extortion-case-hub/`](../design-v2/extortion-case-hub/SKILL.md) | The fuller v2 design of the Skill |
| [`PANORAMA-EXTORSION.md`](../archive/working-notes-es/PANORAMA-EXTORSION.md) | Longer background on extortion in Peru, in Spanish |

---

## Three things to keep in mind

1. **Everything here is synthetic.** Names, numbers, accounts and plates are invented. The only real material is public statistics and public-licence photographs, listed in [credits](13-credits-and-licenses.md).
2. **The Skill produces a report, nothing else.** What to do with it belongs to people.
3. **Failures are shown.** The video that was missed, the wrong level, the report that would not save: all are on [page 10](10-limits-failures-and-fixes.md) with the screenshots.
