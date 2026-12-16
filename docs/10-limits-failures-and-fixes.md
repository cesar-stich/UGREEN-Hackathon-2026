<p align="center"><a href="README.md">Guide</a> · <a href="09-promised-vs-delivered.md">Promised vs delivered</a> · <b>Limits, failures and fixes</b> · <a href="11-safety-privacy-and-misuse.md">Safety</a> · <a href="12-install-test-remove.md">Install</a></p>

# Limits, failures and fixes

A tool that handles evidence has to be trusted, and trust starts with saying what it cannot do yet. This page lists what went wrong on the real NAS, why, and what the next version should change.

## What failed on 12 December 2026

| # | What happened | Why it matters | Fix for the next version |
|---|---|---|---|
| 1 | **The company report could not be saved as a file.** The trace shows the assistant’s order to the saving expert **cut off right after its colon** (*“Save this text as a note named company-report-line47 in the reports folder. The folder and the whole card text are:”*), so the text never arrived. The order also said “reports folder”, not the `Informes` path we had given. Later attempts put the Skill’s catalogue text in the approval dialog instead of the report. We denied all three. A Word copy then opened a file picker twice. The six driver cards (about 1,800 to 3,000 characters) saved without trouble; the report is longer and has tables and quotation marks | The report was complete on screen but the owner would have to copy it out by hand. The approval dialog **caught the bad writes**: nothing wrong was saved | Make the saving step self-contained: write the destination `/volume1/Extorsion/Informes` literally; send the text in parts under about 3,000 characters; check that the expert echoes the text back before approving |
| 2 | **An inaudible voice note was counted as read, with no gap** in one card (fare collector E) | A reader would think the audio was understood and had nothing in it | Treat an empty or low-confidence transcription as a gap: “audio present, content not understood” |
| 3 | **The identical video of B and C was not reported**, although both cards printed the same fingerprint | It was the strongest proof that two victims received the same file | Compare every fingerprint across cards, whatever the file type, before writing matches |
| 4 | The alias *los de la Curva* was attached to **A and B instead of A and D** | A wrong link is worse than a missing one | Require a file citation for every medium match |
| 5 | **C’s level was 3, not 4.** His card read his own memo about the shot minibus but did not use it, or the photos of the bus, to set the level | Under-reports the seriousness of one person’s case | Require the level to cite the file that sets it, and list every file that supports a higher level |
| 6 | Cards for B and E printed a **child’s first name** (and B’s card the school). Pseudonyms were applied in the company report, not in the cards | Privacy | Apply pseudonyms in the card itself; take the letter from the folder name |
| 7 | Cards sometimes printed plates, listed non-aliases (an account holder’s initials, “Co-workers”) and non-places (an app, a bank); one citation named a file that does not exist; the office card was titled “Member X” | Traceability | Check each alias and place against the file that carries it; copy file names exactly |
| 8 | The company report did not say that an account signed by **two aliases** may belong to a third party, and omitted the second alias | A reader could take the shared account for proof of one group | Always add the shared-account caution; list every alias that signs the account |
| 9 | Some files could not be read (“file path issues”, one OCR failure) and twice the assistant asked us to pick a file it already had the path to | Lower coverage on some cases | Pass the full path in every expert call; retry once, then list the file as a gap |
| 10 | **Slow:** about half an hour per person in the two runs whose start and end are visible in the session screenshots (G: 15:10 to 15:39; D: 16:30 to 16:58); the other runs were not timed and 15 to 17 minutes for the company report | Fine for a case file, not for a live emergency | Keep one file per request, which is what makes it reliable |

Earlier in the day two cards were saved with the wrong content. When we then asked for a company report from those damaged cards, the assistant **did not invent links**: it said the cards were not valid and that no matches could be identified from a single valid card.

## What was not tested

* **Spanish transcription**: the NAS transcriber lists Chinese, English, German and Japanese. The case was regenerated in English for the test ([the exact build](../datos-prueba/nas-day-english/README.md)).
* **Video analysis**: not done; videos are sealed with a fingerprint only.
* **Update mode, indicator export, comparison with another company, integrity re-check, sealed copies of the originals, tags, Photos album, Word copy, camera events.**
* **Permission separation** between a member and the administrator: one account was used.
* **A real company**: all data is synthetic, on purpose.

## What the Skill cannot capture, by nature

* **Calls**, “view once” messages, and anything a person never backed up or deleted before the backup.
* **Who is behind a number or an account.** Accounts can be borrowed (mule accounts) and numbers can be spoofed or discarded in hours, so a match suggests a link and never proves one.
* **Intent and truth of a message.** The Skill records what a message says, not whether it is true.

## What it will never be

* **Not a replacement for the police or a lawyer.** It has no legal value on its own. A person decides whether to report and what to include.
* **Not a way to find, confront or punish anyone.** It never contacts anyone and never gives instructions to pay or to act.

## Next steps (not promises)

1. Fix the saving step so a long company report saves reliably.
2. Compare fingerprints of all files across cards, videos included.
3. Treat an empty or low-confidence transcription as a gap.
4. Pseudonyms inside every card.
5. Test with two real accounts (administrator and member) to prove the permission split.
6. A pilot with a real company, with consent and legal guidance, once the above is solid.

<p align="right"><a href="11-safety-privacy-and-misuse.md">Next: safety, privacy and misuse →</a></p>

> **See also:** [The saved cards](15-the-saved-cards.md) checks the real saved files against the evidence and the answer sheet, and lists the seven changes we would make first.
