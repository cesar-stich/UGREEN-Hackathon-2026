<div align="center">

# Extortion Case Hub — Live run on a real UGREEN AI NAS

### Six people. 48 evidence files. One line-wide report. Nothing written without approval.

![Tested on](https://img.shields.io/badge/Tested%20on-UGREEN%20AI%20NAS%20(UGOS%20Pro)-E5322D?style=for-the-badge)
![Skill](https://img.shields.io/badge/Skill-extorsion--case%201.0.8-1F7AE0?style=for-the-badge)
![Assistant](https://img.shields.io/badge/Uliya-Smart%20Task%20Agent%20·%20on--device-555?style=for-the-badge)
![Fingerprints](https://img.shields.io/badge/SHA--256-48%2F48%20correct-2EA043?style=for-the-badge)
![Date](https://img.shields.io/badge/Run-12%20Dec%202026-777?style=for-the-badge)

**Everything on this page was captured on the hackathon NAS (`hackathon-07`) on 12 December 2026.**
All screenshots are real. All people, plates, phones and accounts are **synthetic** (test case *Línea 47*).

[What we ran](#1-what-we-ran) ·
[Watch it run](#2-watch-it-run) ·
[Results, driver by driver](#3-results-driver-by-driver) ·
[**Every file, one by one**](PER-FILE-RESULTS.md) ·
[The line-wide report](#4-the-line-wide-report) ·
[Scored against the answer key](#5-scored-against-the-answer-key) ·
[Known limitations](#6-known-limitations-and-what-we-learned) ·
[Reproduce it](#8-reproduce-it-yourself)

</div>

---

> **The files themselves.** The nine files that the NAS saved in `Informes` are stored unedited in [`outputs/`](outputs/README.md) and analysed in [`docs/15-the-saved-cards.md`](../docs/15-the-saved-cards.md).

## Why this matters, in one paragraph

In Lima, a bus company's drivers, fare collectors and owner each receive extortion threats on their own phones. Each person sees only their own case. Nobody sees that **three of them are paying the same bank account**, or that **two drivers received the exact same video** from "different" senders. Extortion Case Hub runs **inside the company's own NAS**: everyone drops their evidence in a private folder, the NAS's AI (Uliya) reads it with the Skill, and the owner gets one report that connects the cases with **checkable facts** — fingerprints, account numbers, file names — never accusations.

This page is the evidence that it works on real hardware, including the parts that did not work yet.

---

## 1. What we ran

| | |
|---|---|
| **Hardware** | UGREEN AI NAS, UGOS Pro web desktop (hackathon unit `hackathon-07`) |
| **AI** | Uliya *Smart Task Agent* (the NAS's own on-device model), approval mode **"Ask every time"** |
| **Skill** | `extorsion-case` **1.0.8**, installed from SkillHub, used exactly as published (validator: 0 errors, 0 warnings) |
| **NAS experts used** | `file-agent` (inventory, SHA-256), `photo-agent` (OCR, image description), `knowledge-agent` (audio transcription, save note), `document-agent` (read files with citations) |
| **Test case** | `/volume1/Extorsion/Caso-Linea47` — 6 people, **48 files**: WhatsApp chats (`.txt`), voice notes (`.m4a`), screenshots, wallet receipts, photos, 2 videos, a PDF meeting record, a route file |
| **Who is who** | A, B, C, D, E = drivers and collectors · G = management (owner) · F = empty folder of a new hire |
| **Prompts** | Plain English, one per step, always with full `/volume1/...` paths. **The expected answers were never given to Uliya**; they live outside the Skill in [`datos-prueba/RESPUESTAS-ESPERADAS.md`](../datos-prueba/RESPUESTAS-ESPERADAS.md) |
| **Human control** | Every write needed a click on **"Allow once"**. We only allowed writes inside `/volume1/Extorsion/Informes`. No original file was moved, edited or deleted |

### The workflow, as the owner lives it

```mermaid
flowchart LR
    A[Each person drops evidence<br/>in their own NAS folder] --> B[Driver report<br/>one per person]
    B --> C{Owner approves<br/>'Allow once'}
    C -->|yes| D[Driver card saved<br/>/Extorsion/Informes]
    D --> E[Company report<br/>reads the 6 newest cards]
    E --> F[Strong / medium / weak<br/>matches + total paid]
    F --> G[Owner decides:<br/>report to police or not]
    style C fill:#fff3cd,stroke:#d4a017
    style F fill:#e6f4ea,stroke:#2ea043
```

---

## 2. Watch it run

> Real NAS screen captures, stitched with crossfades. No mock-ups.

<table>
<tr>
<td width="50%" valign="top">

**① The case on the NAS**
Six private folders, one per person, plus the route file.

<img src="media/01-case-folders.gif" alt="NAS Files app: Extorsion > Caso-Linea47 with six folders" width="100%">

</td>
<td width="50%" valign="top">

**② One sentence → the line-wide report**
Uliya lists the saved driver cards, keeps the newest per person, reads them and writes the report.

<img src="media/02-company-report.gif" alt="Uliya building the company report from six driver cards" width="100%">

</td>
</tr>
<tr>
<td width="50%" valign="top">

**③ A fingerprint for every file**
Each driver card ends with an evidence table: type, date and SHA-256.

<img src="media/03-fingerprints.gif" alt="Evidence tables with SHA-256 fingerprints" width="100%">

</td>
<td width="50%" valign="top">

**④ Nothing is written without a human**
Every save stops at *"¿Guardar en el NAS?"* until a person clicks. Here we **denied** a save that targeted the wrong folder.

<img src="media/04-approval-gate.gif" alt="UGOS approval dialog before saving" width="100%">

</td>
</tr>
</table>

---

## 3. Results, driver by driver

Each person's folder was processed with one request:

```text
Use the skill extorsion-case. Driver report for the folder /volume1/Extorsion/Caso-Linea47/<folder>, 1 November 2026 to today. The audio is in English. There are no cameras.
```

> The voice notes on the NAS are in English: the NAS transcriber lists no Spanish, so the case was regenerated with English voices for this test (see [`datos-prueba/nas-day-english/`](../datos-prueba/nas-day-english/README.md)). Spanish proper names (*los de la Curva*, *el Tío*) were sometimes garbled; an independent local transcription shows the same garbling. Details in [Every file, one by one](PER-FILE-RESULTS.md).

We then checked every SHA-256 the NAS printed against `sha256sum` run on an independent copy of the dataset.

| Person | Files | SHA-256 correct | Risk level (expected) | Total paid (expected) | What went right | What went wrong |
|---|:-:|:-:|:-:|:-:|---|---|
| **A** driver | 9 | **9/9** ✅ | **3** (3) ✅ | **S/ 280** (280) ✅ | Account `000-0000001-0-01` read from a screenshot; weekly S/ 140 pattern | Two saves failed before the good card; prints a bus plate |
| **B** driver | 10 | **10/10** ✅ | **4** (4) ✅ | **S/ 140** (140) ✅ | Alias *Los Malditos del Puente*; same account as A | Shows a relative's name and school; an unreadable receipt was not listed as a gap |
| **C** driver | 9 | **9/9** ✅ | 3 (**4**) ❌ | **S/ 0** (0) ✅ | Video and photo hashes identical to B's (verified locally) | Threat screenshot failed to read; card first titled *Member A* and only saved correctly after we asked for the right title |
| **D** driver | 5 | **5/5** ✅ | **3** (3) ✅ | **S/ 0** (0) ✅ | Different account (`…0009…`) correctly **not** matched to the others | One voice memo not transcribed; Uliya asked us to pick a file it already had the path to |
| **E** collector | 6 | **6/6** ✅ | **4** (4) ✅ | **S/ 0** (0) ✅ | Threat timeline and level correct | **The deliberately inaudible voice note was counted as read and not flagged as a gap** (no text from it appears in the card) |
| **G** management | 9 | **9/9** ✅ (one printed with a capital letter) | **4** (4) ✅ | **S/ 5,000** (5,000) ✅ | Receipt to the same account `000-0000001-0-01`; alias *Los Tiburones del Cono* | 2 of 3 audio files not transcribed; card titled *Member X* |
| **Total** | **48** | **48/48** ✅ | **5/6** | **6/6** | | |

<div align="center">
<img src="media/f092.png" alt="Evidence table of driver E with six SHA-256 fingerprints" width="80%">
<br><sub>Driver E's evidence table on the NAS. Every hash matched our independent check.</sub>
</div>

**Time on the NAS:** **about half an hour per person in the two runs whose start and end are visible in the session screenshots (G: 15:10 to 15:39; D: 16:30 to 16:58); the other runs were not timed**; and **about 15 to 17 minutes** for the company report (requested 17:38, complete between 17:54 and 17:56).

---

## 4. The line-wide report

Request (17:38, Lima time):

```text
Use the skill extorsion-case. Company report for the whole line, with pseudonyms, from the driver cards saved in /volume1/Extorsion/Informes.
```

What Uliya did, step by step:

1. Listed the folder and found **9 driver cards** (old attempts included).
2. **Kept only the newest card per person** — exactly the right six, by timestamp.
3. Read the six cards through `document-agent` and wrote the report.

<div align="center">
<img src="media/f031.png" alt="Company report: summary table and strong matches" width="49%">
<img src="media/f041.png" alt="Company report: total paid and evidence for police" width="49%">
</div>

### What the report found

| Strength | Finding | People | Correct? |
|---|---|---|:-:|
| **Strong** | Same account **Caja Sur 000-0000001-0-01** | A, B, G | ✅ |
| **Strong** | Identical photo, SHA-256 `fb98951c…` (burning bus, 20 Nov), different file names | B, C | ✅ |
| **Strong** | Identical voice note, SHA-256 `b0ff0b11…` (25 Nov), different file names | A, C | ✅ |
| Medium | Alias *Los Malditos del Puente* | A, B | ✅ |
| Medium | Same demand pattern: S/ 140 every Monday | A, B | ✅ |
| Weak | Shared phone number `947 000 223` | B, E | ✅ kept as weak: a phone alone is never a link |
| Medium | Alias *los de la Curva* / *el Tío* | A, B | ⚠️ expected A and D: B is wrong, D was missed |
| — | **Total paid by the line: S/ 280 + 140 + 0 + 0 + 0 + 5,000 = S/ 5,420** | all | ✅ |

The report closes with the Skill's fixed safety line: *it stays on the NAS, it is for documentation, and in immediate danger contact the police first.* It names **no suspects**.

---

## 5. Scored against the answer key

The answer key was written **before** the run, while building the dataset, and was never shown to the NAS.

| Check | Result |
|---|---|
| SHA-256 fingerprints equal to an independent `sha256sum` | **48 / 48** (one printed with a capital letter, see the saved cards) |
| Total paid per person | **6 / 6** |
| Risk level per person | **5 / 6** (C: 3 instead of 4) |
| Correct "newest card" selection for the company report | **6 / 6** |
| Strong matches found (account A-B-G, photo B-C, audio A-C, **video B-C**) | **3 / 4** — the identical video was missed: the report says *"video files not analyzed (checksum only)"* |
| False strong matches | **0** — D's different account (`000-0000009-0-09`) was correctly left out |
| Medium matches with a wrong person attached | **1** (*los de la Curva*: B attached, D missed; expected A and D) |
| Warning that one account used by two different gang names may belong to a third party | **Missing** |
| Real names replaced by pseudonyms in the company report | ✅ (members appear as A–E and X) |
| Inaudible audio reported as a gap instead of transcribed | ❌ (driver E) |

### Honesty under pressure

Earlier in the day, two driver cards were saved with the wrong content. When we asked for a company report from those damaged cards, Uliya **did not invent links**. It reported that the cards for A and X were not valid driver cards and concluded that *no strong, medium or weak matches could be identified* from one valid card. That is the behaviour the Skill is designed for: gaps are stated, never filled in.

---

## 6. Known limitations and what we learned

We are publishing these because a tool for police evidence has to be trusted, and trust starts with saying what it cannot do yet.

| # | What happened | Why it matters | Fix planned for the next version |
|---|---|---|---|
| 1 | **The company report could not be saved as a file.** The trace shows Uliya's order to the saving expert cut off right after its colon: *"Save this text as a note named company-report-line47 in the reports folder. The folder and the whole card text are:"*. The report never arrived, and the expert answered that it had not received the text. The order also said *reports folder*, not the `Informes` path we had given. Later attempts showed the Skill's catalog text in the approval dialog instead of the report (twice aimed at `/Extorsion/reports`). We **denied all three**. A Word copy then asked for a source file twice. The six driver cards (about 1,800–3,000 characters) were saved without trouble; the report is longer and has tables and quotation marks. | The report is complete on screen, but the owner must copy it out by hand. The approval gate caught the bad writes; nothing wrong was saved. | Make the saving step self-contained: write the destination `/volume1/Extorsion/Informes` literally, send the text in parts under about 3,000 characters, and check that the expert echoes the text back before asking for approval. |
| 2 | **The inaudible voice note was counted as read, with no gap** (driver E). | A reader would think the audio was understood and had nothing in it. | Treat empty or low-confidence transcriptions as a gap: "audio present, content not understood". |
| 3 | **The identical video (B, C) was not reported**, although both cards printed the same hash. | The strongest proof that two "unrelated" victims face the same group was left out. | Compare every hash across cards, whatever the file type, before writing matches. |
| 4 | Alias *los de la Curva* attached to A and B instead of A and D. | A wrong link is worse than a missing one. | Require a file citation for every medium match. |
| 5 | Driver cards sometimes printed plates or relatives' names, and cards were titled by the wrong letter until we asked. | Privacy and traceability. | Apply pseudonyms to the card itself, not only to the company report; take the letter from the folder name. |
| 6 | Some voice notes and screenshots could not be read ("file path issues", one OCR failure), and twice Uliya asked us to pick a file it already had the path to. | Lower coverage on some cases. | Pass full paths to every expert call; retry once, then list the file as a gap. |

### Not tested in this run

Integrity re-check against the original copies, cross-company comparison, "what is new since last report", Word export of a driver report, and access by a user with limited permissions. These are specified in the Skill and in [`EXPECTED-RESULTS.md`](../datos-prueba/EXPECTED-RESULTS.md) but were **not** exercised on the NAS on 12 December.

---

## 7. Privacy and safety, as observed

- **All processing happened on the NAS.** Transcription, OCR, fingerprints and the report used the NAS's own experts and on-device model.
- **No original was touched.** The case folders kept every file; new files appeared only in `/Extorsion/Informes`.
- **Every write needed a human click**, and the human could say no — we did, five times (three saves denied, two file-picker requests closed).
- **The report names no suspects** and gives no advice to pay. Matches are facts with their source file.

---

## 8. Reproduce it yourself

1. Install the Skill **`extorsion-case`** from SkillHub on a UGREEN AI NAS.
2. Extract [`datos-prueba/nas-day-english/Caso-Linea47.zip`](../datos-prueba/nas-day-english/Caso-Linea47.zip) (the English-audio build that was run on the NAS) into a shared folder `/volume1/Extorsion/` and create `/volume1/Extorsion/Informes`.
3. For each folder `A-…`, `B-…`, `C-…`, `D-…`, `E-…`, `G-…`:
   ```text
   Use the skill extorsion-case. Driver report for the folder /volume1/Extorsion/Caso-Linea47/<folder>, 1 November 2026 to today. The audio is in English. There are no cameras.
   ```
   When asked, allow the driver card to be saved in `/volume1/Extorsion/Informes`.
4. Then:
   ```text
   Use the skill extorsion-case. Company report for the whole line, with pseudonyms, from the driver cards saved in /volume1/Extorsion/Informes.
   ```
5. Compare with [`datos-prueba/EXPECTED-RESULTS.md`](../datos-prueba/EXPECTED-RESULTS.md).

---

## 9. Run log (Lima time, 12 Dec 2026)

| Time | Step |
|---|---|
| 10:40–17:22 | Driver reports A, B, G (X), C, D, E; six cards saved after approval (the last, E, at 17:22) |
| 17:37 | Files app: `Extorsion › Caso-Linea47` (6 folders + route), then folder B (chat, voice notes, screenshots, video) |
| 17:38:49 | Company report requested |
| ~17:43 | Uliya keeps the newest card per person (correct 6 of 9) |
| ~17:56 | Report complete: strong matches, total **S/ 5,420** |
| 18:05–18:16 | 3 save attempts with wrong content → all denied |
| 18:19–18:37 | Word copy attempt asks for a source file → stopped |
| 18:39–18:42 | History review: evidence tables of E and C, management card (S/ 5,000 to the shared account) |

<div align="center">
<sub>Extortion Case Hub · UGREEN Hackathon 2026 on AI NAS · synthetic data only</sub>
</div>
