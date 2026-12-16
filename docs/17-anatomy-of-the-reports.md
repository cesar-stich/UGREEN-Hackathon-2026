<p align="center"><a href="README.md">Guide</a> · <a href="16-the-six-people.md">The six people</a> · <b>Anatomy of the reports</b> · <a href="18-skeptical-review.md">Skeptical review</a></p>

# Anatomy of the two reports

The Skill produces two things: a **driver card** for one person, and a **company report** that joins the saved cards. Both are shown here exactly as the NAS produced them, with every part explained. All data is synthetic.

## 1. A driver card, part by part

This is the card the NAS saved for driver C (`card-member-C_20261212T212121Z_566a0db1.md`), copied **unedited** from [`nas-validation/outputs/informes/`](../nas-validation/outputs/informes/). It is the cleanest of the six: no names, no plates.

```text
1. Member C | 9 files listed | 8 files read | 1 video not read, 1 screenshot failed
2. Level 3: Explicit threat to life (audio Nov 22: we kill you; audio Nov 26: shot at my bus)
3. Paid: No readable payment screenshots found. Total paid: S/ 0.
4. Accounts: None. | Phones: None. | Aliases: Co-workers of line 47, Co-workers. | Demand: None specified in readable files. | Key Phrases: If you do not deposit on friday, we kill you (file PTT-20261122-WA0005.m4a); two guys on a motorcycle shot at my bus (file Voz 006.m4a)
5. Places: Collique-Cercado, between the mercado stop and the puente, roadside (from fire image)
6. Evidence Table: 1 | JPG | Nov 25 | b67b9883…; 2 | JPG | Nov 26 | d7dedfc7…; … 8 | MP4 | Nov 20 | 574051671ba0d6c48c0a2714e1b27ade3a71303fb0539975e668f7179ab88d5e; 9 | M4A | Nov 26 | 80dd6ae3…
7. Gaps: Screenshot analysis failed for WhatsApp file. No clear deposit amount or account details in readable content (audio mentions deposit but no specific figure).
```

<sub>Line 6 is shortened here; the saved file has all nine full SHA-256 values.</sub>

| Part | What it holds | Why it is there | How C's card did |
|:-:|---|---|---|
| **1** | A letter instead of a name, and how many files were **listed**, **read** and **not read** | Folders often carry the person's real name. A letter keeps the card usable without exposing anyone. The counts make silence visible: a reader can see at once that something was skipped | ✅ Letter only. ⚠️ “8 read” does not add up: 9 listed, minus 1 video, minus 1 failed screenshot, is 7 |
| **2** | **One** threat level, the highest, with the date, the kind of file and the quote | The four-step ladder (demand → personal pressure → explicit threat → physical act) follows how threats escalate in practice. One cited level is easier to act on than a vague “high risk” | ❌ It quotes “shot at my bus” and still says 3. By its own rule, that is 4 |
| **3** | Money actually paid, **only from readable payment captures**, and the total | A demand is not a payment, and an amount someone mentions in a voice note is not proof of one. Those go apart as “declared, not added” | ✅ S/ 0, correct for C |
| **4** | Accounts, phones, aliases, the demand, and key phrases **copied word for word** with their file | These are what the company report compares. Exact phrases in the original language can be matched across people; paraphrases cannot | ⚠️ “Co-workers of line 47” is how the group voice note greets the drivers, not an alias |
| **5** | Places where something happened to this person, and apart from them, places only named in a threat | A route has fixed stops. Counting where incidents happen, once per event, shows the dangerous stretch of the route | ✅ “between the mercado stop and the puente” |
| **6** | One row per file, **videos included**: number, type, date, **SHA-256** | The fingerprint is taken before reading. If the file changes later, the fingerprint no longer matches, and the change shows. Identical fingerprints in two people's tables are the strongest match there is | ✅ 9 of 9 correct, including the video `574051…` that B's card also lists |
| **7** | **Gaps**: what could not be read or confirmed | A report that admits its holes can be trusted further than one that fills them | ✅ Honest about the failed screenshot |

What the Skill says around the card: deaths are statements by a source, never conclusions; suspects are never named. Then it offers to save the card in the reports folder, and the NAS asks for permission before writing.

<img src="assets/explainers/04-approval-gate.gif" alt="Animation: the card, the NAS save dialog, a denied save that writes nothing, and an allowed save that writes one file" width="100%">

<sub>Figure 1. The approval gate. <b>What you see:</b> the NAS dialog “¿Guardar en el NAS?” with “Denegar” (deny) and “Permitir una vez” (allow once). <b>Why it matters:</b> the Skill cannot write on its own. On the real NAS every write asked first, and a denied save wrote nothing. <b>Look for:</b> the reports folder stays empty after “Denegar”.</sub>

## 2. The company report, screen by screen

Asked with one sentence (*“Company report for the whole line, with pseudonyms, from the driver cards saved in /volume1/Extorsion/Informes”*), the Skill lists the saved cards, keeps the newest per person, reads them and writes the report. These are real screenshots from the NAS on 12 December 2026.

| | Screenshot | What you see | Why it matters | Verdict |
|:-:|---|---|---|---|
| 1 | <img src="assets/nas/uliya-company-01-find-cards.png" width="380" alt="The assistant finds 9 card files and keeps the newest per member"> | Nine files start with `card-member`; it keeps the newest per letter | Two of the nine were not cards at all (see [the saved cards](15-the-saved-cards.md)). Keeping the newest worked here, but partly by luck | ✅ |
| 2 | <img src="assets/nas/uliya-company-02-summary-table.png" width="380" alt="Summary table by member with level, date and total paid"> | One row per person: level, date, total paid | The manager's first view of the whole line. C's wrong level comes straight from C's card | ⚠️ C |
| 3 | <img src="assets/nas/uliya-company-03-account-match.png" width="380" alt="Strong match: the same account in three members' files"> | The same account in A, B and X (the office) | The strongest kind of link that does not depend on a file being forwarded: three people paying into one account, under two group names | ✅ |
| 4 | <img src="assets/nas/uliya-company-04-aliases-phrases.png" width="380" alt="Identical fingerprints, aliases and key phrases"> | Two identical fingerprints (photo B·C, audio A·C), then aliases and phrases | Identical files prove a shared origin of the **file**, not of the threat; a group chat can forward it to everyone. The alias “los de la curba” is wrongly given to A and B | ✅ / ❌ alias |
| 5 | <img src="assets/nas/uliya-company-05-weak-phones.png" width="380" alt="Weak matches: shared phone numbers"> | Shared phone numbers, marked **weak** | Phone numbers are thrown away in hours; a phone alone never makes a strong link | ✅ |
| 6 | <img src="assets/nas/uliya-company-06-gaps.png" width="380" alt="Places and gaps: unreadable files per member and videos not analysed"> | Places per member, then the gaps: what each card could not read; videos “checksum only” | The report says what it does not know. But the video fingerprints were in two cards and were **not compared**: that is the missed match | ⚠️ |
| 7 | <img src="assets/nas/uliya-company-07-total-police.png" width="380" alt="Total paid S/ 5,420 and the section with facts for the police"> | Total paid **S/ 5,420** and a section of facts for the police | The exact total of four readable receipts. The report ends by offering to save; that save never succeeded | ✅ total / ❌ save |

<img src="assets/explainers/03-match-strength.gif" alt="Animation: shared facts graded as strong, no match, medium and weak" width="100%">

<sub>Figure 2. How shared facts are graded. <b>What you see:</b> the same values the report found, with their strength. <b>Why it matters:</b> the grade follows how extortion works in Lima: phones are disposable, accounts and identical files are not. <b>Look for:</b> D's different account, which must not be linked, and was not.</sub>

<p align="right"><a href="18-skeptical-review.md">Next: a skeptical review →</a></p>
