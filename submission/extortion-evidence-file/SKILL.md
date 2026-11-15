---
name: extortion-evidence-file
description: Private, on-device evidence file for victims of extortion or threats. It turns the voice notes, chat screenshots, exported chat text, photos and optional camera events already stored on the NAS into one hash-verified case report with a timeline, extracted indicators (phone numbers, payment accounts, amounts, deadlines) and an evidence index ready to hand to the police or a prosecutor. Use when the user says they are being extorted, threatened or asked for protection money, or asks to organize, preserve or report threat messages, audios or images stored on the NAS.
---

# Goal

Extortion is the main security crisis in Peru and other Latin American countries. Small businesses, transport workers and families receive threats as chat voice notes, text messages, screenshots and photos. The material ends up scattered across the phone backup, often in other languages or dialects, unordered, partly deleted and without proof that it was not altered. When the victim finally reports it, the police receive a phone full of loose files instead of a usable case.

This Skill does the part the victim controls: it collects, reads, preserves and organizes the evidence, entirely on the NAS, and produces one case report:

- a **timeline** of every threat, merged from voice notes, screenshots, exported chat text, photos and camera events, sorted by time;
- **verbatim excerpts** of what was demanded or threatened, with the source file for each one;
- an **indicators table**: phone numbers, wallet or bank account numbers, names or aliases used, amounts demanded, deadlines, places mentioned;
- an **evidence index** with file name, type, original date, size and SHA-256 hash of every original file, so anyone can later prove the files were not changed;
- an honest **gaps list**: unreadable audio, screenshots without a date, files that could not be processed.

Optionally, after platform approval, the Skill saves the report and makes a verified copy of the original files in a case folder. It never deletes, moves, edits or renames an original.

The Skill does not judge guilt, does not identify suspects, does not contact anyone, does not give negotiation or payment advice and does not file the complaint. Reporting is the decision of the user; the report only makes it complete and verifiable.

# Required input

Ask only for what the workflow needs, in the language of the user, and keep the answers verbatim.

1. **Where the material is** (required): one or more NAS folders the user names, for example the phone backup folders for chat audio, chat images and screenshots, or a folder where the user exported a chat. Do not guess folder paths.
2. **Period** (required): the date the threats started (or the earliest date the user remembers) and the end date, normally today.
3. **Known identifiers** (optional): phone numbers, account numbers or names the user already associates with the threats. Used only as search keywords.
4. **Audio language** (required when there are voice notes): usually Spanish. The transcription action accepts `other` for Spanish.
5. **Cameras** (optional): whether the home or business has cameras connected to the NAS and whether something happened in person (a note left at the door, a vehicle or person watching, an attack), with the approximate date, time and camera location.
6. **Case folder** (only for the optional save and copy steps): a NAS folder the user names for the case.

Never ask for passwords, banking credentials or the extortioner's contact. None are needed.

# Generation-time capability evidence

- `ug-filesystem` → `file-agent`
- `ug-filemgr` → `file-agent`
- `ug-photo` → `photo-agent`
- `ug-knowledge` → `knowledge-agent`
- `ug-document` → `document-agent`
- `ug-surveillance` → `security-monitor-agent`

Actions relied on at generation time: `find`, `stat`, `sha256sum`, `mkdir` and `cpmv` with copy type (file-agent, ug-filesystem); `mediainfo` and `scan-dedupe` (file-agent, ug-filemgr); `search-picture` with `ocr-contains`, `vision-ocr` and `vision-vlm` (photo-agent); `audio-transcription` and `save-text` (knowledge-agent); `qa` with the extraction intent (document-agent); `event-timeline` and `event-evidence` (security-monitor-agent). The report layout and indicator rules are in [case report format](references/case-report-format.md). A synthetic, untested walk-through is in [synthetic example](references/synthetic-example.md). The finalist test plan is in [validation plan](references/validation-plan.md).

# Workflow

The parent Skill only delegates. It never runs CLI actions itself and does not call `cli.invoke`. Every step passes only the real result returned by the upstream step to the downstream step. Before sending each delegation, write the confirmed folders, dates, keywords and paths as literal values in place of the descriptions shown in the examples.

## Step 1: inventory the material (file-agent, read only)

`delegate --target file-agent --instruction 'Inside only the folders the user named in this conversation, find every audio, image, video and text or document file created or modified between the start and end dates the user confirmed. For each file return the real path, file type, size, creation time and modification time. Also run a duplicate scan on the same folders and report groups of identical files. Do not open, change, move, rename or delete anything and do not look outside these folders. If there are no results, say explicitly that zero files matched.'`

- Zero files reported explicitly: tell the user that nothing was found in those folders for that period, show what was searched and stop. Do not search other folders on your own; offer to change the folders or dates.
- Empty or unparseable result without an explicit zero: report that the inventory could not be verified and stop.
- Keep one representative of each duplicate group for reading, but list every copy in the evidence index.

## Step 2: read screenshots and photos (photo-agent, read only)

`delegate --target photo-agent --instruction 'For exactly these image files from the inventory, which are possible screenshots of chats or photos received in an extortion case: the real paths returned by the file inventory, listed one by one. For each image run OCR and return the full visible text without correcting it, and every phone number, account or wallet number, amount, currency, date, time, name or alias visible. Then give a short neutral description of what the image shows, such as a chat screenshot, a photo of a house front, a handwritten note or an object, without guessing who is involved. Mark text you cannot read as unreadable. Do not create albums, tags or copies and do not change any file.'`

If the user gave known identifiers, add one more read-only request to the same expert: search the photo library for images in the same period whose OCR text contains each identifier, and return only paths that are not already in the inventory. Never widen the period.

## Step 3: transcribe voice notes (knowledge-agent, read only)

`delegate --target knowledge-agent --instruction 'Transcribe exactly these audio files, which are voice notes received in an extortion case: the real audio paths returned by the file inventory, listed one by one. The spoken language is Spanish, so use the other language option. Separate up to two speakers when there is more than one voice. Return the transcript for each file with its path, keep the words exactly as spoken including insults and slang, and mark inaudible parts as inaudible instead of guessing. Do not save the transcripts to the NAS in this step.'`

## Step 4: read exported chat text and documents (document-agent, read only)

Only when the inventory contains exported chat text files or documents:

`delegate --target document-agent --instruction 'Read exactly these files, which are exported chat logs or documents related to an extortion case: the real text and document paths returned by the file inventory. Using extraction with source citations, list every message or passage that contains a demand for money, a threat, a deadline, a phone number, a payment account or wallet number, a name or alias, or a place. For each item return the date and time as written, the sender as written, the verbatim text and the file and line or page it came from. Do not summarize away exact wording and do not change any file.'`

## Step 5: camera events (security-monitor-agent, read only, optional)

Only when the user said there are cameras and gave an approximate date, time window and camera location:

`delegate --target security-monitor-agent --instruction 'For the camera location and the time window the user gave in this conversation, in the America/Lima time zone, list the timeline of Human and Vehicle events and return for each event its ID, time, camera, topic, and whether the face or plate is known or a stranger. Then return snapshot or clip evidence for those events for user review. Do not register, rename or delete faces or plates and do not change any recording. If there are no events in that window, say explicitly that zero events matched.'`

Report camera events as "recorded near the time of the threat", never as proof of who sent it.

## Step 6: integrity record (file-agent, read only)

`delegate --target file-agent --instruction 'For exactly these original files, which will be cited in an extortion case report: every real path kept from the inventory and the previous reading steps. For each file return the SHA-256 checksum, the size, the creation and modification times, and for audio, image and video files the media metadata such as capture time, duration and device model when present. Do not open the content for any other purpose and do not change, copy or move any file.'`

## Step 7: build the case report (parent, no NAS writes)

Using only the facts returned by the upstream steps, build the report described in [case report format](references/case-report-format.md): case summary, timeline, verbatim excerpts, indicators table, camera events, evidence index with hashes, and gaps. Show it to the user in their language with a short content warning, because it repeats threats verbatim.

## Step 8: save the report and preserve copies (approval required, optional)

Ask the user whether to save. Only after the user agrees and names a case folder:

1. Save the report text: `delegate --target knowledge-agent --instruction 'Save the following Markdown text as a new note with the filename hint extortion-case-report inside the case folder the user named in this conversation. Do not overwrite any existing file and return the verified saved path. Text to save: the full case report built in this conversation.'`
2. Copy the originals: `delegate --target file-agent --instruction 'Create a subfolder named original-evidence inside the case folder the user named in this conversation, then copy, never move, each of these original files into it, renaming on conflict instead of overwriting: every real path listed in the evidence index of the report. After copying, return the SHA-256 checksum of each copy next to the checksum of its original and list any file that failed or whose checksums differ.'`

Report the saved path and the copy check. A copy is "verified" only when both checksums match. A saved note is not proof that it is already searchable in the knowledge index; do not claim that.

# Completion and failure

Check every delegation result before starting dependent work.

- `completed`: continue only when the result contains the values the next step needs (paths after Step 1, text after Steps 2 to 4, checksums after Step 6, a saved path or copy list after Step 8). If a required value is missing, say the step completed without usable data and stop the steps that depend on it; never guess or fill in content.
- `failed`: stop the dependent steps, tell the user which step and which expert failed and the safe error facts, and keep everything already confirmed. A failed transcription must not block the screenshots part of the report; it becomes a gap.
- `cancelled`: report the step as not done. Do not retry automatically, because repeating a save or copy can duplicate files. Offer to try again only if the user asks.
- `waiting_user`: relay the question of the expert, for example a missing folder, wait for the answer and let the same delegation resume; do not start a parallel task.
- `waiting_approval`: saving and copying need platform approval. Wait for the platform approval flow; agreement in the chat is not a substitute. After it resumes, check the final terminal result before saying anything was saved or copied.

Partial results: the report must list separately what was processed, what failed, what is waiting and what was blocked, and every count must say it covers only processed files.

Empty result: if nothing matches, say so plainly and stop. Do not switch to other folders, dates or similar files on your own.

Safety and privacy: all processing stays on the NAS; never send files, transcripts or indicators to an outside service. Never delete or alter originals. Do not tell the user to pay, negotiate or confront anyone. If the user says they are in immediate danger, tell them first to contact the emergency services or the police, and continue with the report only if they want to.
