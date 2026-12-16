<p align="center"><a href="README.md">Guide</a> · <a href="19-threat-model.md">Threat model</a> · <b>1.0.9 proposal</b> · <a href="21-pilot-plan.md">Pilot plan</a></p>

# What we would change next: a proposal for 1.0.9

> **This is a proposal, not a release.** None of these changes is in the delivered Skill (`extorsion-case` 1.0.8), and none was tested: the test NAS was reset after the testing window. Each change comes from a failure we saw on the real NAS.

| # | Failure seen on the NAS | Proposed change | How we would know it worked |
|:-:|---|---|---|
| 1 | **5 of 6 cards printed a name, a school or a plate** | Before offering to save, the Skill rereads its own card and lists, in a short “privacy check” line, every word that looks like a name, a school or a plate, replacing them with `[name]`, `[school]`, `[plate]`. The person sees that line next to the approval dialog | Six cards with zero names, schools or plates; the check line shown each time |
| 2 | **The company report was never saved** (0 of 5) | Save it in parts: first a short summary file, then one file per section, each a small write the NAS approves separately | The report saved as files in `Informes` on the first try |
| 3 | **The identical video of B and C was missed** | In the company report, compare **every** SHA-256 in every card, whatever the file type. “Not read” must never mean “not compared” | The video match listed as strong |
| 4 | **No third-party-account warning** | Every account match ends with a fixed sentence: the account may belong to a third party | The sentence present under every account match |
| 5 | **C's level was 3 although its card quotes shots at his bus** | After writing line 2, the Skill checks the quotes it cited against the level-4 list (shots, a note left in person, a burned vehicle, an injury) | C at level 4 |
| 6 | **An inaudible voice note counted as read** | A transcription that is empty, very short or marked low-confidence becomes a gap, not a read file | E's card lists the inaudible note under gaps |
| 7 | **An alias given to the wrong people** | List each alias with the member letters and files it came from, copied from the cards, instead of rewriting them | “los de la Curva” attached to A and D |
| 8 | **The card's own counts did not add up** (C: “8 read”) | Compute “read” as listed minus not read minus failed, and print the three numbers | Counts that add up in all six cards |
| 9 | **A file picker opened** although the path was known | Repeat the full `/volume1/…` path in every delegation, including retries | No file picker during a whole run |

## What we would test, and how

The same synthetic case, run three times end to end on a NAS, with the answer sheet kept off the NAS; then the same comparison as in [`NUMBERS.md`](../NUMBERS.md). Three runs instead of one, because the first run showed that the same request can give different results.

<p align="right"><a href="21-pilot-plan.md">Next: pilot plan →</a></p>
