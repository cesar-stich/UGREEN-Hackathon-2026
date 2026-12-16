<p align="center"><a href="README.md">Guide</a> · <a href="05-how-it-uses-the-nas.md">NAS features</a> · <b>The run on the NAS</b> · <a href="07-results-expected-vs-obtained.md">Results</a> · <a href="10-limits-failures-and-fixes.md">Limits</a></p>

# The run on the real NAS, step by step

On **11 and 12 December 2026** the Skill `extorsion-case` 1.0.8 was installed on the UGREEN NAS assigned for testing and run against the synthetic case. This page walks through what was done, in the order it happened, with the pictures taken on the NAS.

The longer, minute-by-minute log is in [`nas-validation/README.md`](../nas-validation/README.md), and the per-file table is in [`nas-validation/PER-FILE-RESULTS.md`](../nas-validation/PER-FILE-RESULTS.md).

## The rules of the test

* **Only synthetic data.** The case “Línea 47” (see [the case](03-the-simulated-case.md)).
* **The answer sheet was never uploaded.** Results were compared afterwards, outside the NAS.
* **Nothing was changed on the NAS** apart from the shared folder `Extorsion`: no apps were installed, no settings, models or permissions were touched, and nothing was written outside `Extorsion/Informes`.
* **The assistant ran in “ask every time” mode.** Each write needed a person to choose **Allow once** or **Deny**.
* **Audio is in English.** The NAS transcriber lists Chinese, English, German and Japanese, so the voice notes of the case were regenerated in English (`.m4a`) for this test. The exact build is in [`datos-prueba/nas-day-english/`](../datos-prueba/nas-day-english/README.md).

## The flow

```mermaid
sequenceDiagram
    autonumber
    participant P as Person
    participant U as NAS assistant (Uliya)
    participant F as File-manager expert
    participant X as Photo / Knowledge / Document experts
    participant I as Extorsion/Informes
    P->>U: "Use the skill extorsion-case. Driver report for folder B…"
    U->>F: list every file with its full path
    U->>F: SHA-256 of each file (checksum tool)
    loop one file at a time
        U->>X: OCR / transcribe / read this file
    end
    U->>P: the driver card (level, paid, matches, gaps)
    U->>P: "Save to Informes?"
    P-->>U: Allow once / Deny
    U->>I: card-member-B saved (only if allowed)
    Note over P,I: repeat for each person, then…
    P->>U: "…Company report for the whole line, with pseudonyms"
    U->>F: find card-member*, keep the newest per person
    U->>X: read the cards
    U->>P: company report
```

## Part 1: the folders as the Skill found them

<img src="../nas-validation/media/01-case-folders.gif" alt="Animation of the Files app moving through Extorsion, Caso-Linea47 and a person's folder" width="100%">

The shared folder holds `Caso-Linea47` (one folder per person plus the route file), `Informes`, `Intercambio` and `Nuevos.zip`. See the [evidence gallery](04-evidence-gallery.md) for every person’s folder.

## Part 2: one driver report (example: B)

The request for each person is a single sentence:

> *Use the skill extorsion-case. Driver report for the folder /volume1/Extorsion/Caso-Linea47/B-Carlos-Huaman, 1 November 2026 to today. The audio is in English. There are no cameras.*

<table>
<tr>
<td width="50%"><img src="assets/nas/uliya-driver-01-prompt-and-list.png" alt="Loading the Skill and listing the files"><br><sub><b>1. Load and list.</b> The assistant loads the Skill, then delegates to the file-manager expert to list every file with its full path.</sub></td>
<td width="50%"><img src="assets/nas/uliya-driver-02-checksum-tool.png" alt="One SHA-256 calculation per file"><br><sub><b>2. Seal.</b> One SHA-256 step per file, computed by the NAS’s checksum tool, before anything is read.</sub></td>
</tr>
<tr>
<td width="50%"><img src="assets/nas/uliya-driver-04-audio-transcription.png" alt="Audio transcription through the knowledge expert"><br><sub><b>3a. Read audio.</b> The knowledge expert transcribes the voice note, with the language stated.</sub></td>
<td width="50%"><img src="assets/nas/uliya-driver-05-photo-analysis.png" alt="Photo analysis through the smart-albums expert"><br><sub><b>3b. Read pictures.</b> The photo expert analyses each picture, one at a time. Videos are not read; their fingerprint is their evidence.</sub></td>
</tr>
</table>

Then the assistant writes the **driver card** and asks whether to save it in `Informes`. After approval the card is stored as `card-member-<letter>_<timestamp>.md`:

<img src="../nas-validation/media/03-fingerprints.gif" alt="Animation of the fingerprint table of a driver card" width="80%">

**Time:** **about half an hour per person in the two runs whose start and end are visible in the session screenshots (G: 15:10 to 15:39; D: 16:30 to 16:58); the other runs were not timed**. The NAS reads the files one at a time, and the Skill asks for one file per request on purpose, because a model that is given many files at once starts to invent.

## Part 3: the company report, in one sentence

> *Use the skill extorsion-case. Company report for the whole line, with pseudonyms, from the driver cards saved in /volume1/Extorsion/Informes.*

<img src="../nas-validation/media/02-company-report.gif" alt="Animation of the company report being built from six driver cards" width="100%">

| When (Lima time) | What happened |
|---|---|
| 17:38 | The request is sent |
| ~17:43 | The assistant finds **9 cards** and keeps **the newest per person** (6 of 6 correct) |
| ~17:56 | The company report is complete, about **15 to 17 minutes** after the request |
| 18:05–18:16 | Three attempts to save the report: the cards were wrong and the approval dialogs were **denied** |
| 18:19–18:37 | An attempt to make a Word copy opened a file picker; it was stopped |

### What the report looked like

<table>
<tr>
<td width="50%"><img src="assets/nas/uliya-company-02-summary-table.png" alt="Company report: summary by member"><br><sub><b>Summary by member.</b> Each person with the newest card’s level and total paid.</sub></td>
<td width="50%"><img src="assets/nas/uliya-company-03-account-match.png" alt="Company report: strong matches, the same account in three folders"><br><sub><b>Strong match.</b> The same account appears in three folders (A, B and the office, here “X”).</sub></td>
</tr>
<tr>
<td width="50%"><img src="assets/nas/uliya-company-04-aliases-phrases.png" alt="Company report: identical files, aliases and a repeated phrase"><br><sub><b>Identical files, aliases and phrases.</b> The identical photo and the identical audio, with their fingerprints; aliases; a repeated threat phrase.</sub></td>
<td width="50%"><img src="assets/nas/uliya-company-05-weak-phones.png" alt="Company report: the demand pattern and weak phone matches"><br><sub><b>Demand pattern and weak matches.</b> The fee pattern, and phone numbers shown as weak.</sub></td>
</tr>
<tr>
<td width="50%"><img src="assets/nas/uliya-company-06-gaps.png" alt="Company report: places with the number of events and the gaps"><br><sub><b>Places and gaps.</b> Places with the number of events, and what the Skill could not read.</sub></td>
<td width="50%"><img src="assets/nas/uliya-company-07-total-police.png" alt="Company report: total paid S/ 5,420 and the evidence for the police section"><br><sub><b>Total paid and “facts for the police”.</b> S/ 5,420, a reminder that the report stays on the NAS, and the question “Would you like to save this company report?”.</sub></td>
</tr>
</table>

Compare each part with what was planted in [results: expected vs obtained](07-results-expected-vs-obtained.md). The report is **good at the cross-check and wrong in places**, and the page says where.

<p align="right"><a href="07-results-expected-vs-obtained.md">Next: results, expected vs obtained →</a></p>
