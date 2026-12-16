# The numbers, in one place

Every figure used in this repository and in the video appears **once** here, with where it comes from and how to check it. Other pages quote this one. If a number here and a number elsewhere disagree, this page wins and the other page is a bug.

There are three kinds of number:

- **Measured** figures come from the real-NAS run of 11 and 12 December 2026, or from files you can check in this repository.
- **Counted** figures describe the synthetic test case. You can recount them from the files.
- **Cited** figures describe Peru. They come from official bodies or the press, with the date they were checked.

---

## 1. The test case (counted)

All of it is synthetic: invented people, accounts, phones and plates. The build run on the NAS is [`datos-prueba/nas-day-english/Caso-Linea47.zip`](datos-prueba/nas-day-english/), with English voice notes because the test NAS's transcriber offered no Spanish.

| Figure | Value | How to check it |
|---|---|---|
| People with evidence | **6**: drivers A, B, C and D, fare collector E, office G. A seventh folder, F, is empty on purpose | Open the ZIP |
| Evidence files | **48**: A 9, B 10, C 9, D 5, E 6, G 9 | Open the ZIP |
| By type | **17** voice notes (`.m4a`), **25** images (photos, screenshots, payment captures), **2** videos, **3** exported chats, **1** PDF | Count the extensions |
| Other files in the ZIP | **1** route file (`Ruta-Linea47.txt`), so the ZIP holds 49 files | `unzip -l` |
| Identical files planted across people | **3 pairs**: a photo (B, C), a voice note (A, C), a video (B, C). So the 49 files have 46 distinct SHA-256 values | [`tools/verify_fingerprints.py`](tools/verify_fingerprints.py) |
| Money actually paid, from readable receipts | **S/ 5,420**: A 140 + 140, B 140, office 5,000 | The four payment captures |

## 2. The run on the real NAS (measured)

Skill: **`extorsion-case` 1.0.8**, the delivered package ([`release/`](release/README.md), SHA-256 `d15fd238…c6b7f4`). NAS: the UGREEN AI NAS lent to finalists, 11 and 12 December 2026. The answer sheet was never uploaded to the NAS.

| Figure | Value | Source |
|---|---|---|
| SHA-256 fingerprints written in the cards that match the real files | **48 of 48**. 47 match exactly; one was printed with a capital letter (same value) | Run `python3 tools/verify_fingerprints.py` (about a second) |
| Files saved in `Extorsion/Informes` | **9**: 6 valid cards (one per person), 1 older one-line card of A, and **2 files that are not cards** (copies of an assistant's skill list) | [`nas-validation/outputs/`](nas-validation/outputs/README.md) |
| Total paid, per card | **6 of 6** correct | The six cards |
| Total paid by the line, in the company report | **S/ 5,420**, correct | [Company report screenshot](docs/assets/nas/uliya-company-07-total-police.png) |
| Threat level per person | **5 of 6** correct. C got level 3; the expected level was 4 (shots at his bus) | Card of C |
| Strong matches found by the company report | **3 of 4**: the same account for A, B and G; the same photo for B and C; the same voice note for A and C. **Missed:** the identical video of B and C, although both cards list its fingerprint | Company report screenshots, cards of B and C |
| Strong matches reported that were wrong | **0**. D's different account was correctly not matched | Company report |
| Medium matches attached to the wrong people | **1**: the alias “los de la Curva” was given to A and B; in the case it is shared by A and D | Company report screenshot 04 |
| Files the cards declare as read | **40 of 48**. Not read: 2 videos (by design: the fingerprint is the evidence), 3 voice notes (D 1, G 2), 2 images (G), 1 screenshot that failed (C) | The six cards ([details](docs/07-results-expected-vs-obtained.md)) |
| A known overcount inside that 40 | E's deliberately inaudible voice note was counted as read and no gap was listed | Card of E |
| Cards that printed a name, a school or a plate | **5 of 6** (only C was clean), despite the rule that forbids it | [The saved cards](docs/15-the-saved-cards.md) |
| Attempts to save the company report | **5, none saved**. Three were denied because the content or the folder was wrong; two Word-copy attempts asked for a source file | Session screenshots, 18:03 to 18:37 Lima |
| Writes made without approval | **0**. Every write showed the NAS dialog first; a denied save wrote nothing | Session screenshots; `Informes` still held 9 files at 21:04 |
| Time for the company report | **About 15 to 17 minutes**: requested 17:38, complete between 17:54 and 17:56 (Lima) | Session log; not timed with a stopwatch |
| Time per person | **About half an hour** in the two runs whose start and end are visible in the screenshots: G from 15:10 to 15:39, D from 16:30 to 16:58. **The other runs were not timed** | Session screenshots |
| Runs | **One** full pass of six people plus one company report. No repetitions | — |

## 3. Peru (cited, checked on 16 December 2026)

| Figure | Value | Source | Kind |
|---|---|---|---|
| Crime victims in Lima and Callao who reported the crime | **19.8 %**, so about 8 in 10 did not (urban national: 17.8 %) | INEI, *Estadísticas de Seguridad Ciudadana*, Boletín N.º 05, October 2026 (April–September 2026, preliminary) | Official |
| Most common reason for not reporting (urban national) | “It is a waste of time”: **45.6 %** | Same bulletin | Official |
| People aged 15+ in urban Peru who were victims of extortion or attempted extortion | **1.2 %** | Same bulletin | Official |
| Extortion complaints | **26,585** in 2025, **22,361** in 2024 (National Police data) | Head of INEI, interview with Exitosa, 24 January 2026 | Official, via press |
| Complaints vs sentences, 2020–2025 | About **85,000** complaints to the police and **1,470** people sentenced (**about 1.7 %**) | Julio Corcuera, former vice-minister of the Interior, via Infobae, 22 October 2025 | Analyst, via press |
| Attacks on transport workers in Lima Metropolitana, 1 January to 27 October 2026 | **164** attacks, **93** killed, **124** injured | Public Ministry's Crime Observatory, via HBA Noticias, 31 October 2026 | Official, via press |
| Attacks on public transport in Lima and Callao, August 2024 to May 2026 | **152** killed, **131** injured; **94.4 %** of the attacks targeted vehicles (combis, buses, mototaxis) | Public Ministry's Crime Observatory, via Caretas | Official, via press |
| Authorised bus companies, routes and vehicles in Lima and Callao | **333** companies, **448** routes, more than **22,000** vehicles | ATU (transport authority), via *El Peruano*, 4 April 2026 | Official, via press |

Links are in [`docs/13-credits-and-licenses.md`](docs/13-credits-and-licenses.md) and [`docs/01-the-problem.md`](docs/01-the-problem.md).

**Two different “93” figures exist.** 93 deaths is also the Public Ministry's count for August 2024 to December 2025. This repository only uses the 2026 count (1 January to 27 October 2026) and always says which one.

## 4. The hackathon (cited, checked on 16 December 2026)

| Figure | Value | Source |
|---|---|---|
| Participants | **2,900** | The [hackathon page on Devpost](https://ugreenhackathon.devpost.com/) (“2900 participants”) |
| Finalists | **30**, this project among them | The official finalist announcement (30 Devpost usernames, listed alphabetically); the rules allow “up to 30 Finalists” |

## 5. Numbers we do not use, and why

| Number | Why not |
|---|---|
| “18 to 35 minutes per person” | Appeared in earlier drafts; no record supports it |
| “48 of 48 **exact** fingerprints” | One was printed with a capital letter. Say “correct” |
| “48 files analysed” | 40 were declared as read; videos are never read. Say “48 fingerprints” |
| “Zero false positives” | One medium match went to the wrong people |
| 19 or 49 files as the size of the test | 19 is a planned quick test with only B and C; 49 counts the route file. Neither describes what ran: 48 evidence files, six cards, one company report |
| “Nothing left the NAS” | Plausible, because everything ran on the NAS's own experts, but nobody monitored the network. We say “the Skill sends nothing outside the NAS” (it has no step that does) |
| “20 sentences in five years”, “80 % of companies are extorted” | No source supports them. A transport guild did say that 100 % of its companies are extorted: that is a statement by the people affected, not a measurement |
| A rank among the finalists | There is none to give: finalists are listed alphabetically, and winners are chosen by the Round 2 judging |
