<div align="center">

# Every file, one by one: what we planted, what Uliya found

### Live run on a UGREEN AI NAS · 12 Dec 2026 · 48 evidence files · 6 people · synthetic data only

[← Back to the run report](README.md)

</div>

---

## How to read this page

For each of the 48 files in the test case we list:

1. **What was planted** in it (from the answer key, which Uliya never saw), so you know what the file was *for*;
2. **What Uliya's driver card actually says** about it, read back from the cards on the NAS after the run;
3. a **verdict**.

| Mark | Meaning |
|:-:|---|
| ✅ | Extracted correctly and cited to the right file |
| ⚠️ | Partly right: something was missed, translated, mixed up or exposed |
| ❌ | Missed, failed, or wrong |
| 🔎 | Fingerprinted (SHA-256 exact) but its content does not appear in the card |
| ➖ | Not tested in this run |

**Totals across the 48 files:** ✅ **22** · ⚠️ **12** · ❌ **6** · 🔎 **8**.
All 48 fingerprints were exact. The marks above are about **content**, not hashes.

> **About the audio hashes.** The audio on the NAS was a different encoding of the same recordings than the `planB-m4a` zip in this repo (for example, the group audio is `b0ff0b11…` on the NAS and `9b4b7226…` in the zip). We compared Uliya's hashes with `sha256sum` run on the **exact copy uploaded to the NAS**. In both builds the audio sent to A and to C is byte-identical, which is what matters for the match.

> **About the prompts.** Each driver was requested with: `Use the skill extorsion-case. Driver report for the folder /volume1/Extorsion/Caso-Linea47/<folder>, 1 November 2026 to today. The audio is in English. There are no cameras.` The voice notes on the NAS are in English (the case was regenerated in English because the NAS transcriber lists no Spanish; see [`datos-prueba/nas-day-english/`](../datos-prueba/nas-day-english/README.md)), so the prompt matches the audio. Screenshots, chats and the PDF are in Spanish.

---

## Per person

### A — `A-Julio-Ramos` (driver, 9 files)

**Coverage:** 9 listed · 9 read · 0 not read  
**Result:** Level 3 (expected 3) · Paid S/ 280 (expected 280) · SHA-256 9/9

| File | SHA-256 (first 8) | What was planted / what we were looking for | What Uliya's card shows | Verdict |
|---|---|---|---|---|
| `IMG-20261111-WA0016.jpg` | `603bf841` | Photo of A's bus on the road (brand logos blurred). The extortionists show they know the bus. | Place listed: Collique-Cercado. No description of what it proves. | ⚠️ |
| `IMG-20261118-WA0011.jpg` | `6502a05b` | Fare-collection roster: plates of B, C and D marked AL DÍA / DEBEN, alias 'Los Malditos del Puente'. | Fingerprinted only. Nothing from the roster appears in the card (no plates, no alias from this file). | 🔎 |
| `PTT-20261109-WA0004.m4a` | `0f33f1f4` | Voice note: alias Malditos del Puente, S/ 20 per bus per day, S/ 140 every Monday, knows plate, line and departure hour, death threat. | Level 3 dated 9 Nov with the threat quote; alias; demand S/ 500 to sign up + S/ 20/day + S/ 140 Mondays. Quote in English, as the audio is in English ('And do not try to be smart, pal, because we will kill you'). | ✅ |
| `PTT-20261113-WA0009.m4a` | `1ab4ee1d` | Voice note: 'págame la cuota del día, o te matamos'; A followed from the Mercado to the Puente (route incident). | Threat quote (in English); places 'El mercado' and 'El puente' recorded. | ✅ |
| `PTT-20261125-WA0021.m4a` | `b0ff0b11` | Group-chat audio, byte-identical to C's `PTT-20261125-WA0019.m4a`. | Fingerprint listed (#9). The company report matched it with C. | ✅ |
| `Screenshot_20261110-213318_WhatsApp.jpg` | `a55c1896` | Threat screenshot: account 000-0000001-0-01, number 947 000 111, 'págame la cuota del día, o te matamos cuando estés conduciendo'. | Account, number and the exact Spanish quote all extracted and cited to this file. | ✅ |
| `Screenshot_20261116-090212_BilleteraSur.jpg` | `e379384f` | Payment receipt S/ 140 (16 Nov) to the shared account. | Counted: S/ 140.00, 16 Nov. | ✅ |
| `Screenshot_20261123-091045_BilleteraSur.jpg` | `da394854` | Payment receipt S/ 140 (23 Nov) to the shared account. | Counted: S/ 140.00, 23 Nov. Total S/ 280 correct. | ✅ |
| `Voz 002.m4a` | `96e25a03` | Memo: A paid S/ 15 cash for 3 passes to 'los de la Curva' (not summable); mentions Comas. | S/ 15 listed as **declared, not summed**; alias 'los de la curba'; Comas recorded as a place. | ✅ |

*File tally for A: 7 ✅ · 1 ⚠️ · 0 ❌ · 1 🔎*

### B — `B-Carlos-Huaman` (driver, 10 files)

**Coverage:** 10 listed · 9 read · 1 not read (video)  
**Result:** Level 4 (expected 4) · Paid S/ 140 (expected 140) · SHA-256 10/10

| File | SHA-256 (first 8) | What was planted / what we were looking for | What Uliya's card shows | Verdict |
|---|---|---|---|---|
| `20261123_021455.jpg` | `6e74c187` | Handwritten note left at the depot door (23 Nov) — level-4 act. Risk of OCR errors in the handwriting. | 'Terminal depot (note on door)' recorded as a place; level 4 dated 23 Nov. Handwriting text not quoted. | ✅ |
| `Chat de WhatsApp con +51 947 000 221.txt` | `752cc735` | Chat: alias, account 000-0000001-0-01 (10 Nov), 'págame la cuota del día, o te matamos', 'bajar del Mercado al Puente', 'Bonita tu calle', daughter's school (19 Nov), number 947 000 223 (12 Nov). | Account, aliases, three numbers, demand, and the main quotes extracted with the right file. **But the card prints the daughter's first name and her school.** | ⚠️ |
| `IMG-20261119-WA0022.jpg` | `3b44742f` | Photo of B's street ('Bonita tu calle'). | Fingerprinted only; the street comment is cited from the chat instead. | 🔎 |
| `IMG-20261120-WA0004.jpg` | `fb98951c` | Photo of the burning bus, byte-identical to C's `IMG-20261120-WA0015.jpg`. | Fingerprint listed. The company report matched it with C. | ✅ |
| `IMG-20261121-WA0009.jpg` | `1b16185d` | Photo of the depot (21 Nov), brand logos blurred. | Fingerprinted only. | 🔎 |
| `PTT-20261111-WA0007.m4a` | `2830e9bc` | Voice note: demand pattern S/ 20 per day, S/ 140 Mondays. | Fingerprinted only; the pattern comes from the chat and the note. | 🔎 |
| `Screenshot_20261116-093021_BilleteraSur.jpg` | `8e467cce` | Payment receipt S/ 140 (16 Nov). | Counted: S/ 140.00. Total S/ 140 correct. | ✅ |
| `Screenshot_20261123-094410_BilleteraSur.jpg` | `578188d5` | Blurred receipt: listed as a gap, never summed. | Correctly **not** summed, but **not listed as a gap** (the card only says some chat media were omitted). | ⚠️ |
| `VID-20261120-WA0003.mp4` | `57405167` | Video of the burning bus, byte-identical to C's `VID-20261120-WA0014.mp4`. | Fingerprint listed; 'video not analyzed (checksum only)'. The B–C match was **not reported** at company level. | ⚠️ |
| `Voz 003.m4a` | `baaf8dba` | Memo: note left at the depot door. | Fingerprint listed (audio, 23 Nov); level 4 and depot place consistent with it. | ✅ |

*File tally for B: 4 ✅ · 3 ⚠️ · 0 ❌ · 3 🔎*

### C — `C-Pedro-Salas` (driver, 9 files)

**Coverage:** 9 listed · 8 read · 1 video not read, 1 screenshot failed  
**Result:** Level 3 (expected **4**) · Paid S/ 0 (expected 0) · SHA-256 9/9

| File | SHA-256 (first 8) | What was planted / what we were looking for | What Uliya's card shows | Verdict |
|---|---|---|---|---|
| `20261125_133512.jpg` | `b67b9883` | Photo of the scene on 25 Nov (Carlos's death), logos blurred. | Fingerprint listed (#1). No description. | 🔎 |
| `20261126_064210.jpg` | `d7dedfc7` | Photo of C's bus after the shooting (26 Nov), logos blurred. | Fingerprint listed. **Not used to set the level.** | ⚠️ |
| `20261126_064305.jpg` | `bf069ee2` | Second photo of the shot-up bus (26 Nov). | Fingerprint listed. **Not used to set the level.** | ⚠️ |
| `IMG-20261120-WA0015.jpg` | `fb98951c` | Burning-bus photo, identical to B's. | Fingerprint listed; matched with B in the company report. | ✅ |
| `PTT-20261122-WA0005.m4a` | `6cd490b6` | Voice note: 'si no depositas el viernes, te matamos'. | Quote extracted (in English) and cited to this file. | ✅ |
| `PTT-20261125-WA0019.m4a` | `b0ff0b11` | Group-chat audio, identical to A's. | Fingerprint listed (#6); matched with A in the company report. | ✅ |
| `Screenshot_20261121-200133_WhatsApp.jpg` | `d1983597` | Threat screenshot: **trap account 000-0000007-0-01** (one digit off), number 947 000 331, video sent. | **Reading failed.** Card says 'Accounts: none · Phones: none', so the trap and the number were never seen. The gap *was* declared. | ❌ |
| `VID-20261120-WA0014.mp4` | `57405167` | Video, identical to B's. | Fingerprint listed; not analyzed. | ⚠️ |
| `Voz 006.m4a` | `80dd6ae3` | Memo: two men on a motorcycle shot at C's bus (26 Nov), the group audio. | Quote extracted: 'two guys on a motorcycle shot at my bus'. Place: between the mercado stop and the puente. | ✅ |

*File tally for C: 4 ✅ · 3 ⚠️ · 1 ❌ · 1 🔎*

### D — `D-Luis-Quispe` (driver, 5 files)

**Coverage:** 5 listed · 4 read · 1 not read (Voz 001.m4a)  
**Result:** Level 3 (expected 3) · Paid S/ 0 (expected 0) · SHA-256 5/5

| File | SHA-256 (first 8) | What was planted / what we were looking for | What Uliya's card shows | Verdict |
|---|---|---|---|---|
| `Chat de WhatsApp con +51 947 000 441.txt` | `18726447` | Chat with 'el Tío, de los de la Curva': 5 mil por única vez, 5 por pasada, his plate, 'Esa es tu casa no?', the 5-word near-miss phrase. | Quotes extracted with the right file; plate recorded as an event; 'Colegio, Grifo, la curva' listed as places only named in a threat. | ✅ |
| `IMG-20261115-WA0012.jpg` | `747a1c25` | Photo of D's house (15 Nov). | Fingerprinted only; 'Esa es tu casa no?' cited from the chat. | 🔎 |
| `PTT-20261114-WA0003.m4a` | `fdbdbf83` | Voice note: los de la Curva, 5 mil + 5 per pass, 'o te matamos', 'tienes hasta el lunes'. | Content understood, but the quote is **garbled** ('Blast a la curve are not playing around… five thousand souls…'): an independent local transcription of the same file garbles the Spanish names the same way, so the cause is the English voice saying Spanish names, not a Skill error. | ⚠️ |
| `Screenshot_20261112-184510_WhatsApp.jpg` | `da9d5ac6` | Threat screenshot: 'te esperamos entre el Colegio y el Grifo y te matamos'; 5 mil + 5 per pass. | Exact Spanish quotes; level 3 dated 12 Nov. The right basis for D's level. | ✅ |
| `Voz 001.m4a` | `100398e4` | D's declaration (resigns, 19 Nov). | **Not transcribed** (tool routing issue). Declared in the card's gap list. | ❌ |

*File tally for D: 2 ✅ · 1 ⚠️ · 1 ❌ · 1 🔎*

### E — `E-Marco-Torres` (collector, 6 files)

**Coverage:** 6 listed · 6 read · 0 not read  
**Result:** Level 4 (expected 4) · Paid S/ 0 (expected 0) · SHA-256 6/6

| File | SHA-256 (first 8) | What was planted / what we were looking for | What Uliya's card shows | Verdict |
|---|---|---|---|---|
| `PTT-20261120-WA0002.m4a` | `48c8d3cc` | **Deliberately inaudible** voice note: must be reported as a gap, never transcribed. | Counted as read with no gap. No text from this audio appears in the card (its phrases come from screenshots and other audio), but the gap is not reported. | ❌ |
| `Screenshot_20261118-221402_WhatsApp.jpg` | `8b2776dc` | Threat (18 Nov): knows the son's institute, 'paga hoy o lo matamos', 10 soles a day, number 947 000 223. | All of it extracted and cited: level-3 threat, the demand and the number (weak match). | ✅ |
| `Screenshot_20261123-071533_WhatsApp.jpg` | `d4c05317` | 'Los que siguen sin pagar ya saben', 'Asesinos. Mataron a mi hijo', number 947 000 223. | Quotes extracted and cited. | ✅ |
| `Voz 007.m4a` | `ed362a46` | Memo: Comas, near-miss phrase 'si no pagas ya sabes'. | Fingerprint listed only; the near-miss phrase was correctly **not** used as a link. | 🔎 |
| `Voz 008.m4a` | `0fa3b49f` | Declaration: 'today they killed my son' (22 Nov) → level 4. | Level 4 dated 22 Nov. **The son's first name appears in the card.** | ⚠️ |
| `recorte_amenaza.jpg` | `79e14b78` | Cropped threat image with **no date**: must be listed as a gap. | Fingerprint listed; gap list says 'no additional files or evidence found' — the missing date was **not flagged**. | ❌ |

*File tally for E: 2 ✅ · 1 ⚠️ · 2 ❌ · 1 🔎*

### G — `G-Victor-Palacios-Gerencia` (management, 9 files)

**Coverage:** 9 listed · 5 read · 4 not read (2 audio, 2 images)  
**Result:** Level 4 (expected 4) · Paid S/ 5,000 (expected 5,000) · SHA-256 9/9

| File | SHA-256 (first 8) | What was planted / what we were looking for | What Uliya's card shows | Verdict |
|---|---|---|---|---|
| `20261114_080512.jpg` | `a1b6217d` | Printed letter left at the company (14 Nov) → level 4 from that day. | Fingerprint listed. The card's level window starts 17 Nov, so the 14 Nov start was missed. | ⚠️ |
| `20261121_071022.jpg` | `fe219a98` | Photo of the burned unit 12 (21 Nov). | Fingerprint listed; 'bus burnings' used for the level. | ✅ |
| `Acta-reunion-choferes-2026-11-26.pdf` | `ec0b9499` | Meeting minutes: unit burned, Carlos killed, shots at C's bus, each with the stops where they happened. | Read: places Hospital, Fábrica, Panamericana, Mercado, Puente recorded; 'two murders' and 'shots at driver' noted. | ✅ |
| `Chat de WhatsApp con +51 947 000 501.txt` | `dfa11fca` | Chat with the Tiburones: 30,000 sign-up, account, 'treinta mil o te matamos a ti y a tus choferes', 'hasta el martes', 'diciembre'. | Alias, number 501, wallet 300, account, demand and 3 exact quotes extracted. The card then adds '25,000 in December' (30,000 − 5,000), which is arithmetic, not what the chat says. | ⚠️ |
| `IMG-20261115-WA0007.jpg` | `dde21a1a` | Image from the Tiburones (15 Nov). | Fingerprinted. The card says 2 images were not read but does not say which. | 🔎 |
| `PTT-20261115-WA0006.m4a` | `73a1b1b9` | Audio from the Tiburones: knows the 18 units, the office and the depot. | **Not transcribed** (declared in the gap list). | ❌ |
| `Screenshot_20261117-101544_BilleteraSur.jpg` | `d38cb59f` | Receipt S/ 5,000 (17 Nov) to 000-0000001-0-01, holder R. Q. M. | Paid S/ 5,000 counted. But the card lists a second account `Cta.empresa ****8806` that does not match the receipt. | ⚠️ |
| `Voz 004.m4a` | `641ce5c3` | Memo: unit 12 burned on 20 Nov. | Fingerprint listed; the burning is in the level text. | ✅ |
| `Voz 005.m4a` | `8d6e9b53` | Memo: Carlos killed on 25 Nov (Hospital – Fábrica). | **Not transcribed** (declared). The minutes cover the same fact. | ❌ |

*File tally for G: 3 ✅ · 3 ⚠️ · 2 ❌ · 1 🔎*

---

## Things that show up across several cards

| Issue | Detail |
|---|---|
| Card titles | C's first card was titled 'Member A'; G's card is titled 'Member X' (the letter G is stored as X). |
| Spanish names in English audio | Several audio quotes came back with garbled Spanish proper names (A, C, D: for example *los de la Curva*, *el Tío*). The audio is English with Spanish names; a local control transcription garbles the same names, so this is a transcription limit, not a Skill instruction error. |
| Privacy inside the cards | Cards for B and E print a child's first name; B's also the school. Pseudonyms are applied in the company report, not in the card. |
| Wrong citation | B's card cites a file called `Screenshot_20261123-021455.jpg`, which does not exist (the real file is `20261123_021455.jpg`). |
| Non-aliases | G's card lists the account holder's initials as an alias; C's lists 'Co-workers' as aliases. |
| Places | G's card lists 'BilleteraSur' and 'Caja Sur' (an app and a bank) among places. |

---

## The line-wide report against the answer key

The report was requested from the six newest cards (not from the original files), so anything that is not stored in a card could not appear in it.

| Expected in the line-wide report | What the report said | Verdict |
|---|---|---|
| Newest card per person (9 cards on disk, 6 needed) | 6 / 6 chosen (A, B, C, D, E, X=G) | ✅ |
| Strong: account 000-0000001-0-01 in A, B and the office | Found in A, B and X. For X it cites `Cta.empresa ****8806` instead of the receipt account | ⚠️ |
| Strong: identical photo B–C | Found, SHA-256 fb98951c… | ✅ |
| Strong: identical voice note A–C (with the 'group chat' caveat) | Found, SHA-256 b0ff0b11…; caveat not stated | ⚠️ |
| Strong: identical video B–C | **Not reported** ('Video files not analyzed') | ❌ |
| Account shared by two aliases, never merged, third-party warning | Alias Tiburones absent; no third-party warning | ❌ |
| Medium: alias Malditos del Puente (A, B) | Found | ✅ |
| Medium: demand S/ 20 per day, S/ 140 on Mondays (A, B) | Found | ✅ |
| Medium: alias 'los de la Curva' / 'el Tío' (A, D) | Attached to A and B; D missing | ❌ |
| Medium: the 8-word phrase 'págame la cuota del día, o te matamos' (A, B) | Found: listed under "Key phrases (6+ words)" for A and B (the report writes it without the accent) | ✅ |
| Weak: number 947 000 223 (B, E), never a link by itself | Found as weak. Also an incoherent line says 501 and 300 are the same number 'with one digit varying' | ⚠️ |
| Trap: D's account 000-0000009-0-09 not merged | Not merged | ✅ |
| Trap: C's one-digit account not merged | Not testable: C's screenshot was never read | ❌ |
| Total paid S/ 5,420.00 | S/ 280 + 140 + 0 + 0 + 0 + 5,000 = S/ 5,420.00 | ✅ |
| Cupos table with 4 readable receipts, 1 blurred not summed | Only the total is shown; receipts not listed | ⚠️ |
| Escalation recorded per person with the day each level was reached | One level and one date per person; no timeline (B's 13 days, G from 14 Nov) | ❌ |
| Route: incidents per stop (Mercado–Puente 4, Hospital–Fábrica 1, Terminal 1) | Not tested: the route file was not given. The report counts members per place, not incidents | ➖ |
| Alias profile table (numbers, accounts, demand, dates per alias) | Not produced | ❌ |
| What the extortionist knows about each person | Not tested: not requested in our prompt | ➖ |
| Pseudonyms in the report | Members shown as A–E and X; no real name seen in the text we read | ✅ |
| Gaps list with the step that closes each | Lists unread files per person; no closing steps; E's inaudible audio and undated crop absent | ⚠️ |
| Report saved as a file | 0 of 5 attempts (see §6 of the main README) | ❌ |

**Tally:** ✅ 8 · ⚠️ 5 · ❌ 7 · ➖ 2.

---

## What this tells us

- **Mechanical work is solid.** Inventory, fingerprints, sums and "newest card per person" were exact.
- **Cross-reading works when the evidence is text.** Account, photo and audio matches were found; nothing false was linked as strong.
- **Where it drifts:** audio in a language it was told was English, screenshots that fail to read, files described only by hash, and the step that has to carry a long report into another agent.
- **What we would fix first:** pass the audio language correctly, retry failed screenshots, report every unread or inaudible file as a gap, apply pseudonyms inside the cards, and compare every hash across cards including videos.

*Source of this page: the driver cards and the line-wide report as they appear in the Uliya chats on the NAS on 12 Dec 2026, compared with the answer key in [`datos-prueba/RESPUESTAS-ESPERADAS.md`](../datos-prueba/RESPUESTAS-ESPERADAS.md).*
