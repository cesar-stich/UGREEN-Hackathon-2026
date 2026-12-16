# Synthetic example

Back to [SKILL.md](../SKILL.md).

> **Format illustration only.** Everything on this page is invented to show what the finished outputs look like. It is deliberately **not** the test data set used on the testing day: the company, people, numbers, accounts, hashes, file names, amounts and findings below are different from it. It is not a device response. Never copy a value, name, file or finding from this page into a report; every value in a report comes from the user's files through the delegation results.

## Scenario

"Línea 9 (synthetic)" is an urban bus company with one 15-stop route. The owner's office and members A, B and C store evidence in their own folders on the company NAS; a fourth member folder exists but the requesting user cannot open it. The owner writes in English and asks: "Give me the company extortion report for October, with pseudonyms."

Processed: 4 folders and 31 files (11 voice notes and memos, 15 screenshots, receipts and photos, 1 video, 2 exported chats, 1 PDF, the route file). Not accessible: 1 folder.

## Company report (excerpt)

**Extortion case report - Línea 9 (synthetic)**
Period: 2026-10-01 to 2026-10-24. Members shown by pseudonym; the owner's office is shown as "Office". Quotes stay in Spanish, with a translation in brackets. Built from files stored on the NAS; not a police record. Content warning: threats, shootings.

### Overview

| Item | Value |
|---|---|
| Members with files | 4 (Office, Members A to C); Member D folder not accessible |
| Collection accounts | 2 (000-0000042-0-02, 000-0000042-0-07) |
| Extortioner numbers seen | 4 |
| Aliases | "Los Zorros del Óvalo", "la gente del Chino" |
| Cupos paid (readable captures only) | S/ 3,210.00 from 3 captures; 1 capture unreadable and not summed |

### Escalation board

| Member | Level | Reached | Justification |
|---|---|---|---|
| Office | 4 Physical act | 2026-10-09 | Note left at the depot gate, own photo (Office/20261009_064501.jpg). Unit 5 shot at on 20 Oct (member statement, Office/Voz 003.m4a) |
| Member B | 4 Physical act | 2026-10-19 | Own photo of the shattered windshield (Member B/20261019_071233.jpg) and member statement: "me balearon el parabrisas entre el Óvalo y el Mercado Central" [they shot my windshield between the Óvalo and Mercado Central stops] (Member B/Voz 002.m4a) |
| Member A | 3 Explicit violence threat | 2026-10-06 | "[Member A], si no apareces el viernes te quemamos la combi" [if you do not show up on Friday we will burn your van] (Member A/Screenshot_20261006-201544_WhatsApp.jpg) |
| Member C | 2 Personal pressure | 2026-10-14 | Photo of his house sent from 912 000 017 (Member C/IMG-20261014-WA0008.jpg) |

### Cross-member matches

**Strong**

1. Same collection account under two aliases. 000-0000042-0-02 appears in files signed "Los Zorros del Óvalo" (Member A: two receipts and Screenshot_20261006-201544_WhatsApp.jpg; Member B: exported chat, 7 Oct 21:02) and in files signed "la gente del Chino" (Office: exported chat, 11 Oct 10:15, and the S/ 3,000 receipt). Accounts are often third-party accounts: this suggests a connection, it does not prove one, and the aliases are not merged into one group.
2. Identical file. Member B/PTT-20261021-WA0011.opus and Member C/PTT-20261021-WA0004.opus are the same voice note (SHA-256 beginning 1f9c27...). Member C states it was posted in the drivers' group chat, so it does not show that each member was targeted separately.

**Medium**

3. Several content coincidences between Member A and Member B: the alias "Los Zorros del Óvalo", the phrase "si no apareces el viernes te quemamos la combi" and the same demand pattern (S/ 15 per bus per day, S/ 105 every Friday).

**Low**

4. The number 912 000 017 appears in files of Member A and Member C. Numbers are disposable; this is not a link on its own.

**Not matches:** the account 000-0000042-0-07 (Member C) differs by one digit; "ya sabes lo que pasa" (Members A and C) has only 5 words; Members B and C mention the same district in the same week, which is context only.

Matches are verifiable coincidences between files. They do not establish that incidents are connected or who is responsible; that assessment belongs to the police and the prosecutor.

### Alias profiles

| Alias | Numbers and accounts in files signed with it | Demand | Members | First and last seen |
|---|---|---|---|---|
| "Los Zorros del Óvalo" | Account 000-0000042-0-02 (also under the next alias); numbers 912 000 011 (Member A, Screenshot_20261006-201544_WhatsApp.jpg) and 912 000 014 (Member B, exported chat) | S/ 15 per bus per day, S/ 105 every Friday | A, B | 6 Oct (Member A screenshot) to 19 Oct (Member B memo) |
| "la gente del Chino" | Account 000-0000042-0-02 (also under the previous alias); number 955 000 020 (Office, exported chat) | S/ 20,000 once | Office | 11 Oct (Office chat) to 12 Oct (Office receipt) |

Unattributed: 912 000 017 appears in files of Members A and C, but no signed file ties it to an alias. The account is the only value shared by the two aliases; the phone numbers differ. This is reported as a fact; it does not say the aliases are one group.

### Payments and what followed

| Member | Paid | Afterwards |
|---|---|---|
| Office | S/ 3,000.00 on 12 Oct (Screenshot_20261012-093010_BilleteraNorte.jpg) | Unit 5 shot at on 20 Oct (member statement) |
| Member A | S/ 105.00 on 9 Oct and 16 Oct | Photo of his bus at the terminal received on 18 Oct |

Stated, not verified (not summed): a cash payment of S/ 30 mentioned by Member C in a memo.

### Route segments

Route file: Ruta-Linea9.txt, 15 stops. An incident is counted once even when several files report it.

| Segment | Incidents | Sources |
|---|---|---|
| Stop 07 Óvalo to Stop 08 Mercado Central | 3 | Member A followed, 8 Oct (voice note); Member B windshield shot, 19 Oct (Member B memo and the Office meeting minutes: one incident, two sources); unit 5 shot at, 20 Oct (Office memo) |
| Stop 01 Terminal | 1 | Note left at the depot gate, 9 Oct (Office photo and chat) |

Places named in threats, not counted as incidents: Stop 03 Posta to Stop 04 Parque ("te esperamos entre la Posta y el Parque" [we will wait for you between Posta and Parque], Member C, same message in a screenshot and in the exported chat).

Uncertain location: "el puente amarillo" (Member A), a nickname that is not in the route file. "Colegio" in "el colegio de tu hijo" (Member B) is his son's school, not Stop 05 Colegio.

### What the extortioner knows (excerpt)

| Member | Detail mentioned | Source |
|---|---|---|
| Office | Number of units and where the depot is | PTT-20261009-WA0002.opus |
| Member A | Plate and departure time | Screenshot_20261006-201544_WhatsApp.jpg |
| Member B | That his son attends a school ([withheld]) | Exported chat, 15 Oct |
| Member C | Photo of his house | IMG-20261014-WA0008.jpg |

### Gaps

- Member C/PTT-20261016-WA0006.opus: inaudible; no text kept.
- Member A/recorte.jpg: no visible date; placed by file time and marked "undated".
- Member B/Screenshot_20261016-094402_BilleteraNorte.jpg: amount and destination unreadable; not summed.
- "el puente amarillo": uncertain location.
- Member D folder: not accessible to the requesting NAS user; not processed.

## Indicator exchange file (excerpt)

Anonymized extortion indicator file. Issuer: "Urban bus company 1 (synthetic)". Period 2026-10-01 to 2026-10-24.

- Collection accounts (digits only): 0000000042002; 0000000042007.
- Threat file hashes: 1f9c27... (voice note).
- Aliases: "los zorros del ovalo"; "la gente del chino".
- Demand patterns: S/ 15 per bus per day, paid on Fridays; S/ 20,000 single demand.
- Route segments: Óvalo - Mercado Central, 3 incidents.
- Extortioner phone numbers (low reliability, disposable): 4 values.

No member names, member numbers, plates of member buses, file paths or file contents are included.

## Cross-company check (excerpt)

The owner places a file received from another company on the NAS and asks for a cross-check. Result:

- Strong: the account 0000000042002 is also present in the file shared by another company.
- Medium: the alias "los zorros del ovalo" is also present.
- No other value of the shared file appears in the Línea 9 folders, including an account that differs by one digit.

The same closing statement applies: a shared value is a coincidence to hand to the authorities, not a conclusion.

## Integrity check (excerpt)

Two weeks after saving, the owner asks: "Check that the saved case in Informes/Linea9-octubre is unchanged." Result:

- Manifest: Informes/Linea9-octubre/custody-manifest, 31 rows.
- Copies unchanged: 30. Copies changed: 1. Copies missing: 0. Files not in the manifest: 1.
- Changed: original-evidence/Voz 002.m4a. Recorded SHA-256 4be1c2...; current SHA-256 9a07d5....
- Not in the manifest: original-evidence/notas.txt.
- Originals: 31 unchanged.

A difference shows that a file is not what was recorded. It does not show who changed it or why.
