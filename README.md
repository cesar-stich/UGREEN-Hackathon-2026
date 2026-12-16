<div align="center">

<a href="https://www.youtube.com/watch?v=WGgdaeP7E9A"><img src="docs/assets/cover.jpg" alt="Extortion Case Hub: an AI skill for the UGREEN NAS. Lima bus workers, one place to link their threats. Click to watch the demo recorded on a real NAS" width="100%"></a>

### Evidence in. Verifiable facts out.

🏆 **One of the 30 finalists of the [UGREEN Hackathon 2026 on AI NAS](https://ugreenhackathon.devpost.com/), out of 2,900 participants on Devpost.**<br>⏳ *Winners not announced yet: Devpost says “Winners announced soon”.*

An AI Skill for the **UGREEN AI NAS** that gathers the extortion threats bus workers already have on their phones,<br>seals every file with a **SHA-256 fingerprint**, and shows what different workers' cases have in common.

[![UGREEN Hackathon 2026 on AI NAS: top 30 finalist of 2,900 participants](https://img.shields.io/badge/UGREEN%20Hackathon%202026-Top%2030%20finalist%20of%202%2C900-E5322D?style=flat-square)](https://ugreenhackathon.devpost.com/)
[![Skill extorsion-case 1.0.8](https://img.shields.io/badge/Skill-extorsion--case%201.0.8-1F7AE0?style=flat-square)](release/README.md)
[![Run on a real NAS](https://img.shields.io/badge/run%20on-a%20real%20NAS-2EA043?style=flat-square)](nas-validation/README.md)
[![Checks](https://github.com/cesar-stich/UGREEN-Hackathon-2026/actions/workflows/check-skill.yml/badge.svg)](https://github.com/cesar-stich/UGREEN-Hackathon-2026/actions/workflows/check-skill.yml)

**[▶ Video](https://www.youtube.com/watch?v=WGgdaeP7E9A)** &nbsp;·&nbsp; **[Install](#install-in-one-sentence)** &nbsp;·&nbsp; **[Results](#results-on-a-real-nas)** &nbsp;·&nbsp; **[How it works](#how-it-works)** &nbsp;·&nbsp; **[Every number](NUMBERS.md)** &nbsp;·&nbsp; **[Español](README.es.md)**

</div>

---

<table>
<tr>
<td width="33%" valign="top">

### 🚌 The problem
In Lima, gangs charge bus workers a daily *cupo* and threaten or shoot those who do not pay. The threats land on each worker's own phone, so **every case looks isolated**.

</td>
<td width="33%" valign="top">

### 🔗 What it does
On the company's own NAS it reads each worker's evidence **one file at a time**, seals every file, writes a card per person, then shows **shared facts**: the same account, the same file, the same alias.

</td>
<td width="33%" valign="top">

### 🛑 What it never does
It never accuses, names suspects, contacts anyone or files a complaint. **A match is a fact, not proof.** Nothing is written without the NAS approval. **The worker decides.**

</td>
</tr>
</table>

## Results on a real NAS

<img src="docs/assets/results-card.png" alt="Results on a real UGREEN AI NAS: 48 of 48 fingerprints correct, S/ 5,420 total paid exact, 3 of 4 strong matches found, 5 of 6 threat levels correct, 0 writes without approval. What failed: 5 of 6 cards printed a name, a school or a plate; the company report could not be saved; the identical video shared by B and C was missed and one level was too low" width="100%">

<img src="nas-validation/media/02-company-report.gif" alt="Real recording from the NAS: the company report built from six saved cards, showing the same account in three people's files" width="100%">

<sub>The real NAS, 12 December 2026: one account appears in three people's files under two different gang names, something no single worker could see. All data is synthetic.</sub>

<details>
<summary><b>All results and failures, with how to check each one</b></summary>

<br>

| What we measured | Result | Check it |
|---|---|---|
| SHA-256 fingerprints in the cards that match the real files | **48 of 48** (one printed with a capital letter) | `python3 tools/verify_fingerprints.py` |
| Total paid | **6 of 6** people; **S/ 5,420** for the line | The cards; the company report |
| Threat level | **5 of 6** (C: 3 instead of 4) | Card of C |
| Strong matches | **3 of 4**: one account for A, B and the office; one photo for B and C; one voice note for A and C | Company report |
| Wrong strong matches | **0**: D's different account was not linked | Company report |
| Writes without approval | **0** | Session screenshots |
| Time | About **15–17 min** for the company report; about **30 min per person** in the two runs we could time | [`NUMBERS.md`](NUMBERS.md) |

| What failed | Proposed fix |
|---|---|
| 5 of 6 cards printed a name, a school or a plate | A privacy check shown before saving |
| The company report was never saved (0 of 5 attempts) | Save it in parts |
| The identical video of B and C was missed | Compare every fingerprint, whatever the file type |
| C's level 3, though his card quotes shots at his bus | Check cited quotes against the level-4 list |
| An inaudible voice note counted as read | Treat empty transcriptions as gaps |
| One alias given to the wrong people; no third-party-account warning | Copy aliases with their source; a fixed warning |
| 40 of 48 files declared as read; voice notes in English (no Spanish on the test NAS) | — |

The fixes are a [proposal for 1.0.9](docs/20-roadmap-1.0.9-proposal.md), not yet tested. More: [the run step by step](docs/06-the-run-on-the-nas.md) · [every file](nas-validation/PER-FILE-RESULTS.md) · [the nine saved files, audited](docs/15-the-saved-cards.md).

</details>

## How it works

The Skill is instructions, not code. It hands each job to an expert that already lives on the NAS (files, photos, knowledge, documents) and passes only real results from one step to the next.

<table>
<tr>
<td width="50%"><img src="docs/assets/explainers/01-seal-before-read.gif" alt="Animation: each file gets its SHA-256 before it is read"><br><sub><b>1 · Seal first.</b> Every file gets its SHA-256 from the NAS checksum tool before anyone reads it.</sub></td>
<td width="50%"><img src="docs/assets/explainers/02-one-file-at-a-time.gif" alt="Animation: each file routed to its NAS expert"><br><sub><b>2 · One file at a time.</b> Each file goes to the expert that can read it; videos are fingerprinted, not read.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/assets/explainers/03-match-strength.gif" alt="Animation: shared facts graded strong, medium, weak or no match"><br><sub><b>3 · Grade what is shared.</b> Same file or account: strong. Same alias or phrase: medium. Phone only: weak.</sub></td>
<td width="50%"><img src="docs/assets/explainers/04-approval-gate.gif" alt="Animation: the NAS save dialog, a denied save and an allowed save"><br><sub><b>4 · Ask before writing.</b> “¿Guardar en el NAS?” appears before every write. Denied means nothing saved.</sub></td>
</tr>
</table>

<sub>The card and the company report, explained part by part: [anatomy of the reports](docs/17-anatomy-of-the-reports.md). Why each rule exists: [design decisions](docs/22-design-decisions.md).</sub>

## Install in one sentence

Published on UGREEN SkillHub as **`extorsion-case` 1.0.8**. On a UGREEN AI NAS, paste this into the assistant (Uliya):

```text
Instale 10147183/extorsion-case según https://api.ugnas.com/api/system/install/ugreen-skillhub.md.
```

Then ask for one card per worker, and then for the company report:

```text
Use the skill extorsion-case. Driver report for the folder /volume1/Extorsion/Caso-Linea47/B-Carlos-Huaman, 1 November 2026 to today. The audio is in English. There are no cameras.
```

```text
Use the skill extorsion-case. Company report for the whole line, with pseudonyms, from the driver cards saved in /volume1/Extorsion/Informes.
```

The package SkillHub serves is identical, byte for byte, to [`release/extorsion-case-1.0.8.zip`](release/extorsion-case-1.0.8.zip): SHA-256 `d15fd238fcf73b8d9ab42d3ea70566d514003df310ebd9a297d42a8cc5c6b7f4`, MD5 `f17d66a9474d4197878d77f765a4ff03`.<br>
**[Full guide: test files, troubleshooting, removal →](docs/12-install-test-remove.md)** &nbsp;·&nbsp; [Read the Skill without installing it](release/extorsion-case/SKILL.md)

## More

<details>
<summary><b>🇵🇪 Lima in two minutes</b>: who runs the buses, what a <i>cupo</i> is, the numbers</summary>

<br>

| | |
|---|---|
| **Who runs the buses** | Not a public agency: **333 private companies on 448 routes, with more than 22,000 vehicles** in Lima and Callao (ATU, via *El Peruano*, April 2026). Each company is an office at a depot and dozens of buses |
| **Two people per bus** | A **driver** and a **fare collector** (*cobrador*) at the door. Two phones, two targets |
| **The *cupo*** | A protection fee per bus, per day, paid in cash or to accounts lent by third parties (*mulas*). Paying one gang does not protect from the others |
| **The violence** | **164 attacks, 93 transport workers killed, 124 injured** in Lima Metropolitana, 1 January to 27 October 2026 (Public Ministry's Crime Observatory, via HBA Noticias) |
| **Why people do not report** | Only **19.8 %** of crime victims in Lima and Callao report; the top reason nationally is “a waste of time”, **45.6 %** (INEI, Bulletin 05, Oct 2026). About 85,000 extortion complaints in 2020–2025 led to 1,470 people sentenced, about **1.7 %** (Julio Corcuera, via Infobae) |
| **Why accounts matter** | Phone chips are thrown away within hours; a payment account takes longer to replace, so it is what repeats across victims |

The evidence already exists, spread over many phones. **Nobody puts one line's evidence side by side**, which is exactly where a shared account or file shows up. Sources: [`NUMBERS.md`](NUMBERS.md) · [the problem](docs/01-the-problem.md).

</details>

<details>
<summary><b>👥 The six people of the test case</b></summary>

<br>

| | Person | What the case tests | Level | Paid | What the Skill got wrong |
|---|---|---|:-:|:-:|---|
| <img src="docs/assets/diagrams/person-A.svg" width="22" alt=""> | **A**, driver | Same account as B and the office; a voice note shared with C | 3 ✅ | S/ 280 ✅ | Name in a file path |
| <img src="docs/assets/diagrams/person-B.svg" width="22" alt=""> | **B**, driver | 13 days to a note left at the depot; photo and video shared with C | 4 ✅ | S/ 140 ✅ | Child's name and school |
| <img src="docs/assets/diagrams/person-C.svg" width="22" alt=""> | **C**, driver | His bus is shot at | **3 ❌** | S/ 0 ✅ | Level |
| <img src="docs/assets/diagrams/person-D.svg" width="22" alt=""> | **D**, driver | A different gang and account: must **not** be linked | 3 ✅ | S/ 0 ✅ | Name and plate |
| <img src="docs/assets/diagrams/person-E.svg" width="22" alt=""> | **E**, fare collector | A deliberately inaudible voice note | 4 ✅ | S/ 0 ✅ | Inaudible note counted as read |
| <img src="docs/assets/diagrams/person-G.svg" width="22" alt=""> | **G**, the office | S/ 5,000 to the account A and B also pay | 4 ✅ | S/ 5,000 ✅ | Manager's name |

<img src="docs/assets/evidence-wall.jpg" alt="The 48 synthetic evidence files of the test case, one row per person" width="100%">

Stories, evidence and cards: [the six people](docs/16-the-six-people.md).

</details>

<details>
<summary><b>📋 Promised and delivered</b></summary>

<br>

| Promised in Round 1 | In 1.0.8 | Run on the real NAS |
|---|---|---|
| A card per worker: level, payments, indicators, verbatim quotes, SHA-256 | ✅ | ✅ six cards, with the failures above |
| A company report with graded matches and pseudonyms | ✅ | ✅ in the chat · ❌ not saved |
| Approval before any write; originals never changed | ✅ | ✅ |
| Spanish voice notes | ✅ the request states the language | ❌ not available on the test NAS |
| Indicator file for other companies, “what is new”, sealed copies, integrity check | ⚠️ [v2 design](design-v2/extortion-case-hub/SKILL.md) only | ❌ not run |
| Per-person folder permissions; phone backup | NAS features it relies on | ❌ not tested |

The delivered Skill is smaller on purpose: the NAS showed the local model is reliable one person and one file at a time. Details: [promised vs delivered](docs/09-promised-vs-delivered.md).

</details>

<details>
<summary><b>🔒 Why a NAS, and how this was kept honest</b></summary>

<br>

| | On the company's UGREEN AI NAS | In a cloud chatbot |
|---|---|---|
| Where the evidence lives | On a device at the company | On a third party's servers |
| Who reads it | The NAS's own experts | Whatever is uploaded |
| Fingerprints | The NAS checksum tool, on the stored files | Usually guessed by the model |
| Writes | Each waits for the NAS approval dialog | No such gate |

Not tested: permissions with separate accounts, phone backup, cameras ([NAS features used](docs/05-how-it-uses-the-nas.md)).

- The answer sheet never went to the NAS and is not inside the Skill.
- A script anyone can run recomputes all 48 fingerprints; GitHub Actions runs it, the official Skill checker and a link check on every push.
- The nine files the NAS saved are published unedited, including two that are not cards.
- Every figure has one entry in [`NUMBERS.md`](NUMBERS.md), with the ones we chose **not** to use.
- The ten hardest objections: [skeptical review](docs/18-skeptical-review.md). Risks to people: [threat model](docs/19-threat-model.md).

</details>

<details>
<summary><b>🗂️ Repository map</b></summary>

<br>

```text
release/          the delivered Skill: extorsion-case-1.0.8.zip + the same files unpacked
nas-validation/   the real-NAS run, file-by-file results, recordings, the nine saved files
docs/             the guided tour, 22 pages (start at docs/README.md)
guias/            one-page guides in Spanish for a manager and for a worker
datos-prueba/     the synthetic test case, its generator and the answer sheets
design-v2/        the full six-mode design of the Skill, not all tested
tools/            verify_fingerprints.py, the link checker, the official UGREEN checker (unmodified)
archive/          Round 1 proposal and package, v2 candidates, working notes
NUMBERS.md        every figure and its source
```

</details>

## Explore

| | |
|---|---|
| 🎬 **[Video](https://www.youtube.com/watch?v=WGgdaeP7E9A)** | The demo, recorded on the real NAS |
| 👥 **[The six people](docs/16-the-six-people.md)** | Each person's story, evidence and card |
| 🧩 **[Anatomy of the reports](docs/17-anatomy-of-the-reports.md)** | A real card and the company report, part by part |
| 🔢 **[NUMBERS.md](NUMBERS.md)** | Every figure, its source, and the ones we do not use |
| 🧭 **[Guided tour](docs/README.md)** | 22 short pages, from the problem to the proof |
| 🛣️ **[What comes next](docs/20-roadmap-1.0.9-proposal.md)** | A 1.0.9 proposal and a [pilot plan](docs/21-pilot-plan.md), neither done yet |

<br>

<div align="center"><sub>Built for the <a href="https://ugreenhackathon.devpost.com/">UGREEN Hackathon 2026 on AI NAS</a> · Code and Skill <a href="LICENSE">MIT</a> · Texts and data <a href="LICENSE-docs.md">CC BY 4.0</a> · <a href="CITATION.cff">Cite</a> · <a href="SECURITY.md">Security</a> · <a href="docs/13-credits-and-licenses.md">Credits</a><br>AI assistants helped write and check this project, as disclosed in <a href="release/extorsion-case/references/disclosures.md">disclosures.md</a>.<br>All people, phones, accounts and plates are synthetic.</sub></div>
