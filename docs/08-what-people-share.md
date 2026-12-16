<p align="center"><a href="README.md">Guide</a> · <a href="07-results-expected-vs-obtained.md">Results</a> · <b>What the people share</b> · <a href="09-promised-vs-delivered.md">Promised vs delivered</a> · <a href="11-safety-privacy-and-misuse.md">Safety</a></p>

# What the people in the case share, and what the Skill saw

This is the heart of the project: **similarities between people that no single person can see**. Each match is a **shared fact**. It is never proof that the same people did it.

## The five kinds of shared fact, from strongest to weakest

| Kind | Strength | Why it is that strong |
|---|---|---|
| **Same file** (an identical photo, video or audio: the same SHA-256) | Strong | Two folders hold byte-for-byte the same file, so it is very unlikely to be a coincidence. It can still have been **forwarded** through a group chat, so it does not prove a single sender |
| **Same account** (digit by digit) | Strong | Money from different victims went to the same account. It may belong to a third party (a “mule”), so it points to a payment route, not to a person |
| **Same alias**, **same demand pattern**, **same phrase of six or more words** | Medium | Names and phrases can be copied or imitated, so they need to appear together to count for much |
| **Same phone number** | Weak | Numbers are cheap, change often and can be spoofed. They are reported, but never as a link on their own |
| **Look-alikes** (one digit off, a five-word phrase, the same district) | **Not a match** | Listed so that nobody mistakes them |

## Expected

<img src="assets/diagrams/network-expected.svg" alt="Network diagram of what is planted: which people share which items, with strength colours" width="100%">

## What the Skill reported on the NAS

<img src="assets/diagrams/network-found.svg" alt="Network diagram of what the Skill reported: green ticks for items found, a red cross for the missed video, an amber mark for the alias attached to the wrong people" width="100%">

<img src="assets/diagrams/matches-expected-vs-found.png" alt="Bars comparing planted and found matches: strong 4 vs 3, medium 4 vs 3, weak 1 vs 1, false strong links 0 vs 0" width="100%">

## Pair by pair

Each row is a pair of people and what they share. “Found” is what the company report said.

| People | What they share | Strength | Found? | Note |
|---|---|---|---|---|
| **A and B** | Account `000-0000001-0-01` | Strong | ✅ | Both paid S/ 140 to it |
| **A and B** | Alias *Los Malditos del Puente* | Medium | ✅ | On A’s roster and a voice note; in B’s chat and the handwritten note |
| **A and B** | The 8-word phrase “págame la cuota del día, o te matamos” | Medium | ✅ | In A’s screenshot and B’s chat |
| **A and B** | Demand S/ 20 a day and S/ 140 on Mondays | Medium | ✅ | |
| **A and C** | The same voice note | Strong | ✅ | It came through the drivers’ group chat; the report did not state that caution |
| **A and D** | Alias *los de la Curva* / *el Tío* | Medium | ❌ | **Attached to A and B instead of A and D.** (In the answer sheet, A only *mentions* the alias in his own declaration; D received it.) |
| **A and the office** | Account `000-0000001-0-01` | Strong | ✅ | Under a **different** alias (*Tiburones del Cono*): the report named no second alias and wrote no third-party warning |
| **B and the office** | Account `000-0000001-0-01` | Strong | ✅ | Same |
| **B and C** | The same photo of the burning bus | Strong | ✅ | `fb98951c…` |
| **B and C** | The same video of the burning bus | Strong | ❌ | **Missed:** videos are fingerprinted but not read, so the identical fingerprint was never compared |
| **B and E** | Phone `947 000 223` | Weak | ✅ | Reported as weak |
| **D and E** | (nothing) | Trap | ✅ | “si no pagas ya sabes” has five words, so it was not linked |
| **A and E** | (nothing) | Trap | ⚠️ | “Comas” appears as a place with two members, not as a match. The answer sheet prefers “uncertain location” or omission |
| **C and the others** | (nothing, apart from the above) | Trap | ➖ | C’s one-digit-different account could not be tested because the screenshot was never read |

## What this changes for a person who reports

Without this cross-check, **each report would arrive alone**. With it, an investigator can see, in one page:

* **three victims paid the same account**, under two different names;
* **two victims received the same photo**, and the report adds that a file can travel through a group chat;
* **two victims quote the same eight-word sentence**;
* **a place on the route** (the stretch between the Mercado and the Puente) where several events cluster.

The Skill states these as facts, with the file and fingerprint that support each one, and leaves the conclusion to a person.

<p align="right"><a href="09-promised-vs-delivered.md">Next: promised vs delivered →</a></p>
