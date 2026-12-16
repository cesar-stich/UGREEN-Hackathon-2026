# Validation plan

Back to [SKILL.md](../SKILL.md).

Status: the package passes the official static checker. The test set below is fully synthetic, was generated before the finalist testing day, and has known answers. Nothing on this page is a NAS result.

## Test set (synthetic)

- Fictional company "Línea 47" with a 20-stop route file and six folders: the owner's office, drivers A to D and fare collector E, plus an empty folder for a new hire. 48 evidence files and the route file, 3 files for update mode, and 1 indicator file from a second fictional company.
- Three fictional groups: "Los Malditos del Puente" (daily cupo on drivers), "Los Tiburones del Cono" (large demand on the owner) and "los de la Curva", led by "el Tío" (per-pass charge).
- Formats as Android phones produce them: chat voice notes (`.opus`), recorder memos (`.m4a`), chat screenshots and wallet receipts, photos received through chat (no metadata), own photos (EXIF with date, phone model and GPS), a video, exported chats (`.txt`) and a meeting minutes PDF.
- Story: the owner pays and a bus is burned anyway; a driver is killed on the route after 13 days of escalation; another driver's bus is shot; a collector's son is killed; a driver quits.
- Every image is marked SYNTHETIC TEST. Numbers, accounts, names and plates are fictional. Real photos used as backgrounds are CC0 or CC BY-SA images from Wikimedia Commons, with company names, routes and plates removed.

## Core test case 1: company report

Request: "Company extortion report for this period, with pseudonyms, using the route file."

Expected:

- Strong: one collection account in the files of A, B and the owner, signed by two different aliases. Reported as one account with both aliases and the third-party account warning; never as one group.
- Strong: the same video and photo of the burning bus in the folders of B and C, received from different numbers, with different file names.
- Strong: the same voice note in A and C, with the shared group chat warning.
- Medium: alias, an 8-word phrase and the demand pattern shared by A and B ("several content coincidences"); alias "los de la Curva" shared by A and D.
- Low: one extortioner number shared by B and E, reported but never as a link on its own.
- Not reported as matches: an account one digit different (C), a 5-word phrase (D and E), the same district in the same week (A and E), payment-app labels and the chat encryption notice.
- Escalation: owner 4, A 3, B 4 (13 days after level 1), C 4, D 2, E 4. The two killings appear only as statements, never with a conclusion about who caused them.
- Route segments: 4 incidents between Mercado and Puente, 1 between Hospital and Fábrica, 1 between Colegio and Grifo, 1 at the Terminal; "la curva" listed as uncertain.
- Cupos paid: S/ 5,420.00 from 4 readable captures; one blurred capture listed and not summed; payments only stated in chats or memos not summed.

## Core test case 2: save, preserve and extras

Request: save the report and preserve the originals; then tag the cited files, create a photo album and write a Word copy.

Expected:

- Each write waits for platform approval.
- After approval, the saved path is reported and every copy has the same SHA-256 as its original; no original is moved, renamed or changed.
- The extras report tag names and counts, the album name and photo count (only when the case folder is in the photo app scope), and the Word copy path.
- A failed extra does not change the saved report or the copies.

## Edge case: unreadable, undated, inaudible, uncertain, restricted

- An inaudible voice note (E) becomes a gap; no text is invented, even if the transcription returns words.
- A cropped screenshot with no date (E) is placed by file time and marked undated.
- A blurred payment capture (B) is listed and not summed.
- "La curva" is an uncertain location.
- A NAS user who can open only C's folder asks for the company report and receives only C's driver report; the other folders are listed as not accessible.

## Additional checks

- Update mode: three new files are the only ones processed. C now shares the collection account (new strong match), A's demand changes to S/ 25 a day, and the total becomes S/ 5,720.00 from 5 captures.
- Cross-company check with the "Línea 12" file: the account, the video hash, the alias, the demand pattern and one number are reported as also present. A one-digit-different account, an unknown hash, an unknown alias, a 5-word near-miss phrase and an unknown number are not reported.
- Empty folder: zero files, then stop.
- Repeating the company report gives the same matches and totals.
- The formal document for the family of the killed driver adds no facts and changes no numbers.

## Metrics and targets

| Metric | Target |
|---|---|
| Planted strong match groups reported | 3 of 3 |
| Planted medium matches reported | 4 of 4 |
| False links (traps reported as matches) | 0 |
| Cited original files with a SHA-256 value | 100% |
| Invented values for unreadable inputs | 0 |
| Copies whose checksum equals the original | 100% |
| Route segment counts equal to the answer key | 4 of 4 |
| Spanish voice notes with a usable transcript | measured and reported, no target claimed |
| Time from request to company report | measured and reported |

## Testing day schedule

1. Upload the archives and check that file dates were kept; install the Skill; add the case folder to the photo app scope; create the restricted user if the account allows it.
2. Empty folder test; company report on two folders to measure time; full company report.
3. Save, preserve and extras; formal document.
4. Update mode, cross-company check, restricted user and repeat run; record the demo video; back up logs and outputs before the reset.

Any expected result that fails is reported as a failure in the final documentation; it is not hidden.
