<p align="center"><a href="README.md">Guide</a> · <a href="17-anatomy-of-the-reports.md">Anatomy</a> · <b>Skeptical review</b> · <a href="19-threat-model.md">Threat model</a></p>

# A skeptical review: the ten hardest questions

We wrote down the objections we would raise if this were someone else's project, and answered each with what the evidence supports, no more.

### 1. “Is this just a long prompt?”

A Skill **is** instructions; that is the format the platform asks for. Here the instructions orchestrate four NAS experts (files, photos, knowledge, documents), with rules that came from failures on the real NAS. Each rule below exists because something broke without it:

| Rule in `SKILL.md` | What broke before it |
|---|---|
| One file per request, always with its full path | With many files at once the local model invented content; without the path it asked the user to pick a file |
| SHA-256 only through the checksum tool | Without the tool, the model wrote fingerprints that looked right and were not |
| Fingerprints **before** reading | A fingerprint taken after reading cannot prove the file was not changed in between |
| One person per request, then a company report from saved cards | A whole line in one conversation lost track of who said what |
| “Never write a name, a school or a plate” | Early runs printed real-looking names from folder names |

See [design decisions](22-design-decisions.md) for the version history.

### 2. “Would a bus company really have a NAS?”

We do not know. That is an **adoption assumption**, not something we observed, and we say so everywhere. What we can say: a company already has a depot where everyone meets every day, and the evidence already exists on workers' phones. The plan to find out is a [pilot with one line](21-pilot-plan.md), not a claim.

### 3. “Synthetic data proves nothing about real victims.”

Agreed, partly. Synthetic data proves the **mechanics**: that fingerprints are right, that totals add up, that identical files are found, that a different account is not linked. It cannot prove usefulness to a real driver. Using real victims' evidence for a hackathon would have been wrong. The case was built to be hard on purpose: traps (a near-identical account, a 5-word phrase, the same district), an inaudible voice note, a blurred receipt.

### 4. “5 of 6 cards broke your own privacy rule.”

True, and it is the most serious failure. The rule is written, repeated in the card format, and the local model still broke it in five cards. Two things limited the damage: the **company report used pseudonyms only**, and every save waited for a person's approval. Neither is a fix. The [1.0.9 proposal](20-roadmap-1.0.9-proposal.md) moves the rule to a check the person sees before saving. We do not claim it is fixed.

### 5. “The company report was never saved.”

True: five attempts, none saved. It exists in the chat and in our screenshots. A user today must copy the text. The proposal is to save it in parts. Note what the denials **do** show: nothing was written without approval.

### 6. “It missed the strongest evidence: the identical video.”

True. Both cards list the same video fingerprint (`574051…`); the company report did not compare them because it treated videos as “not analysed”. That is a comparison bug, not a reading limit, and the fix is simple: compare **every** fingerprint, whatever the file type.

### 7. “It does not read video or Spanish audio.”

Video: by design in 1.0.8. The fingerprint is the evidence, and identical videos should still match (see 6). Spanish: the test NAS's transcriber listed Chinese, English, German and Japanese only, so the test used English voice notes. We do not claim Spanish transcription.

### 8. “It is slow.”

About half an hour per person in the two runs we could time, and about 15 to 17 minutes for the company report. For a weekly case file that may be acceptable; for a line of 100 workers it means many hours of NAS time. That is our own arithmetic on two timings, not a test. Processing overnight is an idea, not something we tried.

### 9. “Why not just use a cloud chatbot?”

Because the evidence is about people who fear leaks, and the gangs are known to infiltrate companies. On the NAS, the files stay on the company's own device, the experts run there, and every write needs approval. What we did **not** test: folder permissions with two different accounts, and phone backup. We list both as untested.

### 10. “A match could get an innocent person in trouble.”

That is why the Skill grades matches and controls its wording. It never says “the same gang” or names a suspect; it says “the account ending in 01 appears in files of A, B and G”. Accounts can be borrowed (the so-called *mulas*), files forwarded, numbers spoofed, digits misread by OCR. One gap remains: the 1.0.8 company report did **not** add the “this account may belong to a third party” warning that its rules ask for. See the [threat model](19-threat-model.md).

<p align="right"><a href="19-threat-model.md">Next: threat model →</a></p>
