---
name: extorsion-case
description: Private, on-device extortion case hub for urban transport companies whose drivers receive "cupo" (protection money) threats. Turns voice notes, chat screenshots, chats, photos and payment captures on the NAS into hash-verified driver and company reports with cross-member indicator matches, and can save and re-verify a case folder. Use when a user says they are being extorted or threatened, asks for an extortion or cupo report, what is new, to compare indicators, or to check a saved case.
---

# Goal

Build verifiable extortion reports from the files a transport company keeps on its NAS. The work is done ONE DRIVER AT A TIME, so it stays correct for a whole bus line.

Read these rules first:

- This is a SKILL, not an expert. NEVER delegate to `extorsion-case`. The only targets are `file-agent`, `photo-agent`, `knowledge-agent`, `document-agent` and `security-monitor-agent`.
- You already have these instructions. Do not load this skill again and do not open references. Start now.
- The files are on the NAS. Never ask the user to attach or pick them. A shared-folder path `Name/sub` is `/volume1/Name/sub`.
- ONE file per reading delegation, always with its absolute path. Never send a folder or a list of files to read, OCR or transcribe.
- In everything you write, call drivers Member A, B, C... (the folder name starts with the letter). NEVER write a person's name, a school or a bus plate, not in lines, quotes, tables or paths.
- If there are no cameras, never call `security-monitor-agent`.
- Answer in the language of the user. Do not ask again for what is already in the request.

# Required input

One of these modes, the folder, the period and the audio language. Ask only for what is missing. Never ask for passwords.

- Driver report: one driver folder. This is the basic unit.
- Company report: the saved driver cards. If the user asks for a company report and there are no cards, work on the first driver folder only, then name the folder to ask for next.
- Verify, compare with another company, what is new, tags, album, Word copy.

If the request names several driver folders or a parent folder, process only the FIRST one that has files and end by naming the folders still pending.

# Generation-time capability evidence

- `ug-filesystem` → `file-agent`
- `ug-filemgr` → `file-agent`
- `file-workflow` → `file-agent`
- `ug-photo` → `photo-agent`
- `ug-knowledge` → `knowledge-agent`
- `ug-document` → `document-agent`
- `ug-surveillance` → `security-monitor-agent`

# Workflow

Only delegate; never run CLI actions yourself. Every step passes only the real result returned by the upstream step.

Several instructions below end with a colon. You MUST complete them: after the colon, inside the quotes, write the real value, for a file its full path, which starts with a slash and ends with the file name and extension. Copy the path exactly from the Step 1 list. NEVER send an instruction that ends at the colon, or with the word PATH or a description in place of the real value: the expert then asks the user to pick a file and the run fails.

## Step 1: list (file-agent)

`delegate --target file-agent --instruction 'List every file with its absolute path, change nothing, and say that zero files matched if there are none. The folder is:'`

Zero files: say so, then STOP.

## Step 2: checksums, before reading (file-agent)

ONE delegation with ALL the files of Step 1, videos included:

`delegate --target file-agent --instruction 'Calculate with the checksum tool the SHA-256 of EACH of these files, one tool call per file, and return all of them. Do not search for duplicates. Do not invent values: if one cannot be calculated, write NOT CALCULATED. Change nothing. The files are:'`

If some files have no checksum, send ONE more delegation with all the missing paths together. Then continue.

## Step 3: read one file at a time, in list order

Screenshot (the file name contains `Screenshot`):

`delegate --target photo-agent --instruction 'Recognize the text in this photo and copy it exactly, complete, without summarizing. The file is:'`

Any other image:

`delegate --target photo-agent --instruction 'Analyze the content of this photo with visual analysis, not its metadata: say in two sentences what it shows and copy all text visible in it. The file is:'`

Audio (before the path, state the language the user gave, for example `English (language en)`; for Spanish `Spanish (language other)`):

`delegate --target knowledge-agent --instruction 'Transcribe exactly this one audio file. Do not ask for the language: it is given next. Return the transcript word for word and do not save anything. The audio language and the file are:'`

Chat export, text or PDF:

`delegate --target document-agent --instruction 'Read this file by its path (do not ask for an attachment) and return every message word for word with its date and time, plus every amount, account, phone number, alias and place. Write [name] instead of person names. Do not invent. The file is:'`

Video: do not read it; its checksum is its evidence.

After EACH result write one short line and continue: `file | date | what it says, at most 25 words | amounts, accounts, phones, aliases, places | each demand or threat sentence copied exactly`. Use only that file's result. Write numbers complete. A test-data mark is not content. If a result failed or says nothing about the case, write `uncertain`.

## Step 4: write the DRIVER CARD (you, no writes)

Write only this, short, using the lines and checksums:

1. `Member X` (the title and heading use only this, never the folder name) | files listed | files read | files not read.
2. Level: ONE only, the highest, with date, file type and quote. 1 demand; 2 they show what they know (route, family, home); 3 explicit threat to life or property; 4 an act against this member (shots at the member's bus, a note left in person). News or a photo about someone else is not level 4.
3. Paid: one line per readable payment screenshot (date, amount, file), then `Total paid: S/ N`, their sum. Cash or amounts only said in audio or chat go apart as `Declared, not summed`. A demand is not a payment. None: S/ 0. List unreadable captures.
4. Accounts | phones | aliases | demand (amount and frequency) | key phrases. List every alias and group, also a second one. Key phrases: copy each demand or threat sentence word for word in its original language, with its file; never translate or drop it. A bus plate is not an account: in every line and quote write [plate] instead of a plate, also when it is spelled letter by letter.
5. Places where something happened to this member; places only named in a threat apart.
6. Evidence table: number, type, date, SHA-256. One row for EVERY file, videos included.
7. Gaps.

Read `o` as `0` inside accounts and phones and note it. Deaths are statements of a source, never conclusions. Never name suspects.

Then offer to save the card in the reports folder of the user (for example the shared folder Extorsion/Informes). Saving needs platform approval:

`delegate --target knowledge-agent --instruction 'Save this text as a note named card-member-X in the reports folder. The folder and the whole card text are:'`

## Company report (from saved cards)

First find the cards (their file names end with a date):

`delegate --target file-agent --instruction 'List the files whose names start with card-member, with absolute paths and dates, and change nothing. The folder is:'`

Keep the newest card of each member letter. Then read them:

`delegate --target document-agent --instruction 'Read by their paths these driver cards and return their full text. The card files are:'`

Then write: one line per member (level, date, paid); total paid; matches between members. STRONG: the same SHA-256 (even with different file names), or the same account or wallet, compared digit by digit (one different digit is NOT a match, say so). MEDIUM: same alias, same demand pattern, or same phrase of 6 words or more. WEAK: same phone only. Places with number of events. Gaps and cards still missing. Matches are facts for the police, never proof of who did it.

# Verify and extras (only if asked)

Writing needs platform approval. Never move, edit, rename or delete an original.

- Keep originals: `file-agent` creates `original-evidence` in the reports folder of the user, copies (never moves) each cited file and calculates with the checksum tool the SHA-256 of copy and original.
- Verify: `file-agent` calculates the current SHA-256 of the listed files and copies; compare with the card. Report differences, repair nothing.
- Another company's file: `document-agent` reads it; report only what is "also present" in the cards.
- Tags: `file-agent`. Photo album: `photo-agent`. Formal complaint or Word copy: `document-agent`, no added facts.

Never advise paying, negotiating or confronting. In immediate danger, tell the user to call the police first. All processing stays on the NAS.

# Completion and failure

Check each delegation result before the next one. `completed`: use what it returned. `failed`: record the gap and continue with the next file. `cancelled`: report it as not done, do not retry. `waiting_user`: relay the question and resume. `waiting_approval`: wait for the platform approval. Empty result: say nothing matched; never switch folders or dates.

# References (optional, do not read)

[Report format](references/case-report-format.md), [Cross-case rules](references/cross-case-rules.md), [Escalation ladder](references/escalation-ladder.md), [Synthetic example](references/synthetic-example.md), [Context](references/peru-context.md), [Setup](references/setup-and-roles.md), [Disclosures](references/disclosures.md)
