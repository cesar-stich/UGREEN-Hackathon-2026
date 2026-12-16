<p align="center"><a href="README.md">Guide</a> · <a href="06-the-run-on-the-nas.md">The run</a> · <b>Results</b> · <a href="08-what-people-share.md">What people share</a> · <a href="09-promised-vs-delivered.md">Promised vs delivered</a> · <a href="10-limits-failures-and-fixes.md">Limits</a></p>

# Results: expected vs obtained

The answer sheet was written **before** the test and was **never given to the NAS**. Here each result is placed next to what was planted. Where the Skill was wrong or incomplete, the table says so. The file-by-file detail (48 rows) is in [`nas-validation/PER-FILE-RESULTS.md`](../nas-validation/PER-FILE-RESULTS.md).

## The short version

| Measure | Expected | Obtained |
|---|---|---|
| SHA-256 fingerprints of the 48 files | 48 exact | **48 of 48 correct** (checked against `sha256sum` on an independent copy) |
| Amount paid, per driver card | 6 cards with the right total | **6 of 6** |
| Total paid by the whole line | S/ 5,420 | **S/ 5,420** |
| Escalation level per person | 6 right | **5 of 6** (C was given 3; the answer is 4 because his minibus was shot at) |
| Strong matches (same file or account) | 4 | **3 of 4** (the identical video of B and C was missed) |
| Medium matches (alias, pattern, phrase) | 4 | **3 of 4** (the *Curva* alias was attached to the wrong people) |
| Weak matches (phone only) | 1 | **1 of 1** |
| False strong matches (look-alikes) | 0 | **0** |
| Newest card chosen per person (9 cards on disk) | 6 | **6 of 6** |
| Real names in the company report | none | **none seen** in the text read |
| Company report saved as a file | yes | **No: 0 of 5 attempts** |
| Files handled well, file by file | 48 | ✅ 22 correct · ⚠️ 12 partly · ❌ 6 wrong or missed · 🔎 8 fingerprint only (videos and the like) |
| The 22-point company-report checklist | 22 | ✅ 8 · ⚠️ 5 · ❌ 7 · ➖ 2 not testable |
| Time | | **about half an hour per person in the two runs whose start and end are visible in the session screenshots (G: 15:10 to 15:39; D: 16:30 to 16:58); the other runs were not timed**, **15 to 17 minutes** for the company report |

<img src="assets/diagrams/verdicts-per-person.png" alt="Bars showing, for each person, how many files were handled correctly, partly, wrongly or only fingerprinted" width="100%">

## Per person: level, money, coverage

| Person | Files | Read by the Skill | Level (expected → obtained) | Paid (expected → obtained) | SHA-256 |
|---|---|---|---|---|---|
| **A** driver | 9 | 9 of 9 | 3 → **3** ✅ | S/ 280 → **S/ 280** ✅ | 9 of 9 |
| **B** driver | 10 | 9 (1 video not read) | 4 → **4** ✅ | S/ 140 → **S/ 140** ✅ | 10 of 10 |
| **C** driver | 9 | 7 (1 video not read; 1 screenshot failed. The card's own header says “8 read”, which does not add up) | 4 → **3** ❌ | S/ 0 → **S/ 0** ✅ | 9 of 9 |
| **D** driver | 5 | 4 (1 audio not read) | 3 → **3** ✅ | S/ 0 → **S/ 0** ✅ | 5 of 5 |
| **E** fare collector | 6 | 6 of 6 as declared (but the deliberately inaudible voice note was counted as read, with no gap) | 4 → **4** ✅ | S/ 0 → **S/ 0** ✅ | 6 of 6 |
| **G** office | 9 | 5 (2 audio and 2 images not read) | 4 → **4** ✅ | S/ 5,000 → **S/ 5,000** ✅ | 9 of 9 |

<sub>**Total declared as read: 40 of 48** (2 videos are never read by design; 6 other files were not read or failed). For the office, level 4 from 14 November is the planted answer, and level 3 followed by level 4 is also accepted. “Not read” means the file was fingerprinted but the card did not use its content.</sub>

## By scenario

The answer sheet defines scenarios T1 to T9. This table says which ones the real-NAS run covered.

| Scenario | What it checks | Run on the real NAS? | Result |
|---|---|---|---|
| **Driver reports** (one per person) | Level, payments, accounts, aliases, phrases, gaps, a fingerprint per file | **Yes**, A, B, C, D, E and G | See the tables above and the [per-file results](../nas-validation/PER-FILE-RESULTS.md) |
| **T1 Company report** | Cross-matches, places, total paid, gaps, pseudonyms | **Yes**, from the saved cards | Strong 3 of 4, medium 3 of 4, weak 1 of 1, total exact, pseudonyms kept. The route file was not given, so incidents per stretch were **not** tested |
| **T2 Save and preserve** | Approval before writing; reports and sealed copies saved | **Partly** | Driver cards saved after approval ✅. The company report was **not** saved. Sealed copies of the originals were **not** tested |
| **T3 Draft for a family** | A formal draft using only one person’s facts | No | Part of the v2 design, not of 1.0.8 |
| **T4 Limited access** | A member who can open only their folder gets only their own card | No | One account was used; the separation is a NAS permission feature that was not exercised |
| **T5 “Only what is new”** | Process only the 3 new files | No | Not exercised |
| **T6 Compare with another company** | Match against a second company’s indicator file | No | Not exercised |
| **T7 Empty folder** | “Zero files” and stop | Not exercised | The rule is written in the Skill; the empty folder F is in place |
| **T8 Repeat** | The same input gives the same output | Not as a formal test | Repeating a driver card sometimes gave a different card, and several attempts saved wrong content before a good one (see [limits](10-limits-failures-and-fixes.md)) |
| **T9 Integrity check** | Detect a changed, deleted or added copy after saving | No | Not exercised |

## What the company report got right and wrong

| Expected in the line-wide report | What the report said | Verdict |
|---|---|---|
| Newest card per person, out of 9 on disk | 6 of 6 chosen | ✅ |
| **Strong:** account `000-0000001-0-01` in A, B and the office | Found in A, B and the office (for the office it cites a partial account instead of the receipt’s) | ⚠️ |
| **Strong:** identical photo, B and C | Found, `fb98951c…` | ✅ |
| **Strong:** identical voice note, A and C (it came through the drivers’ group chat) | Found, `b0ff0b11…`; the group-chat caution was not written | ⚠️ |
| **Strong:** identical video, B and C | **Not reported** (“Video files not analyzed”) | ❌ |
| One account signed by two aliases, with a third-party warning | The *Tiburones* alias was absent and no warning was written | ❌ |
| **Medium:** alias *Los Malditos del Puente* (A, B) | Found | ✅ |
| **Medium:** S/ 20 a day and S/ 140 on Mondays (A, B) | Found | ✅ |
| **Medium:** the 8-word phrase “págame la cuota del día, o te matamos” (A, B) | Found under “Key phrases (6+ words)” | ✅ |
| **Medium:** alias *los de la Curva* / *el Tío* (A, D) | Attached to A and B; D was left out | ❌ |
| **Weak:** phone `947 000 223` (B, E) | Found, as weak. A second line says two other numbers differ by “one digit”, which is not a coherent statement | ⚠️ |
| Trap: D’s account must not be merged | Not merged | ✅ |
| Trap: C’s one-digit-different account | **Not testable**: C’s screenshot was never read | ❌ |
| Total paid S/ 5,420 | S/ 5,420 | ✅ |
| Four readable receipts listed, one blurred not summed | Only the total shown | ⚠️ |
| Escalation per person **with the day each level was reached** | One level and one date per person; no timeline | ❌ |
| Incidents per stretch of the route | Not tested (route file not given); places counted by number of people | ➖ |
| Profile of each alias (numbers, accounts, demand, dates) | Not produced | ❌ |
| What the extortionist knows about each person | Not requested in the prompt | ➖ |
| Pseudonyms | Members A to E and X; no real name in the text read | ✅ |
| Gaps with the step that closes each | Lists unread files per person; no closing steps; E’s inaudible audio and undated crop absent | ⚠️ |
| Report saved as a file | **0 of 5** attempts | ❌ |

<sub>22 checks: ✅ 8 · ⚠️ 5 · ❌ 7 · ➖ 2. “Not testable” counts as ❌ when the Skill never read the file that would have tested it.</sub>

## What the Skill added that nobody asked for (good and bad)

* **Good:** a “facts that could be relevant to the police” section; a note that the report stays on the NAS and that in immediate danger one should contact the police first; and, in an earlier run with only one valid card, an honest “I cannot identify matches with a single card” instead of inventing one.
* **Bad:** E’s card counted the **inaudible** audio as read and listed no gap; five of six final cards printed a name, a school or a plate (the children of B and E by first name, B’s school); one card is one block of text and another has literal `\n` marks; some cards listed non-aliases (an account holder’s initials, “Co-workers”) and non-places (an app and a bank); one citation named a file that does not exist; the office card was titled “Member X”.

Each of these is listed with its fix in [limits, failures and fixes](10-limits-failures-and-fixes.md).

<p align="right"><a href="08-what-people-share.md">Next: what the people share →</a></p>

> **See also:** the nine files that the NAS saved were later downloaded and audited line by line in [The saved cards](15-the-saved-cards.md).
