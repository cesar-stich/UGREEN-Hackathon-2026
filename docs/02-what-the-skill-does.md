<p align="center"><a href="README.md">Guide</a> · <a href="01-the-problem.md">The problem</a> · <b>What the Skill does</b> · <a href="03-the-simulated-case.md">The case</a> · <a href="05-how-it-uses-the-nas.md">NAS features</a></p>

# What the Skill does, and what it never does

## Two names, one idea

| Name | Where it lives | What it is |
|---|---|---|
| **`extorsion-case`, version 1.0.8** | SkillHub; the package is in [`release/`](../release/) | **The delivered Skill.** A text-only package (one `SKILL.md` and seven reference files) written for what the NAS tested well. It is the version that was installed on the real UGREEN NAS and exercised there. |
| **Extortion Case Hub v2 design** | [`extortion-case-hub/`](../design-v2/extortion-case-hub/) (several release candidates are zipped in the repository root) | The **full design**: six modes and twelve steps, including an indicator file, a cross-company comparison, a sealed copy of the originals and a later integrity check. It is documented and statically verified, but **only the parts that 1.0.8 contains were tested on the real NAS.** |

Both do the same job. 1.0.8 is the reduced, NAS-adapted version that the real-NAS tests shaped (see [limits, failures and fixes](10-limits-failures-and-fixes.md) and the version history at the end of this page).

## The job in one picture

```mermaid
flowchart LR
    P["Each person's evidence<br/>voice notes · screenshots · chats<br/>photos · payment receipts"] -->|"backed up to their<br/>own folder on the NAS"| F["Shared folder Extorsion/<br/>one sub-folder per person"]
    F --> S{{"Ask the NAS assistant<br/>'Use the skill extorsion-case…'"}}
    S --> D["① Driver report<br/>one person at a time"]
    D -->|"approved by a person"| C["Driver card saved in<br/>Extorsion/Informes"]
    C --> R["② Company report<br/>reads every card and crosses them"]
    R --> O["Matches with strength<br/>escalation level per person<br/>total paid · gaps · what to give the police"]
    classDef b fill:#eef4ff,stroke:#1f6fd1,color:#111
    class P,F,S,D,C,R,O b
```

### ① Driver report: one person, one card

For one person’s folder the Skill, working through the NAS’s own assistants, does this, in order:

1. **Lists** every file in the folder, with its full path.
2. **Seals** every file with a **SHA-256 fingerprint**, computed by the NAS’s checksum tool, one call per file (videos included).
3. **Reads one file at a time**: screenshots with the photo expert (OCR), other pictures by visual analysis, audio with the transcriber, chats and PDFs with the document expert. **Videos are not read**; their fingerprint is their evidence.
4. **Writes a driver card**: the escalation level (1 to 4), what was paid (declared amounts are kept apart from amounts proven by a readable receipt), the accounts, phone numbers, aliases and demand pattern the extortionists used, the repeated threat phrases, the places, an evidence table tying every statement to a file and its fingerprint, and the gaps.
5. **Offers to save the card** in `Extorsion/Informes`. The NAS asks for approval before anything is written.

### ② Company report: the cross-check nobody else does

When several cards exist, the Skill lists the `card-member*` files, keeps the **newest card per person**, reads them and compares them with explicit rules:

| Strength | Rule | Example in the test case |
|---|---|---|
| **Strong** | The **same file** (identical SHA-256) or the **same account** number, digit by digit | One payment account appears for three victims |
| **Medium** | The same alias, the same demand pattern, or the same phrase of **six or more words** | The alias “Los Malditos del Puente” in two folders |
| **Weak** | The same phone number only | A number seen in a driver’s chat and a collector’s screenshot |

It then adds the places with the number of events, the total paid, the gaps, and a section of **facts that could matter to the police**. A match is never described as “the same gang”: it is a shared fact, and the report adds cautions such as “this account may belong to a third party”.

### The escalation ladder

<img src="assets/diagrams/escalation-ladder.svg" alt="Four steps: 1 demand, 2 personal pressure, 3 explicit threat, 4 physical act" width="100%">

The level is read from the evidence, not guessed: a photo of the person’s street is pressure, a death threat is level 3, a burned or shot vehicle or a note left in person is level 4.

## What it never does

* It **never investigates, accuses, contacts anyone or pays**. It writes a report, and a person decides what to do with it.
* It **never writes a person’s name, a school or a bus plate** in a company report: people are “Member A, B, C…”, the office is another member, and the plates are masked.
* It **never says “the same gang”** or “confirmed link”: a match is a shared fact, not proof of who did it.
* It **never invents**: if a file cannot be read, it is listed under “gaps”. (In the real-NAS run it counted an inaudible audio as read without listing a gap; see [the saved cards](15-the-saved-cards.md).)
* It **never writes anything without approval**: the NAS shows an approval dialog and the person may deny it.
* It **never sends files, transcripts or indicators outside the NAS**, and it never asks for a password.
* It **never calls the security-camera expert** when the person says there are no cameras.
* It **never gives legal advice**: if someone is in immediate danger, it first says to contact the police.

## Who sees what

| Who | Sees |
|---|---|
| A **member** with access to only their own folder | Only their own card, even if they ask for the company report; other folders appear as “not accessible” and no cross-matches are possible |
| The **administrator** or company owner | All cards and the company report |

This split follows the NAS’s own folder permissions. It is part of the design; the real-NAS test used a single account, so the **separation itself was not tested** (see [NAS features](05-how-it-uses-the-nas.md)).

## Version history

| Stage | What happened |
|---|---|
| Round 1 | Proposal, a Skill package that passed the official verifier, an animated concept video and a project page |
| Round 2 | The full v2 design, a **synthetic** test case of 53 files (“Línea 47”) with its generator, a local quality check and an answer sheet |
| SkillHub 1.0.2 | Published, but it did not install on the NAS (error 10604, “skill name does not match”) |
| 1.0.3 | The name was fixed and it installed. First tests: it tried to delegate to itself, invented data with many files and showed real names |
| What the NAS taught us | With 17 audios at once the model invented; without the checksum tool it invented fingerprints; complete paths are needed; OCR read “o” instead of “0” in account numbers; the NAS transcriber has no Spanish; a model gets lost with many files in one conversation |
| 1.0.4 and 1.0.5 | A shorter `SKILL.md` with the key rules first. Not tested |
| 1.0.6 | A redesign: **one person per request**, a short **card** saved in `Informes`, then a final company request that joins the cards |
| 1.0.7 | Fixed three card faults: plates were shown, the total paid was added wrongly, and the repeated threat phrase was missing |
| **1.0.8** | **The delivered version**, installed and tested on the real NAS on 11 and 12 December 2026 |

<p align="right"><a href="03-the-simulated-case.md">Next: the simulated case →</a></p>
