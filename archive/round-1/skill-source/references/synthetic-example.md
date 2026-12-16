# Synthetic example

Back to [SKILL.md](../SKILL.md).

> **Everything on this page is a synthetic, untested illustration.** The company, people, phone numbers, accounts, hashes, file names and quotes are invented, and it mirrors the synthetic test set described in the [Validation plan](validation-plan.md). It was written before the testing day; it is not a device response. It only shows what the finished outputs are meant to look like.

## Scenario

"Línea 47 (synthetic)" is an urban bus company with one 20-stop route. Six people stored evidence in their own folders on the company NAS between 9 and 26 November 2026: the owner's office, drivers A to D and fare collector E. The owner asks: "Give me the company extortion report for this month, with pseudonyms."

Processed: 6 folders and 48 files (17 voice notes and memos, 25 screenshots, receipts and photos, 2 videos, 3 exported chats, 1 PDF), plus the route file.

## Company report (excerpt)

**Extortion case report - Línea 47 (synthetic)**
Period: 2026-11-09 to 2026-11-26. Members shown by pseudonym; the owner's office is shown as "Office". Built from files stored on the NAS; not a police record. Content warning: threats, killings.

### Overview

| Item | Value |
|---|---|
| Members with files | 6 (Office, Members A to E) |
| Collection accounts | 3 (000-0000001-0-01, 000-0000007-0-01, 000-0000009-0-09) and 1 payment wallet (947 000 300) |
| Extortioner numbers seen | 7 |
| Aliases | "Los Malditos del Puente", "Los Tiburones del Cono", "los de la Curva" / "el Tío" |
| Cupos paid (readable captures only) | S/ 5,420.00 from 4 captures; 1 capture unreadable and not summed |

### Escalation board

| Member | Level | Reached | Justification |
|---|---|---|---|
| Office | 4 Physical act | 2026-11-21 | Own photo of unit 12 burned (Office/20261121_071022.jpg) and member statement: "quemaron la unidad doce" (Office/Voz 004.m4a). Level 3 on 14 Nov: printed letter, "empezaremos a quemar sus unidades" |
| Member B | 4 Physical act | 2026-11-23 | Handwritten note left at the depot gate, own photo at 02:14 (Member B/20261123_021455.jpg). Levels 1 to 3 on 10 Nov: 13 days |
| Member C | 4 Physical act | 2026-11-26 | Own photos of the bullet impacts on his coaster (Member C/20261126_064210.jpg) and member statement (Member C/Voz 006.m4a) |
| Member E | 4 Physical act (member statement) | 2026-11-22 | "Hoy mataron a mi hijo Kevin" (Member E/Voz 008.m4a). Level 2 on 18 Nov: "Sabemos en qué instituto estudia tu hijo" |
| Member A | 3 Explicit violence threat | 2026-11-10 | "Si no, ponte al día o te quemamos el carro" (Member A/Screenshot_20261110-213318_WhatsApp.jpg) |
| Member D | 2 Personal pressure | 2026-11-12 | Plate and meeting place named; photo of his house on 15 Nov. Member statement on 19 Nov: stopped working |

Killings appear only as statements: the Office reports that Member B was killed on 25 Nov (Office/Voz 005.m4a); Member E reports that his son was killed on 22 Nov. The report does not say who caused them.

### Cross-member matches

**Strong**

1. Same collection account. 000-0000001-0-01 appears in files signed "Los Malditos del Puente" (Member A: Screenshot_20261110-213318_WhatsApp.jpg and two receipts; Member B: exported chat, 10 Nov 20:19, and one receipt) and in files signed "Los Tiburones del Cono" (Office: exported chat, 16 Nov 10:46, and the S/ 5,000 receipt). Two different aliases collect into one account. Accounts are often third-party accounts: this suggests a connection, it does not prove one, and the groups are not merged.
2. Identical files. Member B/VID-20261120-WA0003.mp4 and Member C/VID-20261120-WA0014.mp4 are the same video (SHA-256 beginning 5740516...), and Member B/IMG-20261120-WA0004.jpg and Member C/IMG-20261120-WA0015.jpg are the same photo of a burning bus. They arrived from different numbers.
3. Identical file. Member A/PTT-20261125-WA0021.opus and Member C/PTT-20261125-WA0019.opus are the same voice note. Member C states it was posted in the drivers' group chat, so it does not show that each member was targeted separately.

**Medium**

4. Several content coincidences between Member A and Member B: the alias "Los Malditos del Puente", the phrase "ponte al día o te quemamos el carro" and the same demand pattern (S/ 20 per bus per day, S/ 140 every Monday).
5. Same alias "los de la Curva" / "el Tío": Member A (statement, Voz 002.m4a) and Member D (Screenshot_20261112-184510_WhatsApp.jpg, exported chat, voice note).

**Low**

6. The number 947 000 223 appears in files of Member B and Member E. Numbers are disposable; this is not a link on its own.

**Not matches:** the account 000-0000007-0-01 (Member C) differs by one digit; "si no pagas ya sabes" (Members D and E) has only 5 words; Members A and E mention the same district in the same week, which is context only.

Matches are verifiable coincidences between files. They do not establish that incidents are connected or who is responsible; that assessment belongs to the police and the prosecutor.

### Payments and what followed

| Member | Paid | Afterwards |
|---|---|---|
| Office | S/ 5,000.00 on 17 Nov (Screenshot_20261117-101544_BilleteraSur.jpg) | Unit 12 burned on 20 Nov (statement); a driver killed on 25 Nov (statement) |
| Member B | S/ 140.00 on 16 Nov | Photo of his street and mention of his daughter on 19 Nov; note at the depot on 23 Nov |
| Member A | S/ 140.00 on 16 Nov and 23 Nov | Group voice note after a driver was killed, 25 Nov |

### Route segments

Route file: Ruta-Linea47.txt, 20 stops.

| Segment | Incidents | Sources |
|---|---|---|
| Stop 12 Mercado to Stop 13 Puente | 4 | Member A voice note (13 Nov); Member B chat (19 Nov); Office statement, unit 12 burned (20 Nov); Member C statement, shooting (26 Nov) |
| Stop 09 Hospital to Stop 10 Fábrica | 1 | Office statement (25 Nov) |
| Stop 05 Colegio to Stop 06 Grifo | 1 | Member D screenshot (12 Nov) |
| Stop 01 Terminal | 1 | Member B statement (23 Nov) |
| Uncertain location | – | "la curva" (Members A and D): no stop with that name in the route file |

### What the extortioner knows (excerpt)

| Member | Detail mentioned | Source |
|---|---|---|
| Office | Number of units and where the office is | PTT-20261115-WA0006.opus |
| Member A | Plate, line and departure time | PTT-20261109-WA0004.opus |
| Member B | Plate, his street, that his daughter attends a school (name withheld in this report) | Exported chat, 10 and 19 Nov; IMG-20261119-WA0022.jpg |
| Member E | His son's institute and schedule | Screenshot_20261118-221402_WhatsApp.jpg |

### Gaps

- Member E/PTT-20261120-WA0002.opus: inaudible; no text kept.
- Member E/recorte_amenaza.jpg: no visible date; placed by file time and marked "undated".
- Member B/Screenshot_20261123-094410_BilleteraSur.jpg: amount and destination unreadable; not summed.
- "la curva": uncertain location.

## Indicator exchange file (excerpt)

Anonymized extortion indicator file. Issuer: "Urban bus company 1 (synthetic)". Period 2026-11-09 to 2026-11-26.

- Collection accounts (digits only): 0000000001001; 0000000007001; 0000000009009. Wallet: 947000300.
- Threat file hashes: 5740516... (video); fb98951c... (image); 852b3a3c... (voice note).
- Aliases: "los malditos del puente"; "los tiburones del cono"; "los de la curva"; "el tio".
- Demand patterns: S/ 20 per bus per day, paid on Mondays; S/ 30,000 registration; S/ 5,000 single demand.
- Route segments: Mercado - Puente, 4 incidents.
- Extortioner phone numbers (low reliability, disposable): 7 values.

No member names, member numbers, plates of member buses, file paths or file contents are included.

## Cross-company check (excerpt)

The owner places "Indicadores-Linea12.md", received from another company, on the NAS and asks for a cross-check. Result:

- Strong: the account 0000000001001 and the video hash 5740516... are also present in the file shared by another company.
- Medium: the alias "los malditos del puente" and the demand pattern S/ 20 per bus per day on Mondays are also present.
- Low: the number 947000221 is also present.
- No other value of the shared file appears in the Línea 47 folders, including an account that differs by one digit.

The same closing statement applies: a shared value is a coincidence to hand to the authorities, not a conclusion.
