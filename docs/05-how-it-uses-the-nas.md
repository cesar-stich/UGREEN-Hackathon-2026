<p align="center"><a href="README.md">Guide</a> · <a href="04-evidence-gallery.md">Evidence gallery</a> · <b>NAS features</b> · <a href="06-the-run-on-the-nas.md">The run</a> · <a href="07-results-expected-vs-obtained.md">Results</a></p>

# Which NAS features the Skill uses (and which it does not)

The Skill is **text only**: a `SKILL.md` and seven reference files. It contains no code, no model and no network call of its own. Everything it can do is done by **the NAS’s own assistant and its experts**, which the Skill instructs. That is exactly why the NAS matters: take the NAS away and the Skill has nothing to run on.

This page lists each NAS capability, how the Skill uses it, the proof we captured on the real UGREEN NAS (12 December 2026), and an honest status:

| Status | Meaning |
|---|---|
| ✅ **Used and shown** | We saw it work on the real NAS; a screenshot or a number backs it |
| ⚠️ **Used, with limits** | It worked, but not reliably or not fully |
| 🧪 **Designed, not tested** | It is in the Skill or the design, but the real-NAS run did not exercise it |
| ➖ **Not used** | Deliberately left out of this case, or not available |

## At a glance

| # | NAS capability | How the Skill uses it | Status |
|---|---|---|---|
| 1 | **Smart Task Agent (“Uliya”) loads the Skill** | The person writes one sentence; the assistant loads `extorsion-case` | ✅ |
| 2 | **File-manager expert** | Lists a folder with full paths; finds the saved cards | ✅ |
| 3 | **Checksum tool (SHA-256)** | One fingerprint per file, computed on the NAS | ✅ 48 of 48 correct |
| 4 | **Photo-recognition expert** | OCR of screenshots; visual analysis of photos | ⚠️ works, accuracy mixed |
| 5 | **Knowledge expert: audio transcription** | Turns voice notes into text with a stated language | ⚠️ no Spanish on the test NAS |
| 6 | **Document expert** | Reads exported chats, the PDF minutes and the saved cards | ✅ |
| 7 | **Approval gate** (“Allow once” / “Deny”) | No file is written without the person’s approval | ✅ |
| 8 | **Shared folder `Extorsion` and its `Informes` subfolder** | The case lives in one shared folder; reports go to one subfolder only | ✅ driver cards · ⚠️ company report not saved |
| 9 | **Files app (thumbnails and viewer)** | How a person browses and checks the evidence | ✅ (the person’s tool, not the Skill’s) |
| 10 | **Folder permissions per user** | A member sees only their own folder; the administrator sees all | 🧪 one account only |
| 11 | **Phone auto-backup into personal folders** | How evidence gets to the NAS in the first place | 🧪 outside the Skill; not tested |
| 12 | **Tags, Photos album and Word copy** | Optional extras after a report | 🧪 the Word copy opened a file picker; the rest untested |
| 13 | **Security-camera expert** | Only if cameras exist | ➖ no cameras in this case |
| 14 | **Video analysis** | Would read videos | ➖ not done; the fingerprint is the evidence |
| 15 | **Spanish transcription** | Would transcribe Spanish voice notes | ➖ not available on the test NAS |

## Proof, one capability at a time

### 1 and 2. The assistant loads the Skill and delegates to the file-manager expert

<table><tr>
<td width="50%"><img src="assets/nas/uliya-driver-01-prompt-and-list.png" alt="Uliya loading extorsion-case and delegating to the file manager assistant to list the files"></td>
<td width="50%"><b>One sentence is the whole request.</b><br>“Use the skill extorsion-case. Driver report for the folder …/B-…, 1 November 2026 to today. The audio is in English. There are no cameras.”<br><br>The step list reads: <i>Load “extorsion-case” · Delegate to the expert “File-manager assistant” with the instruction “List every file with its absolute path…” · Load “File search” · Search files.</i><br><br>The Skill never touches a file itself: it writes an instruction and the right expert acts.</td>
</tr></table>

### 3. The checksum tool seals every file

<table><tr>
<td width="50%"><img src="assets/nas/uliya-driver-02-checksum-tool.png" alt="Delegation to the file manager with the checksum tool, followed by one 'Calculate the SHA256 of the file' step per file"></td>
<td width="50%"><img src="assets/nas/uliya-driver-03-checksums-done.png" alt="The last checksum steps done, then Step 3: read files one by one"></td>
</tr></table>

The Skill sends **one** instruction for all the files of a person (videos included) and the expert answers with **one “Calculate the SHA256 of the file” step per file**. Earlier versions let the model guess fingerprints and it invented them; forcing the NAS tool fixed that. **All 48 fingerprints of the case were exact**, which is the base for every “same file” match.

### 4. The photo expert reads screenshots and analyses pictures

<img src="assets/nas/uliya-driver-05-photo-analysis.png" alt="Delegation to the smart-albums expert, loading Photo recognition and analysing the photo content" width="60%">

For screenshots (chat captures, payment receipts) the Skill asks for OCR; for other pictures, a visual analysis. The expert shows up in the interface as the smart-albums expert with the *Photo recognition* tool. It read account numbers, amounts and chat text well in most cases, and it sometimes missed fine detail (see [per-file results](../nas-validation/PER-FILE-RESULTS.md)).

### 5. The knowledge expert transcribes audio, in a language the person states

<img src="assets/nas/uliya-driver-04-audio-transcription.png" alt="Delegation to the knowledge assistant with the Audio knowledge extraction tool, then Transcribe audio" width="60%">

The Skill sends **one audio at a time** and names the language. The test NAS’s transcriber offered Chinese, English, German and Japanese, **not Spanish**, so the voice notes of the case were regenerated in English for the test (`.m4a`). In a company that really speaks Spanish this limit has to be solved on the NAS side; it is not something the Skill can change.

### 6. The document expert reads chats, the minutes and the saved cards

For the company report the Skill finds the saved cards with the file-manager expert, keeps the newest card per person and has the document expert read them:

<img src="assets/nas/uliya-company-01-find-cards.png" alt="Delegating to the file manager, loading File search and searching for card-member*, then listing the 9 cards found and the newest per member" width="60%">

Nine cards were on disk (some people had several attempts). The Skill kept **the newest per person: 6 of 6 correct**.

### 7. The approval gate: nothing is written unless a person allows it

<img src="../nas-validation/media/04-approval-gate.gif" alt="Animation: the NAS asks permission to write a file and the person chooses Allow once or Deny" width="80%">

The NAS assistant ran in “ask every time” mode. Every write produced a dialog and **a person had to choose**. When the dialogs were denied, **nothing was written**. That is the behaviour we want for a tool that handles evidence.

### 8. One shared folder, one place for the output

<table><tr>
<td width="50%"><img src="assets/nas/files-01-extorsion-root.png" alt="The Extorsion shared folder"></td>
<td width="50%"><img src="assets/nas/files-10-informes-top.png" alt="The Informes folder with saved driver cards"></td>
</tr></table>

The evidence is in `Extorsion/Caso-Linea47`; reports are written only to `Extorsion/Informes`. Nine driver cards were saved there after approval. The company report could **not** be saved (see [limits and fixes](10-limits-failures-and-fixes.md)).

### 9. The Files app is where a person checks the evidence

<img src="assets/nas/files-04-B-top.png" alt="Files app showing driver B's folder with photos, chat, receipts and voice notes as thumbnails" width="60%">

Thumbnails of photos and screenshots make it easy to confirm that what the report says matches what is in the folder. The Skill does not drive this app; it is the person’s way to verify the work.

## What the Skill does *not* take advantage of (and why)

* **Per-user permissions** are part of the design (members see only their folder), but the test used **one account**, so we cannot claim the separation was exercised.
* **Phone auto-backup** is how files would arrive in each person’s folder. It lives in the NAS app, not in the Skill, and we did not test it.
* **Cameras**: a company may have cameras, and the Skill can hand camera questions to the NAS’s security expert. This case has none, so the Skill is told never to call that expert.
* **Video analysis**: videos are sealed with a fingerprint but not read. The result was a real miss: the same video had reached B and C and the report did not say so.
* **Tags, Photos album and a Word copy** were designed as optional extras. The Word copy opened a file picker the assistant could not complete, and the others were not exercised.
* **Spanish transcription** is not offered by the test NAS’s transcriber.

## Why a NAS, and not a chatbot in the cloud

| What a cloud chatbot would do | What the NAS does |
|---|---|
| Needs the files uploaded to a third party | The files stay in the company’s own shared folder |
| Has no tool to fingerprint the files themselves, so a model tends to guess the hash (ours invented them before we forced the tool) | Computes SHA-256 with a checksum tool, on the files themselves |
| Has no sense of folders, owners or permissions | Respects the folders the company already set up |
| Writes where it likes | Asks the person before writing, and only into one folder |
| Is one more account to trust with the most sensitive files a company has | Is a box the company already owns |

<p align="right"><a href="06-the-run-on-the-nas.md">Next: the run on the NAS →</a></p>
