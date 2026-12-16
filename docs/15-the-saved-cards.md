<p align="center"><a href="README.md">Guide</a> · <a href="10-limits-failures-and-fixes.md">Limits</a> · <b>The saved cards</b> · <a href="14-faq-and-glossary.md">FAQ</a></p>

# What the NAS actually saved: an audit of the nine cards

Until now this documentation judged the real run from **screenshots**. The author later downloaded the `Informes` folder from the NAS, so for the first time the **files themselves** can be checked, byte by byte, against the real evidence files and against the answer sheet. The files are stored unedited in [`nas-validation/outputs/`](../nas-validation/outputs/README.md).

> **In short.** The cards are *good at what is mechanical* (fingerprints, totals, listing every file) and *weak at what needs judgement or discipline* (names and plates, places, aliases, gaps). The three identical files planted in the case were **already visible in the saved cards**; the company report found two of them. Two of the nine saved files are not cards at all.

---

## 1. What came back

Nine files, 19,690 bytes in total, for six people.

| Saved (Lima, 12 Dec) | File | Size | What it is | Used by the company report? |
|---|---|---:|---|:---:|
| 10:40 | A, first | 278 B | One-line card with no evidence table | no, superseded |
| 12:25 | B | 2.5 KB | B's card, saved as a single line with literal `\n` marks | yes |
| 13:07 | “X”, first | 2.9 KB | **A copy of the knowledge expert's skill catalogue**, not a card | no, older than the real X card |
| 13:15 | A, second | 2.9 KB | **The same catalogue again, byte for byte** | no, older than A's final card |
| 13:31 | A, final | 2.8 KB | A's card | yes |
| 15:40 | X (office) | 2.0 KB | The office's card | yes |
| 16:21 | C | 1.8 KB | C's card | yes |
| 16:58 | D | 2.7 KB | D's card | yes |
| 17:22 | E | 1.7 KB | E's card, one block of text | yes |

The company report was requested at 17:38, after all nine existed. It kept the newest file of each letter (six files) and ignored the rest: the selection rule worked.

**It worked, but it was fragile.** The two catalogue files happened to be *older* than the real cards of the same letter. Had one been saved last, the “newest card wins” rule would have fed the catalogue to the company report.

---

## 2. What the Skill meant to write, and what was saved

The delivered `SKILL.md` asks for seven parts per card. The saved cards follow that shape.

| Required by `SKILL.md` | In the saved cards |
|---|---|
| Title and heading use only “Member X”, **never the folder name** | Broken in A, D and the office card (the folder or the person's name is in the heading or a path) |
| One level, the highest, with date, file type and quote | Followed. B lists three file types for its one level |
| Paid: legible receipts only, total, cash apart as “declared, not summed” | Followed in all six. A put its S/ 15 cash apart; D put its S/ 5,000 and S/ 5-per-pass apart |
| Quotes word for word, original language, with the file | Followed (one wrong file name in B) |
| **“A bus plate is not an account: write [plate] instead of a plate”** | A did it. D and E printed plates |
| Places where something happened, **places only named in a threat apart** | Done only by D |
| One evidence row **for every file, videos included** | **Done in all six: 48 rows for 48 files** |
| Gaps | Present in all, but often empty or generic |
| “Never write a person's name, a school or a bus plate, not in lines, quotes, tables or paths” | Broken in five of the six final cards (section 5) |

---

## 3. The fingerprints, checked against the real files

We computed the SHA-256 of all 48 evidence files of the exact case that was uploaded to the NAS, and compared them with every hash printed in the cards.

| Person | Files | Hashes in the card | Equal to the real hash | Every file covered |
|---|---:|---:|---:|:---:|
| A | 9 | 9 | 9 | ✅ |
| B | 10 | 10 | 10 | ✅ |
| C | 9 | 9 | 9 | ✅ |
| D | 5 | 5 | 5 | ✅ |
| E | 6 | 6 | 6 | ✅ |
| Office (G) | 9 | 9 | 8 exact + 1 with one letter in capitals | ✅ |

**All 48 values are right.** One hash of the office card (the chat file) contains a capital `C` in the middle of otherwise lower-case text. In hexadecimal that is the same number, so the fingerprint is correct, but it is not a character-for-character copy of what a tool would print, which suggests that this value was retyped by the model rather than copied. Every hash sits in the card of the person whose folder holds the file, and the three files that exist in two folders appear in both cards.

Small slips found while mapping rows to files:

* D's evidence table dates three files **one day later** than the dates in their file names.
* A's card gives the period as ending on **13 December**, a day after it was written.

---

## 4. Card by card

<img src="assets/diagrams/card-scorecard.png" alt="Scorecard: fourteen checks for the final card of each person, with green ticks, amber tildes and red crosses" width="100%">

| Card | What is right | What is wrong or missing |
|---|---|---|
| **A** (final) | 9 of 9 files; level 3; S/ 280 from two receipts; S/ 15 cash kept apart; account, phone, aliases, the 8-word phrase in Spanish *and* its English audio version | Folder path with the person's name in the header; “elflaco” and “curba” are typos; **Comas** listed as a place; gaps are generic (“some payment captures may be missing”) |
| **B** | 10 of 10 files; level 4; S/ 140; account; three phones including the weak one (223); the video is stated as unread; the note's text “the next dead one is yours” quoted correctly | Saved as **one line with literal `\n`**; the **child's first name and the school** in a quote and in the places; the school listed as a place where something happened (it is the child's school, not a stop); one quote cites **a file that does not exist** (`Screenshot_20261123-021455.jpg`; the real note is `20261123_021455.jpg`); the **blurred receipt** is not listed as unreadable |
| **C** | Cleanest card: no names, no plates; honest about the unread video and the failed screenshot; paid S/ 0; the death threat and the shots quoted | **Level 3 although its own line 2 says someone shot at his bus**: the Skill's own rule makes that level 4. The failed screenshot cost it the account `…0000007…` (the planted near-miss) and the phone 331. “Co-workers of line 47” is listed as an alias. It is how the group voice note greets the drivers |
| **D** | Level 3; the account, the phone, both aliases; the demand; **the only card that put “Colegio – Grifo” apart as a place named in a threat**; honest about the voice note it could not read | **Name in the title and in every file path**; the plate printed (`D8R-664`) as a “place”; the audio quotes keep the English voice's mistakes (“souls” for *soles*, “Blast a la curve”); dates shifted by a day |
| **E** | Level 4 with the statement that his son was killed, dated 22 Nov; the threat messages quoted from the screenshots; phone 223 (weak); S/ 0 | **The deliberately inaudible voice note is counted as read, with no gap** (nothing in the card is taken from it, see section 8); the **child's name** and a **plate** (in the sender label “Cobrador de la …”); Comas and “the institute” listed as places; “Asesinos. Mataron ami hiio o742” is an OCR garble that mixes in a time |
| **Office (G)** | Level 4; S/ 5,000; the account, both phones, “Los Tiburones del Cono”; the quotes from the chat; honest that two audios could not be read | The person's name in the heading; the holder's initials (“R. Q. M.”) listed as an alias, and “Los tiburoms” as another; **“BilleteraSur” and “Caja Sur” listed as places**; the partial account `****8806`; says 4 files were unread but the gaps name only 2; the level is justified with a payment and with events that happened to others |

---

## 5. The rule that was broken most: names, school, plates

The Skill opens with a rule that is repeated in the card format: *never write a person's name, a school or a bus plate, in lines, quotes, tables or paths.* In the saved cards:

| Card | Real name or school | Plate |
|---|---|---|
| A | First and last name, in the folder path | — |
| B | The child's first name; the school, twice | — |
| C | — | — |
| D | First and last name, in the title and in every file path (six times) | `D8R-664` |
| E | The child's first name | `T3Z-847` |
| Office | First and last name, in the heading | — |

**Five of six final cards break the rule.** Two things limit the damage, and both are real:

1. The company report, built from these cards, **did use pseudonyms and no names** (see the [run](06-the-run-on-the-nas.md)). The leaks stayed in the cards.
2. The card is shown in the chat before the Skill offers to save it, and the NAS asks permission before writing, so a person could have stopped each save.

Still, a privacy rule that the model follows in one card and breaks in the next is not a rule the user can rely on. It should be treated as a **known weakness** and checked by the person at the approval dialog.

---

## 6. What the cards could already tell, and what the company report said

The company report is only as good as the cards it reads. Here is each planted match and whether it was **visible in the saved cards** and **reported**.

| Planted match | In the saved cards? | In the company report? |
|---|---|---|
| Same account `000-0000001-0-01` (A, B, office) | ✅ in all three cards | ✅ |
| Same photo `fb98951c…` (B, C) | ✅ in both cards | ✅ |
| Same audio `b0ff0b11…` (A, C) | ✅ in both cards | ✅ |
| **Same video `574051671b…` (B, C)** | ✅ **B row 2 and C row 8 print the same hash** | ❌ “Video files not analyzed” |
| Alias “los de la Curva” (A, D) | ✅ A's card has “los de la curba”, D's has “los de la Curva” | ❌ attributed to A and B |
| Alias “Los Malditos del Puente” (A, B) | ✅ | ✅ |
| Phone 223 (B, E), weak | ✅ | ✅ |
| Near-miss account `…0000007…` (C) | ❌ the screenshot failed, so C's card has no account | not testable |

Two lessons:

* **The video was not missed because it was unreadable.** The checksum was computed, written in both cards, and then not compared. Comparing two 64-character strings across six short cards (13.6 KB in all) is the easiest part of the whole job.
* **The alias slip is partly spelling.** “curba” in A's card versus “Curva” in D's card is exactly the kind of difference that defeats a text comparison, and the card format has no place where aliases are written in a normalised way.

### Where the company report's defects come from

| Defect of the company report | Born in |
|---|---|
| “Co-workers” and holder initials shown as aliases | the cards of C and the office |
| “BilleteraSur” and “Caja Sur” shown as places; “Comas” shown as a place for two people | the cards of the office, A and E |
| C's level 3 | C's card |
| The `****8806` line | the office card |
| A citation to a file that does not exist | B's card |
| **Missed video; “Curva” given to A and B; no warning that the account may belong to a third party** | **the company step itself** |

Most of the company report's visible errors were **inherited from the cards**. Fixing the card format fixes most of them.

---

## 7. The saving step

* **Two of nine saved files are not cards.** The knowledge expert saved *its own skill catalogue* (mostly Chinese text and a tool error) twice, once under the name of A and once under X. They are byte-identical.
* **The NAS never overwrites.** Each save adds a timestamp and an identifier to the name, so repeated attempts pile up: nine files for six people.
* **Formatting is lost.** B's card is one line with literal `\n` characters; E's is one block. Only C, D, A's final card and the office card keep readable lines.
* **A one-line card** (A, first) shows what an earlier, shorter instruction produced: the content is right, the evidence table is missing.
* **This explains an earlier moment of the run.** Around 13:15 the only valid card in the folder was B's: the files for A and the office were the catalogue. That is why the assistant, asked for a company report, said it could identify no matches from a single valid card ([limits](10-limits-failures-and-fixes.md)).
* The real company report could not be saved at all (five attempts), as described in [limits](10-limits-failures-and-fixes.md).

None of this is silent: the card appears in the chat first and the NAS asks before writing. But it means **every card has to be read by a person before the save is approved**.

---

## 8. Corrections to what we said before

Reading the real files changed three statements in this documentation, and they have been corrected:

1. **“A card invented a transcript for the inaudible voice note.”** Not supported. Every phrase in E's card traces to a screenshot, the cut-out image or another voice note. The real failure is **a gap that was not reported**: the inaudible audio is counted as read and no gap is listed.
2. **“48 of 48 fingerprints exact.”** The 48 values are right, but one was typed with a capital letter. We now say “48 of 48 correct”.
3. **The answer sheet's date for A's level 3.** The sheet puts level 3 on 10 November (a screenshot) and level 2 on 9 November. After the 2 December edit of the test data, the English voice note of 9 November already says “we will kill you”, so A's card, which dates level 3 on 9 November, is **supported by the file**. The sheet is a day late.

---

## 9. A note on the test data

The 18 voice notes were generated in English from Spanish originals because the test NAS's transcriber has no Spanish. The synthetic English voice mangles Spanish words, and the NAS transcriber wrote what it heard. D's card shows it:

| Intended | What D's card quotes |
|---|---|
| *soles* (the currency) | “souls” (“Five thousand souls one time only, and five souls per pass”) |
| *los de la Curva* | “Blast a la curve” |

A local check of the same audio with a different transcriber gave similar slips (“Al Teo” for *el Tío*, “Incomas” for *Comas*). So the cards quote the audio **faithfully**: the mistakes come from the test voice, not from the Skill. The practical consequence is that **matches that rely on a spoken alias are fragile in this test**. The shared 8-word phrase was found through the Spanish screenshot and chat, not through the audio.

---

## 10. What the cards show the Skill does, and does not do

| It does | It does not (yet) |
|---|---|
| Write one card per person in a fixed seven-part layout | Keep that layout when saving: two cards lost their line breaks |
| Print a fingerprint for **every** file, videos included, with the right value | Compare those fingerprints across cards once it writes the company report (the video) |
| Add up only legible receipts and keep declared cash apart | List an unreadable receipt as a gap |
| Say when a video was not read or a screenshot failed | Say when an **inaudible** audio was not understood |
| Quote threats word for word, in their language, with the file | Always cite the right file |
| Separate a place named in a threat from a place where something happened (once, in D) | Do it consistently, or tell a bank or an app from a place |
| Keep the company report pseudonymous | Keep the **cards** free of names, schools and plates |
| Pick the newest card of each person | Notice that a newer file is not a card |
| Ask permission before every write | Save the right text every time |
| Raise the level only on evidence | Apply its own rule when a card says “shot at my bus” (C) |

---

## 11. What to change first

1. **Treat a card as a draft the person reads before approving**, and say so in the Skill's last line.
2. **Add one “keys” line to each card** (hashes, accounts, phones, aliases in lower case, one value after another) so that the company step compares plain strings instead of reading tables.
3. **Make the company step compare every hash**, videos included, and print each shared hash with its two files.
4. **Add a final check inside the card step**: look for a capitalised name, a school or a plate-shaped word, and replace it before writing.
5. **Report a file with an empty or low-confidence transcript as a gap**, in the “files not read” line and in the gaps.
6. **Make the save step verify what it saved**: the first line must be the card's own heading, otherwise do not save.
7. **Keep a card's own level rule in force**: “shot at my bus” is level 4.

---

## Files

* The nine files: [`nas-validation/outputs/informes/`](../nas-validation/outputs/informes/) and the archive [`Informes.zip`](../nas-validation/outputs/Informes.zip).
* The answer sheet used here: [`datos-prueba/nas-day-english/RESPUESTAS-ESPERADAS.md`](../datos-prueba/nas-day-english/RESPUESTAS-ESPERADAS.md) (never upload it to a NAS).
* The earlier file-by-file results from screenshots: [`nas-validation/PER-FILE-RESULTS.md`](../nas-validation/PER-FILE-RESULTS.md).

<p align="right"><a href="14-faq-and-glossary.md">FAQ and glossary →</a></p>
