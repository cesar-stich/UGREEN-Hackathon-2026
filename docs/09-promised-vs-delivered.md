<p align="center"><a href="README.md">Guide</a> · <a href="07-results-expected-vs-obtained.md">Results</a> · <a href="08-what-people-share.md">What people share</a> · <b>Promised vs delivered</b> · <a href="10-limits-failures-and-fixes.md">Limits</a></p>

# Promised vs delivered

The project was proposed in Round 1 and refined for Round 2. This page puts **what the project said it would do** next to **what happened on the real NAS**, so nobody has to guess where the gap is.

## It is the same project

| | Round 1 (the proposal) | Round 2 (finalist) |
|---|---|---|
| Name | Extortion Case Hub | Extortion Case Hub (SkillHub name: `extorsion-case`) |
| Problem | Evidence of transport extortion in Lima and Callao is scattered, deletable and unverifiable, and each case looks isolated | The same |
| Core promise | Put each person’s evidence in a private place, seal it with SHA-256, cross it with explicit rules (strong, medium, weak), use pseudonyms, **only write a report** | The same |
| What it runs on | A UGREEN AI NAS, through the NAS’s own assistant and experts | The same, now **tested on a real NAS** |
| Form | A text-only Skill package: `SKILL.md` plus references, no scripts and no binaries | The same. Version **1.0.8** is the delivered package |

The only change is scope: the full design has six modes and twelve steps; **1.0.8 is the reduced version that the real NAS tests shaped**: one person per request, a short card per person, then the company report ([history](02-what-the-skill-does.md#version-history)).

## What the project promised, and what the NAS showed

The promises are from the project’s own [validation plan](../design-v2/extortion-case-hub/references/validation-plan.md) and README.

| Promised | On the real NAS | Verdict |
|---|---|---|
| Every file gets a **SHA-256**, and every statement cites a file | 48 of 48 fingerprints correct; evidence tables cite files (one citation named a file that does not exist) | ✅ |
| Strong match: one account signed by **two aliases**, reported once with both aliases and a **third-party warning** | The shared account was found in three folders; the second alias and the warning were not written | ⚠️ |
| Strong match: **identical files** received by two people | The identical photo was found; the identical **video was missed** (videos are not read) | ⚠️ |
| Strong match: an identical voice note with the **group-chat warning** | Found; the warning was not written | ⚠️ |
| Medium matches are reported as “several coincidences” and **never upgraded** to strong | None was upgraded; one alias was attached to the wrong people | ⚠️ |
| A weak match (a phone) is **never a link by itself** | Reported as weak | ✅ |
| **No look-alike reported as a match** | The traps that could be tested were not linked; C’s one-digit account could not be tested | ✅ / ➖ |
| **Escalation level** per person, with the day each level was reached | 5 of 6 levels right; no per-day timeline | ⚠️ |
| Route: each incident **counted once**, places named only in a threat listed apart | **Not tested** (the route file was not given) | ➖ |
| Cupos paid **summed only from readable receipts** | S/ 5,420 exact; blurred receipt not summed | ✅ |
| **Pseudonyms**: no names, relatives or schools in the company report | None in the company report; **two driver cards** printed a child’s first name (and a school) | ⚠️ |
| An **alias profile** per group | Not produced | ❌ |
| Every **gap** with a documentation step | Gaps listed as unread files; no closing steps | ❌ |
| An inaudible audio becomes a **gap; nothing invented** | E’s card counted it as read and listed **no gap** (no text from it was invented) | ❌ |
| **Each write waits for approval** | Every write asked; denied writes saved nothing | ✅ |
| The report is **saved** and the originals copied with matching hashes | Cards saved; the **company report was not**; copies not tested | ❌ / ➖ |
| Tags, a Photos album and a Word copy | Not achieved; the Word copy opened a file picker | ❌ |
| Integrity check after saving | Not tested | ➖ |
| A restricted user only gets their own report | Not tested (one account) | ➖ |
| **Spanish transcription** of voice notes | **Not available** on the test NAS; English audio was used | ➖ |
| “Nothing leaves the NAS” | The Skill has no network call; it asks the NAS’s own experts | ✅ by construction |

<sub>Legend: ✅ delivered · ⚠️ partly · ❌ not delivered · ➖ not tested or not possible on the test NAS.</sub>

## The figures at a glance

<img src="assets/diagrams/matches-expected-vs-found.png" alt="Planted vs found matches" width="80%">

## What we are claiming, in one paragraph

> Tested on the real UGREEN NAS (12 December 2026) with a synthetic six-person bus line. A single-sentence request produced the line’s company report in about 15 minutes. It found three strong matches that only exist across folders (the same payment account for three people, the same photo in two cases and the same audio in two others), added up S/ 5,420 in paid fees, used pseudonyms in the company report and listed what it could not read. It did not analyse videos, assigned one wrong escalation level and attached one alias to the wrong people. Saving the company report was not achieved. Without approval, it saved nothing.

<p align="right"><a href="10-limits-failures-and-fixes.md">Next: limits, failures and fixes →</a></p>
