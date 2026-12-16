# Validation plan

Back to [SKILL.md](../SKILL.md). This page is for people who test the Skill; it is not a source of facts for any report.

Status: the package passes the official static checker. The test set is fully synthetic, was generated before the finalist testing day and has known answers. Nothing on this page is a NAS result.

## Test set (synthetic, published separately)

- Fictional company "Línea 47" with a 20-stop route file and six folders: the owner's office, drivers A to D and fare collector E, plus an empty folder for a new hire. 48 evidence files and the route file, 3 files for update mode, and 1 indicator file from a second fictional company.
- Three fictional groups that sign their threats with different aliases and demand different patterns.
- Formats as Android phones produce them: chat voice notes (`.opus`), recorder memos (`.m4a`), chat screenshots and wallet receipts, photos received through chat (no metadata), own photos (EXIF with date, phone model and GPS), a video, exported chats (`.txt`) and a meeting minutes PDF.
- Story: a company pays and a bus is burned anyway; a driver is killed on the route after 13 days of escalation; another driver's bus is shot; a collector's son is killed; a driver quits.
- Every image is marked SYNTHETIC TEST. Numbers, accounts, names and plates are fictional.
- The files, the generator and the answer key with every planted value are published with the project repository (folder `datos-prueba`, English summary in `EXPECTED-RESULTS.md`). The planted values are deliberately kept out of this package so that the Skill cannot copy them: every result has to come from reading the files on the NAS.

## Core test case 1: company report

Request: "Company extortion report for this period, with pseudonyms, using the route file."

Expected, checked against the answer key:

- Strong matches: one collection account signed by two different aliases, reported once with both aliases and the third-party account warning; identical files received by two members; one identical voice note with the shared group chat warning.
- Medium matches reported as "several content coincidences", never upgraded to strong; one low match on a disposable number, never a link on its own.
- No trap reported as a match: an account one digit different, a 5-word phrase, the same district in the same week, payment-app labels and the chat encryption notice.
- Escalation level per member with the justifying quote or image, and the date each level was first reached; killings only as statements.
- Route segments: each incident counted once even when several files report it; places only named in a threat listed apart; nicknames not in the route file and words that only look like stop names listed as uncertain or ignored.
- Cupos paid summed only from readable captures; payments stated in chats, memos or documents listed and not summed.
- With pseudonyms, member names, relatives' names and the name of a child's school do not appear anywhere in the company report.
- An alias profile per group: numbers, accounts and demand pattern only from files that carry that alias, the first and last date with a source file, the shared account shown under both aliases without merging them, and numbers no signed file ties to an alias listed as unattributed.
- Every gap comes with a documentation step that only concerns keeping evidence; no step tells anyone to contact, pay or confront.

## Core test case 2: save, preserve and extras

Request: save the report and preserve the originals; then tag the cited files, create a photo album and write a Word copy.

Expected:

- Each write waits for platform approval.
- After approval, the saved path is reported and every copy has the same SHA-256 as its original; no original is moved, renamed or changed.
- The extras report tag names and counts, the album name and photo count (only when the case folder is in the photo app scope), and the Word copy path.
- A failed extra does not change the saved report or the copies.

## Core test case 3: integrity check

Request, after test case 2: "Check that the saved case folder is unchanged."

Expected:

- The custody manifest saved in test case 2 is found and read; every copy and every original matches its recorded SHA-256; the answer says so in one line.
- Then a person changes only a copy (alters one byte of a text copy, deletes a copy, or adds a file inside `original-evidence`), never an original, and repeats the request. The check names exactly that difference with the recorded and current SHA-256, reports everything else as unchanged, says nothing about who or why, and repairs nothing.
- Without a manifest, the Skill says so and stops; it does not build one from the current files.

## Edge case: unreadable, undated, inaudible, uncertain, restricted

- An inaudible voice note becomes a gap; no text is invented, even if the transcription returns words.
- A cropped screenshot with no date is placed by file time and marked undated.
- A blurred payment capture is listed and not summed.
- A place nickname that is not in the route file is an uncertain location.
- A NAS user who can open only one member folder asks for the company report and receives only that member's driver report; the other folders are listed as not accessible.

## Additional checks

- Update mode: only the three new files are processed; the new values change one match, one demand pattern and the total paid.
- Cross-company check with the second company's file: only the planted shared values are reported as also present; near misses (one digit, one hash, an unknown alias, a 5-word phrase, an unknown number) are not.
- Empty folder: zero files, then stop.
- Repeating the company report gives the same matches and totals.
- The formal document for the family of the killed driver adds no facts and changes no numbers.

## Metrics and targets

| Metric | Target |
|---|---|
| Planted strong match groups reported | all |
| Planted medium matches reported | all |
| False links (traps reported as matches) | 0 |
| Cited original files with a SHA-256 value | 100% |
| Invented values for unreadable inputs | 0 |
| Copies whose checksum equals the original | 100% |
| Planted changes to a saved copy that the integrity check reports | all, with 0 false alarms |
| Route segment counts equal to the answer key | all segments |
| Names of members, relatives or schools in a pseudonymized report | 0 |
| Spanish voice notes with a usable transcript | measured and reported, no target claimed |
| Time from request to company report | measured and reported |

## Testing day schedule

1. Upload the archives and check that file dates were kept; check that one voice note of each format transcribes; install the Skill; add the case folder to the photo app scope; create the restricted user if the account allows it.
2. Empty folder test; company report on two folders to measure time; full company report.
3. Save, preserve and extras; formal document; integrity check, first clean and then after changing a copy.
4. Update mode, cross-company check, restricted user and repeat run; record the demo video; back up logs and outputs before the reset.

Any expected result that fails is reported as a failure in the final documentation; it is not hidden.
