<p align="center"><a href="README.md">Guide</a> · <a href="18-skeptical-review.md">Skeptical review</a> · <b>Threat model</b> · <a href="20-roadmap-1.0.9-proposal.md">1.0.9 proposal</a></p>

# Threat model: what could go wrong, and who it hurts

A tool that gathers extortion evidence can hurt people if it is misused or if it is wrong. This page lists the risks we considered, what the Skill does about each, what it **cannot** do, and what we saw on the real NAS.

| # | Risk | Who it hurts | What the Skill does | What it cannot do | Seen on the NAS |
|:-:|---|---|---|---|---|
| 1 | **An infiltrator in the company** reads the evidence. Press reports describe gang members working as drivers to learn routes | The workers who reported | Respects the NAS's folder permissions; a person can only obtain their own report. Company report uses letters, not names | Set or enforce permissions: the company does that in the NAS | Not tested: one account was used |
| 2 | **A leak of the report** (a printed copy, a forwarded file) | Workers and their families | No names, schools or plates in reports; nothing is sent anywhere by the Skill | Stop a person from sharing a file | ❌ 5 of 6 cards leaked a name, school or plate. The company report did not |
| 3 | **A false match accuses an innocent person**, e.g. the owner of a borrowed account | A third party | Matches are graded; wording is fixed (“appears in files of…”); never “same gang”, never a suspect | Know who really controls an account | ✅ No wrong strong match. ⚠️ One alias went to the wrong people; the third-party-account warning was missing |
| 4 | **A forwarded file** looks like separate threats to several people | Investigators' time; credibility | Rules say a file that may have arrived through a group chat does not prove separate threats | Know how a file reached a phone | ⚠️ The shared audio (A, C) is the group-chat voice note; the caution does not appear in our screenshots of the report |
| 5 | **The model invents content** (a transcript, a fingerprint) | Everyone relying on the report | Fingerprints only from the checksum tool; one file at a time; “uncertain” and gaps instead of filling | Guarantee a local model never errs | ✅ 48 of 48 fingerprints. ⚠️ An inaudible note counted as read |
| 6 | **An original is altered or lost** | The value of the evidence | Never moves, edits, renames or deletes an original; fingerprints before reading | Protect files from someone with admin rights | ✅ Originals untouched |
| 7 | **Writing the wrong thing** to the NAS | Data quality | Every write waits for the NAS approval dialog | Stop a person from approving the wrong content | ✅ Denied saves wrote nothing. ⚠️ Two earlier saves held the wrong content and were approved |
| 8 | **Someone uses it to profile people**, not to protect them | Anyone | Works only on files people chose to keep; never investigates, contacts anyone or names suspects | Judge intent | — |
| 9 | **Pressure to pay or to act** | The victim | Never advises paying, negotiating or confronting; in immediate danger, tells the person to call the police first | Keep a person safe | — |
| 10 | **Reporting puts the worker at risk** | The worker | The report is not a complaint and is sent nowhere; the person decides | Change how complaints are handled | — |

## Rules that apply to this repository

- Everything here is synthetic. No real victim's data was used, on the NAS or anywhere else.
- The answer sheet was never uploaded to the NAS or given to the assistant.
- Screenshots were checked for account IDs, e-mail addresses and the NAS user name before publishing.
- How to report a problem: [`SECURITY.md`](../SECURITY.md).

## The legal frame in Peru (context, not legal advice)

Personal data in Peru is protected by **Law 29733**, the Personal Data Protection Law, published in *El Peruano* on 3 July 2011. Its current regulation was approved by **Supreme Decree 016-2024-JUS**, published on 30 November 2024. A company that keeps workers' evidence on its own NAS would be handling personal and sensitive data, so a real deployment needs a lawyer's review and each worker's informed consent. That is part of the [pilot plan](21-pilot-plan.md). We are not lawyers.

<p align="right"><a href="20-roadmap-1.0.9-proposal.md">Next: the 1.0.9 proposal →</a></p>
