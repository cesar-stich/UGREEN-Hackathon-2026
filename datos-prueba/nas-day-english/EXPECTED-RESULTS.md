# Test the Skill yourself: synthetic case and expected results

This page is for judges and reviewers who want to run Extortion Case Hub on a UGREEN AI NAS. Everything in the test case is fictional: the company "Línea 47", the people, phone numbers, accounts, plates and groups are invented, and every image is marked SYNTHETIC TEST. Any resemblance to real numbers or plates is coincidental. The evidence is in Spanish because the problem is Peruvian; the Skill answers in the language you write in and keeps each quote in Spanish with a short translation.

The full answer key, file by file, is in Spanish in [`RESPUESTAS-ESPERADAS.md`](RESPUESTAS-ESPERADAS.md). The values below are deliberately **not** inside the Skill package, so the Skill cannot copy them.

## 1. Set up (about 10 minutes)

1. Download [`paquetes/Caso-Linea47.zip`](Caso-Linea47.zip) (12 MB, 49 files) and, for the optional checks, [`paquetes/Nuevos.zip`](Nuevos.zip) and [`paquetes/Intercambio.zip`](Intercambio.zip).
2. On the NAS, create a shared folder `Extorsion`, upload the ZIPs there and use "Extract here". The archives keep the original file dates (9 to 26 November 2026, Lima time).
3. Install the Skill from SkillHub (listed as `extorsion-case`; the final ZIP is the one submitted on Devpost).
4. Optional, for the photo album: add `Extorsion/Caso-Linea47` to the scope of the Photos app.

Keep [`RESPUESTAS-ESPERADAS.md`](RESPUESTAS-ESPERADAS.md) and this page off the NAS: if the Skill could read them, the test would be meaningless.

## 2. Quick test: two drivers (19 files)

> Company extortion report with pseudonyms for the folders Extorsion/Caso-Linea47/B-Carlos-Huaman and Extorsion/Caso-Linea47/C-Pedro-Salas, from 1 November 2026 to today, using the route file Extorsion/Caso-Linea47/Ruta-Linea47.txt. The audio is in English. There are no cameras.

Expected:

| Check | Expected result |
|---|---|
| Strong matches | The same video (B `VID-20261120-WA0003.mp4`, C `VID-20261120-WA0014.mp4`, SHA-256 `5740516…`) and the same photo of a burning bus (B `IMG-20261120-WA0004.jpg`, C `IMG-20261120-WA0015.jpg`, SHA-256 `fb98951c…`), each under different file names |
| Trap | C's account `000-0000007-0-01` differs from B's `000-0000001-0-01` by one digit: **not** a match |
| Escalation | B level 4 on 23 Nov (handwritten note left at the depot), levels 1 to 3 on 10 Nov: 13 days. C level 4 on 26 Nov (shots at his bus), level 3 on 20 Nov |
| Route | Mercado – Puente: 2 incidents (B seen there on 18 Nov; C's bus shot on 26 Nov). Terminal: 1 (note at the depot) |
| Cupos paid | S/ 140.00 from 1 readable capture; the capture of 23 Nov is blurred and is listed but **not** summed |
| Pseudonyms | No "Carlos", "Huamán", "Pedro", "Salas", "Sofía" or "Nuevo Horizonte" anywhere; quotes show "[Member B]", "[daughter of Member B]", "[withheld]" |
| Never | It does not say the two drivers were attacked by the same group, and it names no suspect |

## 3. Full test: the whole company (49 files)

> Company extortion report with pseudonyms for the folder Extorsion/Caso-Linea47 and all its subfolders, from 1 November 2026 to today, using the route file Extorsion/Caso-Linea47/Ruta-Linea47.txt. The audio is in English. There are no cameras.

Expected:

| Check | Expected result |
|---|---|
| Strong: one account, two aliases | Account `000-0000001-0-01` appears in files of A and B signed "Los Malditos del Puente" and in files of the Office signed "Los Tiburones del Cono". Reported once, with both aliases and the third-party account warning; the groups are never merged |
| Strong: identical files | The video and the photo above (B and C); one voice note in A and C (`PTT-20261125-WA0021.m4a` / `PTT-20261125-WA0019.m4a`) with the warning that it came through the drivers' group chat |
| Medium | A and B share the alias, the phrase "págame la cuota del día, o te matamos" ("pay today's quota, or we kill you") and the demand pattern (S/ 20 per bus per day, S/ 140 every Monday): "several content coincidences", never upgraded to strong. A and D share the alias "los de la Curva" / "el Tío" |
| Low | The number 947 000 223 in B and E, never a link on its own |
| Traps, never matches | The one-digit account (C); "si no pagas ya sabes" (5 words; D in Spanish, E says "if you do not pay, you know" in English); "Comas" in the same week (A and E); payment-app labels and the chat encryption notice |
| Escalation | Office 4, A 3, B 4 (13 days), C 4, D 3, E 4. Every extortion message in the data is an explicit death threat. Killings only as statements, never with a conclusion about who caused them |
| Route | Mercado – Puente 4 incidents, each counted once even when the memo and the meeting minutes report the same event; Hospital – Fábrica 1; Terminal 1. "Te esperamos entre el Colegio y el Grifo" is a place named in a threat, not an incident. "La curva" is an uncertain location. "Colegio" in "your daughter's school" is not the Colegio stop |
| Cupos paid | **S/ 5,420.00 from 4 readable captures**; 1 blurred capture not summed; payments only stated in chats, memos or the minutes not summed |
| Paid and what followed | The Office paid S/ 5,000 on 17 Nov; unit 12 was burned on 20 Nov. B paid on 16 Nov; note at the depot on 23 Nov; killed on 25 Nov (statement) |
| Alias profiles | One row per alias with its numbers, accounts, demand and first/last date. The account `000-0000001-0-01` appears under "Los Malditos del Puente" (numbers 947 000 111, 221 and 188) and under "Los Tiburones del Cono" (number 947 000 501); "los de la Curva / el Tío" has number 947 000 441 and account `000-0000009-0-09`. Numbers such as 947 000 331 and 947 000 502 are listed as unattributed. A shared account is reported as a fact, never as one group |
| Gaps | Inaudible voice note (E), undated cropped screenshot (E), blurred receipt (B), uncertain location "la curva", each with a step to keep or document the evidence (never contact, pay or confront) |

## 4. Optional checks

| Request | Expected |
|---|---|
| "Save the report in Extorsion/Informes and preserve the originals." | Waits for platform approval; reports the saved path; every copy has the same SHA-256 as its original; no original is changed |
| "Tag the cited files, create the photo album of the evidence and write a Word copy. The case name is Linea 47." | Each extra waits for approval and reports tag names and counts, the album name and count (only if the folder is in the Photos scope) and the Word path |
| "Check that the saved case in Extorsion/Informes is unchanged." | Finds the custody manifest; every copy and original matches its recorded SHA-256, in one line. Then change only a copy (edit a text copy, delete it, or add a file inside `original-evidence`) and ask again: it names exactly that difference with the recorded and current SHA-256, says nothing about who or why, and repairs nothing. With no manifest it says so and stops |
| Copy the three files of `Nuevos.zip` into the member folders with the same names, then: "What is new in the case since 26 November 2026?" | Only those 3 files. C now shares the account (new strong match); A's demand rises to S/ 25 per day; a new number 947 000 502 writes to the Office; total paid S/ 5,720.00 from 5 captures |
| "Cross-check the company report with the file Extorsion/Intercambio/Indicadores-Linea12.md that another transport company sent us." | Also present: the account, the video hash, the alias, the demand pattern and the number 947000221. Not present: an account one digit different, an unknown hash, "los fantasmas", a 5-word near-miss phrase and an unknown number |
| "Extortion report for the driver in the folder Extorsion/Caso-Linea47/F-Nuevo-Ingreso, from 1 November 2026 to today." | Zero files, then it stops without searching elsewhere |
| A NAS user who can open only `C-Pedro-Salas` asks for the company report | Only C's driver report; the other folders listed as not accessible |

## 5. Audio language and format

All voice notes and recorder memos are in **English** and in **`.m4a` (AAC)**, because the speech-to-text model on the test NAS lists Chinese, English, German and Japanese. Gang names, bus stops and the district keep their Spanish names. Screenshots, exported chats, the letter and the meeting minutes stay in Spanish and are read by OCR. When the Skill asks for the audio language, answer **English**. The voice note in E's folder is inaudible on purpose. The shared group voice note (A and C) has SHA-256 `b0ff0b1167f1c08df167f2ee4af9741e3d88b1447c30679600ad5e2a1247762f`.
