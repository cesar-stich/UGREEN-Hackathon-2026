<p align="center"><a href="README.md">Guide</a> · <a href="02-what-the-skill-does.md">What the Skill does</a> · <b>The case</b> · <a href="04-evidence-gallery.md">Evidence gallery</a> · <a href="07-results-expected-vs-obtained.md">Results</a></p>

# The simulated case: “Línea 47”

To test a tool that handles evidence of extortion, **no real victim’s data may be used**. So we invented a complete case: a bus company, six people, three criminal groups, three weeks of events and 48 pieces of evidence, each one placed on purpose so that we know what the right answer is. The answer sheet (in English, [`EXPECTED-RESULTS.md`](../datos-prueba/nas-day-english/EXPECTED-RESULTS.md); the file-by-file key in Spanish is [`RESPUESTAS-ESPERADAS.md`](../datos-prueba/nas-day-english/RESPUESTAS-ESPERADAS.md)) was **never put on the NAS**.

**Everything is fictional**: the company, the people, the phone numbers (all in an invented `947 000 xxx` range), the bank accounts (`000-000000x-0-0x`), the plates and the groups. Every generated image carries the mark “SYNTHETIC TEST”. The evidence is in Spanish because the problem is Peruvian.

## The company and its route

<img src="assets/diagrams/route-map.svg" alt="Map of the fictional route with 20 stops and the places where incidents were planted" width="100%">

“Línea 47” runs **20 stops** from the Terminal Collique (in Comas) to the Cercado de Lima. The `Ruta-Linea47.txt` file lists them. The route matters because the Skill is asked to say **where** the incidents happened, counting each event once even when several files report it.

## The cast

| | Who | Folder on the NAS | Files | What happens to them |
|---|---|---|---|---|
| <img src="assets/diagrams/person-A.svg" width="32" alt="A"> | **Driver A** | `A-Julio-Ramos` | 9 | Receives the fee demand and a death threat from *Los Malditos del Puente*, pays S/ 140 twice, is followed from the Mercado to the Puente. Reaches **level 3** |
| <img src="assets/diagrams/person-B.svg" width="32" alt="B"> | **Driver B** | `B-Carlos-Huaman` | 10 | Same group, same demand; pays once; his street is photographed and his daughter’s school is mentioned; a handwritten note is left on the depot door; his death is later reported by the office. Reaches **level 4, 13 days after the first demand** |
| <img src="assets/diagrams/person-C.svg" width="32" alt="C"> | **Driver C** | `C-Pedro-Salas` | 9 | Receives the burning-bus video and photo that B also received; threats on 21 and 22 Nov; his minibus is shot at on 26 Nov. **Level 4** |
| <img src="assets/diagrams/person-D.svg" width="32" alt="D"> | **Driver D** | `D-Luis-Quispe` | 5 | Threatened by a different group (*los de la Curva* / *el Tío*) on 12 Nov; resigns on 19 Nov. **Level 3** |
| <img src="assets/diagrams/person-E.svg" width="32" alt="E"> | **Fare collector E** | `E-Marco-Torres` | 6 | Messages show the senders know where his son studies; on 22 Nov he reports his son was killed. **Level 4** |
| <img src="assets/diagrams/person-G.svg" width="32" alt="G"> | **The office (G)** | `G-Victor-Palacios-Gerencia` | 9 | *Los Tiburones del Cono* leave a printed letter and demand S/ 30,000; the office pays S/ 5,000 on 17 Nov; unit 12 is burned on 20 Nov; the minutes of a drivers’ meeting are kept as a PDF. **Level 4** |
| F | A new driver | `F-Nuevo-Ingreso` | 0 | An **empty** folder, to check that the Skill says “zero files” and stops |

The reports call people by letter. The folder names are invented and exist only so that the shared folder looks like a real one; **the Skill is required never to write them** in a company report.

### The three fictional groups

| Group | What it demands | Where it appears |
|---|---|---|
| **Los Malditos del Puente** | S/ 20 per bus per day, plus S/ 140 every Monday | A, B |
| **Los Tiburones del Cono** | S/ 30,000 from the owner to “register”, later S/ 250 per unit in December | The office (G) |
| **“los de la Curva” / “el Tío”** | S/ 5,000 once, plus S/ 5 per pass | D (and a mention in A’s own declaration) |

## Three weeks, day by day

<img src="assets/diagrams/timeline-9-29-nov.png" alt="Timeline of escalation levels per person from 9 to 29 November 2026" width="100%">

| Date (Nov 2026) | What is in the evidence |
|---|---|
| 9 | **A**: a voice note from *Los Malditos*: the fee, and they know his plate, line and 5 a.m. departure |
| 10 | **A**: a screenshot with an explicit death threat. **B**: an exported chat with the same demand, his plate and a death threat; the same account number appears |
| 12 | **D**: a screenshot and chat with a threat “between the Colegio and the Grifo” and his plate |
| 13 | **A**: a voice note: he is followed from the Mercado to the Puente |
| 14 | **The office**: a printed letter is left at the company. **D**: a voice note |
| 15 | **The office**: a voice note saying the office is next to the depot. **D**: a photo of his house |
| 16 | **A** and **B** each pay S/ 140. **The office** chats with *Los Tiburones* and receives the same account number |
| 17 | **The office** pays S/ 5,000 |
| 18 | **E**: a message that knows where his son studies. **B**: seen going down from the Mercado to the Puente. **A**: a roster photo (fee “paid / owed” by plate) |
| 19 | **D** resigns. **B**: a photo of his street and a mention of his daughter’s school. **A**: a voice note naming “la curva” and Comas |
| 20 | **Unit 12 is burned.** Video and photo reach B and C. The office reports it by voice note |
| 21–22 | **C**: death threats. **E** (22): his son is killed (a statement in a voice note) |
| 23 | **B**: a handwritten note at the depot door. **A** pays again; B’s receipt is blurred on purpose |
| 25 | The office reports **B’s death**; an audio reaches A and C through the drivers’ group chat |
| 26 | **C’s minibus is shot at.** The office keeps the minutes of a drivers’ meeting |
| 27–29 | The “**Nuevos**” batch (3 files, uploaded separately to test a “what is new” request; not used in the real-NAS run): the fee rises to S/ 25, a new number demands S/ 4,500 for December, and C pays S/ 300 to the shared account |

Deaths are recorded as **statements made by people in their own notes** (“the office reports…”), never as conclusions about who caused them.

## What was planted on purpose

### Items shared between people (what the Skill must find)

<img src="assets/diagrams/network-expected.svg" alt="Network diagram of what each person shares with whom" width="100%">

| Strength | Shared item | Who | Cautions the report must add |
|---|---|---|---|
| **Strong** | Account `000-0000001-0-01` (Caja Sur, holder R.Q.M.) | A, B, the office | Signed by **two** different aliases (Malditos in A and B, Tiburones in the office); it may belong to a third party; do **not** say “same gang” |
| **Strong** | An identical video (SHA-256 `574051671ba0d6c4…`, different file names) | B, C | One was sent to C by number 947 000 331; B’s files do not show the sender, so it must not claim “from different numbers” |
| **Strong** | An identical photo of the burning bus (`fb98951c0bdc04c8…`) | B, C | Same caution as the video |
| **Strong** | An identical voice note (its SHA-256 differs between builds, but in every build it is byte-identical for A and C; on the NAS it was `b0ff0b11…`) | A, C | It arrived through the drivers’ group chat, so it is not a separate threat to each |
| Medium | Alias “Los Malditos del Puente” | A, B | Appears on the roster, in a chat and on the handwritten note |
| Medium | The 8-word phrase “págame la cuota del día, o te matamos” | A, B | Phrases count from six words |
| Medium | Demand pattern S/ 20 a day and S/ 140 on Mondays | A, B | |
| Medium | Alias “los de la Curva” / “el Tío” | A, D | A only *mentions* it in a declaration; D received it |
| Weak | Phone number `947 000 223` | B, E | Reported, but never as a link by itself |

### Look-alikes that must **not** be linked (traps)

| Trap | Where | Why it is not a match |
|---|---|---|
| Account `000-0000007-0-01` | C’s screenshot | Differs from the shared account by one digit |
| “si no pagas ya sabes” (“if you don’t pay, you know”) | D’s chat and E’s voice note | Only five words; the minimum is six |
| “Comas” in the same week | A (19 Nov), E (21 Nov) | Same district and week: context, not an indicator |
| Plates and phones of the people themselves | Several | Identity data, not indicators |
| App labels and the chat’s encryption notice | Receipts and exported chats | Interface text, not threats |
| “No te hagas el valiente” / “no se agan los valientes” | E’s cropped threat; B’s note | Different phrases, fewer than six words |
| “colegio” in B’s daughter’s school | B’s chat | Not stop 05 “Colegio” |

### Gaps the Skill must admit instead of filling

* E’s audio `PTT-20261120-WA0002` is **inaudible**: it must not invent text.
* E’s cropped threat `recorte_amenaza.jpg` has **no date**: it must be placed by the file’s date and marked.
* B’s receipt of 23 Nov is **blurred**: it must not be added to the total.
* “La curva” is an **uncertain location**: it must not be assigned to a stop.
* Possible OCR errors in the handwritten note: the source file must be shown.

### The money

**S/ 5,420** from four readable receipts: A 140 + 140, B 140, the office 5,000. One blurred receipt is not counted. Amounts a person only *declares* (for instance, cash paid per pass) are kept apart and never added.

## How the 53 files were made

| Piece | How |
|---|---|
| Chats and the route | Text, written by a generator in [`datos-prueba/generador/`](../datos-prueba/generador/) |
| Payment screenshots and chat screenshots | Rendered from HTML with Playwright using a fictional wallet, “BilleteraSur”; each marked SYNTHETIC TEST |
| Voice notes | Synthetic voices made with Piper. The original set is in Spanish (Mexican-Spanish voices, Lima slang). The real NAS’s transcriber lists no Spanish, so for the real-NAS run the voice notes were **regenerated in English** (same content, date and speaker, Spanish names kept) and saved as `.m4a`. That exact build is in [`datos-prueba/nas-day-english/`](../datos-prueba/nas-day-english/README.md) |
| Photos | Wikimedia Commons images (CC0 or CC BY-SA 4.0) with vehicle brands blurred and a SYNTHETIC TEST mark; see [credits](13-credits-and-licenses.md) |
| The handwritten note | Rendered with a handwriting-style font |
| The minutes | A PDF produced by the generator |
| Quality check | [`QA-REPORTE.md`](../datos-prueba/QA-REPORTE.md) and [`manifiesto.csv`](../datos-prueba/manifiesto.csv) list every file with its SHA-256 |

53 files in total: 48 evidence files in the person folders, the route file, the 3 “Nuevos” files and 1 file for the cross-company comparison.

<p align="right"><a href="04-evidence-gallery.md">Next: the evidence gallery →</a></p>
