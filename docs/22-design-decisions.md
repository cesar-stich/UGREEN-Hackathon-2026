<p align="center"><a href="README.md">Guide</a> · <a href="21-pilot-plan.md">Pilot plan</a> · <b>Design decisions</b></p>

# Design decisions: how the Skill got its shape

The delivered Skill is smaller than the design we proposed. This page explains why, version by version, and what each rule is for.

## From the full design to the delivered Skill

| Stage | What happened | What it taught |
|---|---|---|
| **Round 1** | A proposal, a Skill package that passes the official checker with 0 errors, and an illustrative concept video ([archive](../archive/round-1/README.md)) | — |
| **v2 design** (candidates rc1 to rc4) | Six modes and twelve steps: driver and company reports, an indicator file for other companies, “what is new”, sealed copies of originals, a later integrity check ([`design-v2/`](../design-v2/extortion-case-hub/SKILL.md)) | Complete on paper; untested on a NAS |
| **SkillHub 1.0.2** | Published, but would not install on the NAS: error 10604, “the skill name does not match” | The Skill name and the package name must be identical |
| **1.0.3** | Installed. In the first runs it tried to call itself as an expert, invented data when given many files, and printed names from folder names | The rules on the next lines |
| **1.0.4 and 1.0.5** | A shorter `SKILL.md` with the key rules first | Not run on a NAS |
| **1.0.6** | Redesign: **one person per request**, a short card saved in `Informes`, then a company report from the saved cards | A whole line in one conversation was too much for the local model |
| **1.0.7** | Fixes to the card: plates shown, wrong totals, the shared threat phrase omitted | — |
| **1.0.8** | The delivered version, installed and run on the real NAS on 11 and 12 December 2026 ([results](../NUMBERS.md)) | See the [1.0.9 proposal](20-roadmap-1.0.9-proposal.md) |

## Why each rule exists

<img src="assets/explainers/01-seal-before-read.gif" alt="Animation: each file gets its SHA-256 before it is read" width="100%">

<sub>Figure 1. <b>Seal before reading.</b> Every file, videos included, gets its SHA-256 from the NAS checksum tool before any expert opens it. <b>Why:</b> a fingerprint taken after reading cannot show that nothing changed in between. Without the tool, the model wrote fingerprints that looked right and were not. <b>On the NAS:</b> 48 of 48 correct.</sub>

<img src="assets/explainers/02-one-file-at-a-time.gif" alt="Animation: each file routed to its NAS expert, one at a time" width="100%">

<sub>Figure 2. <b>One file per request, each to its expert.</b> Voice notes go to the knowledge expert (transcription in a stated language), screenshots and photos to the photo expert (OCR and description), chats and PDFs to the document expert. Videos are not read: their fingerprint is the evidence. <b>Why:</b> with many files at once the local model invented content; without the full path it asked the user to pick a file.</sub>

<img src="assets/explainers/05-escalation-ladder.gif" alt="Animation: the four levels of the escalation ladder" width="100%">

<sub>Figure 3. <b>One threat level per person, the highest one cited.</b> <b>Why:</b> threats in Lima tend to escalate from a demand, to showing what they know (route, family, home), to explicit threats, to acts. A cited level is something a manager can act on; a prediction is not something this tool makes.</sub>

| Rule | Purpose |
|---|---|
| Call people Member A, B, C… and never write a name, a school or a plate | Folders often carry real names; a report must never help someone find a family |
| Paid money only from readable payment captures | A demand is not a payment; a mention is not proof |
| Copy threat phrases word for word, in the original language | Exact phrases can be matched across people; paraphrases cannot |
| Matches graded strong, medium, weak | Accounts and identical files are hard to replace; phones are disposable within hours |
| Matches written as facts, never as conclusions | Several groups can use one borrowed account; “same gang” would be easy to say and easy to get wrong |
| Never move, edit, rename or delete an original | An altered original loses its value as evidence |
| Write only after the NAS approval | A person stays in control of what is kept |
| Never advise paying, negotiating or confronting; in immediate danger, call the police first | The tool organises evidence; it does not give safety advice it cannot stand behind |
| Write “uncertain” and list gaps | A report that admits its holes can be trusted further |
