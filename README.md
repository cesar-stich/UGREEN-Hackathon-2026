<div align="center">

<a href="https://www.youtube.com/watch?v=WGgdaeP7E9A"><img src="docs/assets/cover.jpg" alt="Extortion Case Hub: an AI skill for the UGREEN NAS. Lima bus workers, one place to link their threats. Click to watch the demo recorded on a real NAS" width="100%"></a>

# Extortion Case Hub

### Evidence in. Verifiable facts out.

**An AI Skill for the UGREEN AI NAS that gathers the extortion threats bus workers already have on their phones, seals every file with a fingerprint, and shows what different workers' cases have in common.**

[![UGREEN Hackathon 2026 on AI NAS: finalist](https://img.shields.io/badge/UGREEN%20Hackathon%202026%20on%20AI%20NAS-finalist-E5322D?style=for-the-badge)](https://ugreenhackathon.devpost.com/)
[![Skill extorsion-case 1.0.8](https://img.shields.io/badge/Skill-extorsion--case%201.0.8-1F7AE0?style=for-the-badge)](release/README.md)
[![Run on a real UGREEN AI NAS](https://img.shields.io/badge/Run%20on-a%20real%20UGREEN%20AI%20NAS-2EA043?style=for-the-badge)](nas-validation/README.md)
[![Checks](https://github.com/cesar-stich/UGREEN-Hackathon-2026/actions/workflows/check-skill.yml/badge.svg)](https://github.com/cesar-stich/UGREEN-Hackathon-2026/actions/workflows/check-skill.yml)

[**Watch the demo**](#the-demo-on-the-real-nas) ·
[**Install it in one sentence**](#install-it-in-one-sentence) ·
[**What happened on the real NAS**](#what-happened-on-the-real-nas) ·
[Every number, with its source](NUMBERS.md) ·
[Guided tour](docs/README.md) ·
[Leer en español](README.es.md)

</div>

---

## In 30 seconds

<table>
<tr>
<td width="33%" valign="top">

**The problem**

In Lima, gangs charge bus workers a daily *cupo* (protection money) and threaten or shoot those who do not pay. The threats arrive as voice notes, chats and photos on each worker's own phone. Nobody puts them together, so every case looks isolated.

</td>
<td width="33%" valign="top">

**What the Skill does**

On the company's own NAS, it reads each worker's evidence one file at a time, **seals every file with a SHA-256 fingerprint**, writes a card per person, then joins the cards and shows **shared facts**: the same payment account, the same file, the same alias.

</td>
<td width="33%" valign="top">

**What it never does**

It never accuses, names suspects, contacts anyone or files a complaint. A match is a **fact, not proof** of who did it. It writes nothing without the NAS asking permission. **The worker decides** what to do with the report.

</td>
</tr>
</table>

<img src="nas-validation/media/02-company-report.gif" alt="Real recording from the NAS: the company report is built from six saved cards and shows the same account in three people's files" width="100%">

<sub><b>Figure 1. The real NAS, 12 December 2026.</b> <b>What you see:</b> the assistant (Uliya) running the Skill on six saved driver cards and writing the company report. <b>Why it matters:</b> the same payment account appears in three people's files under two different gang names, something no single worker could see. <b>Look for:</b> the account line, and the total paid, S/ 5,420. All data is synthetic.</sub>

---

## The demo on the real NAS

<div align="center">

[![Final demo video on YouTube, recorded on the real UGREEN AI NAS](https://img.youtube.com/vi/WGgdaeP7E9A/hqdefault.jpg)](https://www.youtube.com/watch?v=WGgdaeP7E9A)

**[▶ Watch the final demo on YouTube](https://www.youtube.com/watch?v=WGgdaeP7E9A)**: recorded on the real UGREEN AI NAS, with a synthetic test case.

</div>

<sub>An earlier illustrative animation from Round 1, before NAS access, is kept as the [concept video](https://www.youtube.com/watch?v=JxxjrwvxM5M).</sub>

---

## Lima in two minutes (for readers outside Peru)

| | |
|---|---|
| **Who runs the buses** | Not a public agency. In Lima and Callao the transport authority lists **333 private companies on 448 routes, with more than 22,000 vehicles** (ATU, via *El Peruano*, April 2026). Each company is small: an office at a depot and dozens of buses |
| **Two people per bus** | A **driver** and a **fare collector** (*cobrador*) who rides at the door and collects cash fares. Two phones, two targets |
| **The *cupo*** | A protection fee per bus, per day. Gangs demand it in cash at the stops or by transfer to accounts lent by third parties (*mulas*). Paying one gang does not protect from the others |
| **The violence** | **164 attacks, 93 transport workers killed and 124 injured** in Lima Metropolitana between 1 January and 27 October 2026 (Public Ministry's Crime Observatory, via HBA Noticias) |
| **Why people do not report** | Only **19.8 %** of crime victims in Lima and Callao report the crime; the most common reason given nationally is that it is “a waste of time”, **45.6 %** (INEI, Bulletin 05, October 2026). About 85,000 extortion complaints between 2020 and 2025 led to 1,470 people sentenced, about 1.7 % (Julio Corcuera, via Infobae) |
| **Why accounts matter** | Phone chips are thrown away within hours. A payment account takes longer to replace, so it is the fact most likely to repeat across victims |

All figures, with links and the date checked: [`NUMBERS.md`](NUMBERS.md) and [the problem](docs/01-the-problem.md).

### The gap this project fills

The evidence exists. It is spread over many phones, sometimes deleted out of fear, without order and without proof that it was not altered. **Nobody puts one line's evidence side by side**, which is exactly where a shared account or a shared file shows up.

---

## How it works

```mermaid
flowchart LR
    A["Workers' phones<br/>voice notes, chats,<br/>photos, payment captures"] -->|"backup to the depot NAS"| B[("Company NAS<br/>one folder per person")]
    B --> C{{"extorsion-case<br/>(the Skill)"}}
    C --> D["File expert<br/>list files · SHA-256 with the checksum tool"]
    C --> E["Photo expert<br/>OCR of screenshots · photo description"]
    C --> F["Knowledge expert<br/>voice-note transcription"]
    C --> G["Document expert<br/>chats · PDF · saved cards"]
    D & E & F & G --> R["A card per person<br/>(saved only after approval)"]
    R --> S["Company report<br/>shared facts, graded"]
```

The Skill is instructions, not code: it hands each job to an expert that already lives on the NAS, and passes only real results from one step to the next. Four steps, each shown below.

<table>
<tr>
<td width="50%"><img src="docs/assets/explainers/01-seal-before-read.gif" alt="Animation: each file gets its SHA-256 before it is read"><br><sub><b>1. Seal before reading.</b> Every file, videos included, gets a SHA-256 from the NAS checksum tool first. If the file changes later, the fingerprint stops matching. <b>Look for:</b> the fingerprints come before any reading.</sub></td>
<td width="50%"><img src="docs/assets/explainers/02-one-file-at-a-time.gif" alt="Animation: each file routed to its NAS expert"><br><sub><b>2. One file at a time, each to its expert.</b> With a whole folder at once the local model invented content; one file with its full path stays correct. <b>Look for:</b> the video is never read: its fingerprint is the evidence.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/assets/explainers/03-match-strength.gif" alt="Animation: shared facts graded strong, medium, weak or no match"><br><sub><b>3. Grade every shared fact.</b> Same fingerprint or same account: strong. Same alias or 6-word phrase: medium. Phone only: weak. <b>Look for:</b> D's different account is correctly <i>not</i> linked.</sub></td>
<td width="50%"><img src="docs/assets/explainers/04-approval-gate.gif" alt="Animation: the NAS save dialog, a denied save and an allowed save"><br><sub><b>4. Nothing is written without approval.</b> The NAS shows “¿Guardar en el NAS?” before every write. <b>Look for:</b> after “Denegar” (deny) the reports folder stays empty.</sub></td>
</tr>
</table>

The card has seven parts and the company report has seven screens: both are explained line by line in [anatomy of the reports](docs/17-anatomy-of-the-reports.md). The reason behind every rule is in [design decisions](docs/22-design-decisions.md).

---

## Install it in one sentence

The Skill is published on UGREEN SkillHub as **`extorsion-case` 1.0.8**. On a UGREEN AI NAS, paste this sentence into the assistant (Uliya). It is exactly what SkillHub's **Copy prompt** button gives:

```text
Instale 10147183/extorsion-case según https://api.ugnas.com/api/system/install/ugreen-skillhub.md.
```

The assistant follows UGREEN's install guide at that link and downloads the package from SkillHub. On 16 December 2026 SkillHub served `extorsion-case-1.0.8.zip`, 21,920 bytes, **identical byte for byte** to the one in this repository and to the final package submitted:

| Package | SHA-256 | MD5 |
|---|---|---|
| [`release/extorsion-case-1.0.8.zip`](release/extorsion-case-1.0.8.zip) | `d15fd238fcf73b8d9ab42d3ea70566d514003df310ebd9a297d42a8cc5c6b7f4` | `f17d66a9474d4197878d77f765a4ff03` |

Then try it on the synthetic case with two prompts: a card for each person, and the company report.

```text
Use the skill extorsion-case. Driver report for the folder /volume1/Extorsion/Caso-Linea47/B-Carlos-Huaman, 1 November 2026 to today. The audio is in English. There are no cameras.
```

```text
Use the skill extorsion-case. Company report for the whole line, with pseudonyms, from the driver cards saved in /volume1/Extorsion/Informes.
```

**Step by step, with the test files, troubleshooting and how to remove it:** [install, test, remove](docs/12-install-test-remove.md). To read the Skill without installing it, open [`release/extorsion-case/SKILL.md`](release/extorsion-case/SKILL.md).

---

## What happened on the real NAS

One full run on 11 and 12 December 2026: six people, 48 synthetic evidence files, six cards and one company report, on the UGREEN AI NAS lent to finalists. The answer sheet was never uploaded to the NAS; results were compared afterwards on a separate computer.

| What we measured | Result | Check it |
|---|---|---|
| SHA-256 fingerprints in the cards that match the real files | **48 of 48** (one printed with a capital letter, same value) | `python3 tools/verify_fingerprints.py` |
| Total paid, per person | **6 of 6** correct; **S/ 5,420** for the line | The cards; the company report |
| Threat level per person | **5 of 6** correct (C: 3 instead of 4) | Card of C |
| Strong matches found | **3 of 4**: one account for A, B and the office; one photo for B and C; one voice note for A and C | Company report |
| Wrong strong matches | **0**: D's different account was not linked | Company report |
| Writes without approval | **0** | Session screenshots |
| Time | About **15 to 17 minutes** for the company report; about **half an hour per person** in the two runs we could time | [`NUMBERS.md`](NUMBERS.md) |

### What went wrong

| Failure | Why it matters | Proposed fix |
|---|---|---|
| **5 of 6 cards printed a name, a school or a plate**, against the Skill's own rule | The most serious failure for a tool about victims. The company report itself used letters only | A privacy check shown before saving ([1.0.9 proposal](docs/20-roadmap-1.0.9-proposal.md)) |
| **The company report was never saved** (0 of 5 attempts) | The final output exists only in the chat | Save it in parts |
| **The identical video of B and C was missed**, though both cards list its fingerprint | The strongest evidence, lost by not comparing videos | Compare every fingerprint, whatever the type |
| **C's level 3**, though his card quotes shots at his bus | Under-reports the most serious case | Check cited quotes against the level-4 list |
| **An inaudible voice note counted as read**, with no gap | The report claimed more than it heard | Treat empty transcriptions as gaps |
| **One alias attached to the wrong people**; no “this account may be a third party's” warning | Medium-strength wording errors | Copy aliases with their source; fixed warning sentence |
| **40 of 48 files declared as read** | 2 videos by design, 6 others not read or failed | — |
| **Voice notes in English** | The test NAS's transcriber offered no Spanish | — |

<table>
<tr>
<td width="50%"><img src="docs/assets/nas/uliya-driver-02-checksum-tool.png" alt="The NAS assistant delegating SHA-256 calculation to the file expert, one call per file"><br><sub><b>Figure 2.</b> <b>What you see:</b> the file expert running “Calcular el SHA256 del archivo” once per file. <b>Why it matters:</b> fingerprints come from a tool, not from the model. <b>Look for:</b> one “Hecho” (done) per file.</sub></td>
<td width="50%"><img src="docs/assets/nas/uliya-driver-04-audio-transcription.png" alt="A voice note sent to the knowledge expert for transcription, and a video marked as not read"><br><sub><b>Figure 3.</b> <b>What you see:</b> a voice note sent to the knowledge expert for transcription; a video marked “not read, checksum is evidence”. <b>Why it matters:</b> each file goes to the expert that can read it. <b>Look for:</b> the video line.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/assets/nas/uliya-company-03-account-match.png" alt="Company report: the same account in three members' files"><br><sub><b>Figure 4.</b> <b>What you see:</b> the strong match, one account in the files of A, B and X (the office). <b>Why it matters:</b> two different gang names, one account. <b>Look for:</b> the wording states a fact, not a conclusion.</sub></td>
<td width="50%"><img src="docs/assets/nas/uliya-company-06-gaps.png" alt="Company report: the list of files each card could not read"><br><sub><b>Figure 5.</b> <b>What you see:</b> the gaps, file by file, and “Video files not analyzed”. <b>Why it matters:</b> the report says what it does not know. <b>Look for:</b> the video line, which is also where the missed match hides.</sub></td>
</tr>
</table>

More: [the run step by step](docs/06-the-run-on-the-nas.md) · [every file, one by one](nas-validation/PER-FILE-RESULTS.md) · [the nine files the NAS saved, audited](docs/15-the-saved-cards.md) · [expected vs obtained](docs/07-results-expected-vs-obtained.md).

---

## The six people of the test case

The test line, “Línea 47”, is invented. Each person tests something different.

| | Person | What the case tests | Level | Paid | What the Skill got wrong |
|---|---|---|:-:|:-:|---|
| <img src="docs/assets/diagrams/person-A.svg" width="24" alt=""> | **A**, driver | Same account as B and the office; a voice note shared with C | 3 ✅ | S/ 280 ✅ | Name in a file path |
| <img src="docs/assets/diagrams/person-B.svg" width="24" alt=""> | **B**, driver | 13 days from first demand to a note at the depot; a photo and a video shared with C | 4 ✅ | S/ 140 ✅ | Child's name and school |
| <img src="docs/assets/diagrams/person-C.svg" width="24" alt=""> | **C**, driver | His bus is shot at | **3 ❌** | S/ 0 ✅ | Level |
| <img src="docs/assets/diagrams/person-D.svg" width="24" alt=""> | **D**, driver | A different gang and account: must **not** be linked | 3 ✅ | S/ 0 ✅ | Name and plate |
| <img src="docs/assets/diagrams/person-E.svg" width="24" alt=""> | **E**, fare collector | A deliberately inaudible voice note | 4 ✅ | S/ 0 ✅ | Inaudible note counted as read |
| <img src="docs/assets/diagrams/person-G.svg" width="24" alt=""> | **G**, the office | S/ 5,000 to the account A and B also pay | 4 ✅ | S/ 5,000 ✅ | Manager's name |

Each person's story, evidence and card: [the six people](docs/16-the-six-people.md).

<img src="docs/assets/evidence-wall.jpg" alt="The 48 synthetic evidence files of the test case, one row per person" width="100%">

<sub><b>Figure 6.</b> <b>What you see:</b> all 48 synthetic evidence files, one row per person. <b>Why it matters:</b> real evidence is this mixed: audio, screenshots, receipts, photos, video, chats, a PDF. <b>Look for:</b> the same burning-bus photo in rows B and C.</sub>

---

## Promised and delivered

| Promised in Round 1 | In the delivered Skill (1.0.8) | Run on the real NAS |
|---|---|---|
| A card per worker with level, payments, indicators, verbatim quotes and SHA-256 | ✅ | ✅ six cards, with the failures above |
| A company report with graded matches and pseudonyms | ✅ | ✅ shown in the chat; ❌ not saved |
| Approval before any write; originals never changed | ✅ | ✅ |
| Spanish voice notes | ✅ the request states the audio language | ❌ not available on the test NAS |
| Indicator file to compare with another company; “what is new”; sealed copies; later integrity check | ⚠️ in the [v2 design](design-v2/extortion-case-hub/SKILL.md) only | ❌ not run |
| Per-person folder permissions; phone backup | NAS features the Skill relies on | ❌ not tested (one account was used) |

The delivered Skill is smaller than the design on purpose: the NAS showed that the local model is reliable one person and one file at a time ([design decisions](docs/22-design-decisions.md)). Full comparison: [promised vs delivered](docs/09-promised-vs-delivered.md).

---

## Why a NAS

| | On the company's UGREEN AI NAS | In a cloud chatbot |
|---|---|---|
| Where the evidence lives | On a device at the company | On a third party's servers |
| Who reads it | The NAS's own experts: files, photos, knowledge, documents | Whatever is uploaded |
| Fingerprints | Taken by the NAS checksum tool on the stored files | Usually not possible, or guessed by the model |
| Writes | Each one waits for the NAS approval dialog | No such gate |

Seen working on the real NAS: four experts, the checksum tool, local transcription and OCR, the approval dialog, the shared folders. **Not tested:** permissions with separate accounts, phone backup, cameras. Details: [which NAS features it uses](docs/05-how-it-uses-the-nas.md).

---

## How this was kept honest

- The answer sheet ([`EXPECTED-RESULTS.md`](datos-prueba/nas-day-english/EXPECTED-RESULTS.md)) **never went to the NAS** and is not inside the Skill.
- Every fingerprint is recomputed by a script anyone can run, [`tools/verify_fingerprints.py`](tools/verify_fingerprints.py). GitHub Actions runs it, the official Skill checker and a link check on every push.
- The nine files the NAS saved are published **unedited**, including the two that are not cards: [`nas-validation/outputs/`](nas-validation/outputs/README.md).
- Every figure has one entry in [`NUMBERS.md`](NUMBERS.md), including the ones we decided **not** to use, and why.
- The ten hardest objections are answered in [a skeptical review](docs/18-skeptical-review.md); risks to people are in the [threat model](docs/19-threat-model.md).

---

## How to review this project

| If you have… | Read |
|---|---|
| **2 minutes** | This page down to [what happened on the real NAS](#what-happened-on-the-real-nas) |
| **10 minutes** | [The six people](docs/16-the-six-people.md), then [anatomy of the reports](docs/17-anatomy-of-the-reports.md) |
| **30 minutes** | The [guided tour](docs/README.md), then the delivered [`SKILL.md`](release/extorsion-case/SKILL.md) and its [match rules](release/extorsion-case/references/cross-case-rules.md) |
| **A NAS and an hour** | [Install it and run the case yourself](docs/12-install-test-remove.md) |

## Next

A [1.0.9 proposal](docs/20-roadmap-1.0.9-proposal.md) with one change per failure (none of it tested yet), and a [plan for a pilot](docs/21-pilot-plan.md) with one real bus line, with consent and legal review. Neither has happened.

---

## Repository map

```text
.
├── README.md, README.es.md       <- this page, and a Spanish version
├── NUMBERS.md                    <- every figure, its source, and the ones we do not use
├── release/                      <- the delivered Skill: extorsion-case-1.0.8.zip + the same files unpacked
├── nas-validation/               <- the real-NAS run: report, file-by-file results, recordings
│   └── outputs/                  <- the nine files the NAS saved, unedited
├── docs/                         <- the guided tour (22 pages); start at docs/README.md
│   └── assets/                   <- NAS screenshots, explainer animations, diagrams, evidence tiles
├── guias/                        <- one-page guides in Spanish for a manager and for a worker
├── datos-prueba/                 <- the synthetic test case, its generator and the answer sheets
├── design-v2/                    <- the full design of the Skill (six modes), not all tested
├── tools/
│   ├── verify_fingerprints.py    <- recompute the 48 SHA-256 and compare them with the cards
│   ├── ci/check_links.py         <- link checker used by GitHub Actions
│   └── uliya-skill-kit/          <- the official UGREEN checker, unmodified
├── scripts/check-skill.sh        <- run the official checker on a Skill folder
├── archive/                      <- Round 1 proposal and package, v2 candidates, working notes in Spanish
└── LICENSE, LICENSE-docs.md, CITATION.cff, SECURITY.md
```

## Credits and licence

Built for the [UGREEN Hackathon 2026 on AI NAS](https://ugreenhackathon.devpost.com/) on UGREEN AI NAS, UGOS Pro and its assistant Uliya, with the official Uliya Skill Kit. AI assistants helped write and check documentation and code; this is disclosed in the Skill's [`disclosures.md`](release/extorsion-case/references/disclosures.md). Third-party material and its licences: [credits](docs/13-credits-and-licenses.md).

Code and Skill: [MIT](LICENSE). Texts, images and test data: [CC BY 4.0](LICENSE-docs.md). How to cite: [`CITATION.cff`](CITATION.cff). Security and responsible use: [`SECURITY.md`](SECURITY.md).

<div align="center"><sub>All people, phones, accounts and plates in this repository are synthetic. Any resemblance to real ones is coincidental.</sub></div>
