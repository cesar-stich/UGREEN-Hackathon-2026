<p align="center"><a href="README.md">Guide</a> · <a href="13-credits-and-licenses.md">Credits</a> · <b>FAQ and glossary</b></p>

# Questions people ask, and a glossary

## Questions

**Does it find the criminals?**
No. It never investigates or accuses. It puts a person’s evidence in order, seals it, and shows what several people share. What to do next is a person’s decision.

**Is a match proof that the same people did it?**
No. A match is a shared fact: the same account, the same file, the same alias. An account can be borrowed (a “mule” account) and a file can be forwarded through a group chat. The report says so, and it is forbidden to write “same gang”.

**Does it work in court?**
It has no legal value on its own. It is meant to help someone arrive at a complaint with an orderly, checkable file. A lawyer or the authorities decide what is admissible.

**Where do the files go?**
Nowhere. They stay in the company’s own folders on its NAS. The Skill has no network call, and the NAS’s own experts read the files.

**Why can’t it just write the report to a file on its own?**
By design the NAS asks the person to approve every write, and the person can deny. In the real-NAS test the company report could not be saved because of a fault in the saving step (see [limits](10-limits-failures-and-fixes.md)); the driver cards were saved.

**Did you test it on real victims’ data?**
No, on purpose. All data is synthetic. A pilot would need consent and legal guidance.

**Does it understand Spanish voice notes?**
The NAS we tested had no Spanish in its transcriber, so we ran the test with English voice notes. The Skill itself asks for a stated language, and Spanish would depend on the NAS offering it.

**Does it read videos?**
No. A video is sealed with a fingerprint, and the fingerprint is its evidence. In the test this meant the same video received by two drivers was **not** reported.

**How long does it take?**
About half an hour per person in the two runs whose start and end are visible in the session screenshots (G: 15:10 to 15:39; D: 16:30 to 16:58); the other runs were not timed and 15 to 17 minutes for the company report, because it reads one file at a time.

**What if a driver deletes his chats?**
Backups copy the files to the NAS **before** the phone is cleaned, if backup was on. What was never backed up or was deleted before the backup cannot be recovered by the Skill.

**What about a person who is in danger right now?**
Contact the police first (see [safety](11-safety-privacy-and-misuse.md)).

**Which version should I look at?**
`extorsion-case` 1.0.8 in [`release/`](../release/) is the delivered and tested version. The folder `extortion-case-hub/` is the fuller design.

## Glossary

| Term | Meaning |
|---|---|
| ***Cupo*** | Protection money: a forced, usually daily payment demanded from transport workers |
| ***Cobrador*** | The fare collector on a bus |
| ***Paradero*** | A stop on a route |
| ***Combi*, *cúster*** | A small passenger van and a minibus (Toyota Coaster type) used in urban transport |
| ***Dipincri*** | A criminal-investigation unit of the Peruvian National Police (local divisions; the national directorate is *Dirincri*) |
| ***Mula* (mule) account** | A bank account lent or rented to receive extortion payments; the holder may be innocent or a middleman |
| **Card** (driver card) | The short report the Skill writes for one person, stored in `Informes` |
| **Company report** | The report that joins the cards and cross-checks them |
| **SHA-256 (fingerprint)** | A number computed from a file’s content: the same file always gives the same number, and any change gives a different one |
| **Strong, medium, weak match** | The strength of a shared fact (see [what the people share](08-what-people-share.md)) |
| **Escalation level** | 1 demand, 2 personal pressure, 3 explicit threat, 4 physical act |
| **Pseudonym** | “Member A”, “Member B”: how people appear in the company report |
| **Gap** | Something the Skill could not read or find, listed instead of guessed |
| **Skill** | A text package that tells the NAS’s assistant how to do a job; it contains no code |
| **Uliya** | The name of the UGREEN NAS assistant (Smart Task Agent) |
| **Expert** | A specialised helper inside the assistant: file manager, photo recognition, audio transcription, document reading |
| **Approval gate** | The NAS dialog that asks a person to allow or deny each write |
| **Synthetic** | Invented on purpose: all data in this repository |
