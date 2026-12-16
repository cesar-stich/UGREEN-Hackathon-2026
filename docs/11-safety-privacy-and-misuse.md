<p align="center"><a href="README.md">Guide</a> · <a href="10-limits-failures-and-fixes.md">Limits</a> · <b>Safety, privacy and misuse</b> · <a href="12-install-test-remove.md">Install</a> · <a href="13-credits-and-licenses.md">Credits</a></p>

# Safety, privacy and misuse

This Skill handles the most sensitive files a transport company can hold: threats against people and their families. This page says how the project limits harm, and where the limits are.

## 1. No real data, anywhere in this repository

* All people, companies, phone numbers (a fictional `947 000 xxx` range), bank accounts (`000-000000x-0-0x`), plates and criminal groups are **invented**.
* Every generated image is marked **SYNTHETIC TEST**.
* Photos of vehicles are public-licence images edited so that company names, routes, plates and vehicle brands are removed or blurred ([credits](13-credits-and-licenses.md)).
* The package contains **no credentials, no API keys and no real personal data**. The Skill never asks for a password.
* The test was run **only** on synthetic data, on purpose. A pilot with real victims would need consent and legal guidance first.

## 2. The report is only a report

| The Skill does | The Skill never does |
|---|---|
| Orders evidence, seals it with a fingerprint, cross-checks it, and writes a report | Investigate, accuse, contact anyone, confront, or pay |
| States matches as **shared facts** with their source files | Say “same gang”, “confirmed link” or name a suspect |
| Records deaths as **statements** in people’s own notes | Draw conclusions about who caused them |
| Says that, in immediate danger, one should contact the police first | Replace the police or a lawyer; it has no legal value on its own |

## 3. Privacy by design

* **Pseudonyms** in the company report: people are “Member A, B, C…”, never names, relatives’ names or schools. Plates are masked.
* **Everything stays on the company’s own NAS.** The Skill sends nothing outside, uses no external service and has no network call of its own. All reading (OCR, transcription, description) is done by the NAS’s own experts.
* **Least privilege.** A member only opens their own folder and gets only their own card. The administrator sees the whole. (This split is a NAS permission feature; it was **not tested** with two accounts.)
* **Writes only into one place, only after approval.** The NAS asks every time; the person can deny. In the real-NAS test, denying produced no write.
* **Originals are never changed.** The Skill works on copies and fingerprints.

**Where it fell short:** two driver cards printed a child’s first name (one also a school), and some cards printed plates. Pseudonyms were applied in the company report, not yet inside the cards. This is listed as a fix in [limits](10-limits-failures-and-fixes.md).

## 4. Misuse: what could go wrong, and what limits it

| Risk | Why it is a risk | What limits it |
|---|---|---|
| **A wrong link taken as proof** (a borrowed account, a forwarded file) | Someone could be wrongly accused | Matches are labelled strong, medium or weak; “same gang” is forbidden; cautions about third-party accounts and group chats are required (the real-NAS run missed some of these, and the report says so) |
| **Use to profile or target people** | A tool that cross-references people can be pointed the wrong way | It only works on files a company already holds in its own folders, writes pseudonyms, never contacts anyone, and has no access to anything outside the NAS |
| **Leaking the case** | The folder holds threats and identities | Stays on the NAS; writes need approval; no external calls. The company must secure its NAS (below) |
| **Retaliation** if a criminal sees the report | Real danger for victims | The Skill gives no instructions to confront or pay; a person decides what to hand to the police |
| **Tampering with evidence** | The value of a report depends on trust | Originals are fingerprinted and never changed; an integrity re-check is in the design (not tested on the real NAS) |
| **Model mistakes** | A model can invent or misread | One file per request, a tool-computed fingerprint, a card that ties every claim to a file, an explicit “gaps” section, and a human who reads before approving. It still made mistakes (see [limits](10-limits-failures-and-fixes.md)) |

## 5. What a company should do on its own NAS

These are general practices, not features of the Skill:

* Use a strong, unique password for every NAS account, and turn on two-step verification if the NAS offers it.
* Give each person an account that can open only their own folder; give the administrator role to few people.
* Do not share the case folder through public links.
* Keep the NAS updated and do not expose it directly to the internet.
* Keep a separate backup of the case folder.

## 6. If someone is in danger

Contact the police first. In Peru the National Police emergency line is **105**, and the Ministry of the Interior publishes an extortion hotline, **Central 111**. Check the official page for current numbers and procedures ([El Peruano](https://elperuano.pe/noticia/310599-a-que-numero-llamar-en-una-emergencia-conoce-las-lineas-gratuitas-del-mininter-para-fin-de-ano), [gob.pe](https://www.gob.pe/institucion/mininter/campa%C3%B1as/98274-central-111-contra-extorsiones)). This repository gives general information and **no legal advice**.

<p align="right"><a href="12-install-test-remove.md">Next: install, test, remove →</a></p>
