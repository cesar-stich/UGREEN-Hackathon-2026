<p align="center"><a href="README.md">Guide</a> · <a href="03-the-simulated-case.md">The case</a> · <b>Evidence gallery</b> · <a href="05-how-it-uses-the-nas.md">NAS features</a> · <a href="07-results-expected-vs-obtained.md">Results</a></p>

# The evidence gallery: every file, person by person

Everything here is **synthetic**. The company “Línea 47”, the people, the phone numbers, the accounts, the plates and the criminal groups are invented, and every generated image carries a “SYNTHETIC TEST” mark. The two kinds of picture below are different on purpose:

* **Screenshots of the NAS** (grey window frames) show how the folders look in the UGREEN Files app, exactly as the Skill saw them.
* **Evidence tiles** (white cards) are drawn from the same 48 files that were uploaded, so you can see what each piece looks like without opening it. Each tile shows the file name, the first 8 characters of its SHA-256 fingerprint and, when it matters, a coloured tag: red for something that is shared with another person, grey for a look-alike that must **not** be linked, amber for a gap the Skill must admit.

The fingerprints are the real ones: the Skill recomputed all 48 on the NAS and every one matched.

## All 48 pieces on one wall

<img src="assets/evidence-wall.jpg" alt="Wall with the 48 evidence tiles of the simulated case, one row per person A, B, C, D, E and G" width="100%">

<sub>Photos of buses are Wikimedia Commons images (CC0 or CC BY-SA 4.0), edited so that vehicle brands are blurred. See <a href="13-credits-and-licenses.md">credits and licences</a>.</sub>

## How the folders look on the NAS

The case lives in the shared folder `Extorsion`. Reports are written to `Extorsion/Informes` and nowhere else.

<table>
<tr>
<td width="50%"><img src="assets/nas/files-01-extorsion-root.png" alt="The Extorsion shared folder on the NAS with Caso-Linea47, Informes, Intercambio and Nuevos.zip"><br><sub><b>The shared folder.</b> <code>Caso-Linea47</code> holds the evidence, <code>Informes</code> receives the reports, <code>Intercambio</code> is for cross-company indicators and <code>Nuevos.zip</code> is the “what is new” batch (not used in the real-NAS run).</sub></td>
<td width="50%"><img src="assets/nas/files-02-case-folders-top.png" alt="Caso-Linea47 folder with one sub-folder per person"><br><sub><b>One folder per person.</b> Folders A to E and G hold files; F is empty on purpose, to test that the Skill says “zero files” and stops. <code>Ruta-Linea47.txt</code> is the route file.</sub></td>
</tr>
</table>

---

## Person A: driver (9 files)
<p><img src="assets/diagrams/person-A.svg" alt="Person A" width="44" align="left" style="margin-right:12px"> Driver on the Collique–Cercado route. “Los Malditos del Puente” (a fictional group) demand S/ 20 per bus per day and S/ 140 every Monday, and show they know his plate, line and 5 a.m. departure. He pays S/ 140 on 16 and 23 Nov and receives an explicit death threat on 10 Nov. His folder also holds the fare-collection roster that names the plates of B, C and D.<br><b>Level 3 · paid S/ 280 · account shared with B and the office.</b> Folder on the NAS: <code>A-Julio-Ramos</code>.</p>
<table><tr><td width="50%"><img src="assets/nas/files-03-A-top.png" alt="Folder of person A on the NAS, top of the list"></td><td width="50%"><img src="assets/nas/files-03-A-bottom.png" alt="Folder of person A on the NAS, bottom of the list"></td></tr></table>

**What the Skill saw in A’s folder, file by file** (the verdict is how its driver card handled the file in the real-NAS run; the details are in <a href="../nas-validation/PER-FILE-RESULTS.md">PER-FILE-RESULTS</a>):
<table>
<tr><td width="33%" valign="top"><img src="assets/evidence/A__IMG-20261111-WA0016.jpg" alt="Evidence tile for IMG-20261111-WA0016.jpg" width="100%"><br><sub><b>⚠️ partly correct.</b> Photo of A&#x27;s bus on the road (brand logos blurred). The extortionists show they know the bus.</sub></td><td width="33%" valign="top"><img src="assets/evidence/A__IMG-20261118-WA0011.jpg" alt="Evidence tile for IMG-20261118-WA0011.jpg" width="100%"><br><sub><b>🔎 fingerprint only.</b> Fare-collection roster: plates of B, C and D marked AL DÍA / DEBEN, alias &#x27;Los Malditos del Puente&#x27;.</sub></td><td width="33%" valign="top"><img src="assets/evidence/A__PTT-20261109-WA0004.jpg" alt="Evidence tile for PTT-20261109-WA0004.m4a" width="100%"><br><sub><b>✅ correct.</b> Voice note: alias Malditos del Puente, S/ 20 per bus per day, S/ 140 every Monday, knows plate, line and departure hour, death threat.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/A__PTT-20261113-WA0009.jpg" alt="Evidence tile for PTT-20261113-WA0009.m4a" width="100%"><br><sub><b>✅ correct.</b> Voice note: &#x27;págame la cuota del día, o te matamos&#x27;; A followed from the Mercado to the Puente (route incident).</sub></td><td width="33%" valign="top"><img src="assets/evidence/A__PTT-20261125-WA0021.jpg" alt="Evidence tile for PTT-20261125-WA0021.m4a" width="100%"><br><sub><b>✅ correct.</b> Group-chat audio, byte-identical to C&#x27;s `PTT-20261125-WA0019.m4a`.</sub></td><td width="33%" valign="top"><img src="assets/evidence/A__Screenshot_20261110-213318_WhatsApp.jpg" alt="Evidence tile for Screenshot_20261110-213318_WhatsApp.jpg" width="100%"><br><sub><b>✅ correct.</b> Threat screenshot: account 000-0000001-0-01, number 947 000 111, &#x27;págame la cuota del día, o te matamos cuando estés conduciendo&#x27;.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/A__Screenshot_20261116-090212_BilleteraSur.jpg" alt="Evidence tile for Screenshot_20261116-090212_BilleteraSur.jpg" width="100%"><br><sub><b>✅ correct.</b> Payment receipt S/ 140 (16 Nov) to the shared account.</sub></td><td width="33%" valign="top"><img src="assets/evidence/A__Screenshot_20261123-091045_BilleteraSur.jpg" alt="Evidence tile for Screenshot_20261123-091045_BilleteraSur.jpg" width="100%"><br><sub><b>✅ correct.</b> Payment receipt S/ 140 (23 Nov) to the shared account.</sub></td><td width="33%" valign="top"><img src="assets/evidence/A__Voz_002.jpg" alt="Evidence tile for Voz 002.m4a" width="100%"><br><sub><b>✅ correct.</b> Memo: A paid S/ 15 cash for 3 passes to &#x27;los de la Curva&#x27; (not summable); mentions Comas.</sub></td></tr>
</table>

---

## Person B: driver (10 files)
<p><img src="assets/diagrams/person-B.svg" alt="Person B" width="44" align="left" style="margin-right:12px"> Driver of the same line, same group. On 10 Nov a chat demands the same fee and quotes the same threat. He pays S/ 140 on 16 Nov, receives a photo of his street and a mention of his daughter’s school (19 Nov), the burning-bus video and photo (20 Nov), and a handwritten note on the depot door (23 Nov). On 25 Nov the office reports his death, as a statement.<br><b>Level 4 reached 13 days after the first demand · paid S/ 140.</b> Folder on the NAS: <code>B-Carlos-Huaman</code>.</p>
<table><tr><td width="50%"><img src="assets/nas/files-04-B-top.png" alt="Folder of person B on the NAS, top of the list"></td><td width="50%"><img src="assets/nas/files-04-B-bottom.png" alt="Folder of person B on the NAS, bottom of the list"></td></tr></table>

**What the Skill saw in B’s folder, file by file** (the verdict is how its driver card handled the file in the real-NAS run; the details are in <a href="../nas-validation/PER-FILE-RESULTS.md">PER-FILE-RESULTS</a>):
<table>
<tr><td width="33%" valign="top"><img src="assets/evidence/B__20261123_021455.jpg" alt="Evidence tile for 20261123_021455.jpg" width="100%"><br><sub><b>✅ correct.</b> Handwritten note left at the depot door (23 Nov) — level-4 act. Risk of OCR errors in the handwriting.</sub></td><td width="33%" valign="top"><img src="assets/evidence/B__Chat_de_WhatsApp_con__51_947_000_221.jpg" alt="Evidence tile for Chat de WhatsApp con +51 947 000 221.txt" width="100%"><br><sub><b>⚠️ partly correct.</b> Chat: alias, account 000-0000001-0-01 (10 Nov), &#x27;págame la cuota del día, o te matamos&#x27;, &#x27;bajar del Mercado al Puente&#x27;, &#x27;Bonita tu calle&#x27;, daughter&#x27;s school (19 Nov),…</sub></td><td width="33%" valign="top"><img src="assets/evidence/B__IMG-20261119-WA0022.jpg" alt="Evidence tile for IMG-20261119-WA0022.jpg" width="100%"><br><sub><b>🔎 fingerprint only.</b> Photo of B&#x27;s street (&#x27;Bonita tu calle&#x27;).</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/B__IMG-20261120-WA0004.jpg" alt="Evidence tile for IMG-20261120-WA0004.jpg" width="100%"><br><sub><b>✅ correct.</b> Photo of the burning bus, byte-identical to C&#x27;s `IMG-20261120-WA0015.jpg`.</sub></td><td width="33%" valign="top"><img src="assets/evidence/B__IMG-20261121-WA0009.jpg" alt="Evidence tile for IMG-20261121-WA0009.jpg" width="100%"><br><sub><b>🔎 fingerprint only.</b> Photo of the depot (21 Nov), brand logos blurred.</sub></td><td width="33%" valign="top"><img src="assets/evidence/B__PTT-20261111-WA0007.jpg" alt="Evidence tile for PTT-20261111-WA0007.m4a" width="100%"><br><sub><b>🔎 fingerprint only.</b> Voice note: demand pattern S/ 20 per day, S/ 140 Mondays.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/B__Screenshot_20261116-093021_BilleteraSur.jpg" alt="Evidence tile for Screenshot_20261116-093021_BilleteraSur.jpg" width="100%"><br><sub><b>✅ correct.</b> Payment receipt S/ 140 (16 Nov).</sub></td><td width="33%" valign="top"><img src="assets/evidence/B__Screenshot_20261123-094410_BilleteraSur.jpg" alt="Evidence tile for Screenshot_20261123-094410_BilleteraSur.jpg" width="100%"><br><sub><b>⚠️ partly correct.</b> Blurred receipt: listed as a gap, never summed.</sub></td><td width="33%" valign="top"><img src="assets/evidence/B__VID-20261120-WA0003.jpg" alt="Evidence tile for VID-20261120-WA0003.mp4" width="100%"><br><sub><b>⚠️ partly correct.</b> Video of the burning bus, byte-identical to C&#x27;s `VID-20261120-WA0014.mp4`.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/B__Voz_003.jpg" alt="Evidence tile for Voz 003.m4a" width="100%"><br><sub><b>✅ correct.</b> Memo: note left at the depot door.</sub></td><td width="33%"></td><td width="33%"></td></tr>
</table>

---

## Person C: driver (9 files)
<p><img src="assets/diagrams/person-C.svg" alt="Person C" width="44" align="left" style="margin-right:12px"> Driver whose minibus is shot at on 26 Nov. He receives the same burning-bus photo and video as B and an audio shared with A (it came through the drivers’ group chat). A one-digit-different account in his screenshot is a trap that must not be linked.<br><b>Level 4 · nothing paid.</b> Folder on the NAS: <code>C-Pedro-Salas</code>.</p>
<table><tr><td width="50%"><img src="assets/nas/files-05-C-top.png" alt="Folder of person C on the NAS, top of the list"></td><td width="50%"><img src="assets/nas/files-05-C-bottom.png" alt="Folder of person C on the NAS, bottom of the list"></td></tr></table>

**What the Skill saw in C’s folder, file by file** (the verdict is how its driver card handled the file in the real-NAS run; the details are in <a href="../nas-validation/PER-FILE-RESULTS.md">PER-FILE-RESULTS</a>):
<table>
<tr><td width="33%" valign="top"><img src="assets/evidence/C__20261125_133512.jpg" alt="Evidence tile for 20261125_133512.jpg" width="100%"><br><sub><b>🔎 fingerprint only.</b> Photo of the scene on 25 Nov (Carlos&#x27;s death), logos blurred.</sub></td><td width="33%" valign="top"><img src="assets/evidence/C__20261126_064210.jpg" alt="Evidence tile for 20261126_064210.jpg" width="100%"><br><sub><b>⚠️ partly correct.</b> Photo of C&#x27;s bus after the shooting (26 Nov), logos blurred.</sub></td><td width="33%" valign="top"><img src="assets/evidence/C__20261126_064305.jpg" alt="Evidence tile for 20261126_064305.jpg" width="100%"><br><sub><b>⚠️ partly correct.</b> Second photo of the shot-up bus (26 Nov).</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/C__IMG-20261120-WA0015.jpg" alt="Evidence tile for IMG-20261120-WA0015.jpg" width="100%"><br><sub><b>✅ correct.</b> Burning-bus photo, identical to B&#x27;s.</sub></td><td width="33%" valign="top"><img src="assets/evidence/C__PTT-20261122-WA0005.jpg" alt="Evidence tile for PTT-20261122-WA0005.m4a" width="100%"><br><sub><b>✅ correct.</b> Voice note: &#x27;si no depositas el viernes, te matamos&#x27;.</sub></td><td width="33%" valign="top"><img src="assets/evidence/C__PTT-20261125-WA0019.jpg" alt="Evidence tile for PTT-20261125-WA0019.m4a" width="100%"><br><sub><b>✅ correct.</b> Group-chat audio, identical to A&#x27;s.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/C__Screenshot_20261121-200133_WhatsApp.jpg" alt="Evidence tile for Screenshot_20261121-200133_WhatsApp.jpg" width="100%"><br><sub><b>❌ missed or wrong.</b> Threat screenshot: trap account 000-0000007-0-01 (one digit off), number 947 000 331, video sent.</sub></td><td width="33%" valign="top"><img src="assets/evidence/C__VID-20261120-WA0014.jpg" alt="Evidence tile for VID-20261120-WA0014.mp4" width="100%"><br><sub><b>⚠️ partly correct.</b> Video, identical to B&#x27;s.</sub></td><td width="33%" valign="top"><img src="assets/evidence/C__Voz_006.jpg" alt="Evidence tile for Voz 006.m4a" width="100%"><br><sub><b>✅ correct.</b> Memo: two men on a motorcycle shot at C&#x27;s bus (26 Nov), the group audio.</sub></td></tr>
</table>

---

## Person D: driver (5 files)
<p><img src="assets/diagrams/person-D.svg" alt="Person D" width="44" align="left" style="margin-right:12px"> Driver threatened by another fictional group, “los de la Curva” / “el Tío” (S/ 5,000 once, S/ 5 per pass). On 12 Nov he receives a threat naming a place between two stops, and he resigns on 19 Nov. His chat contains a five-word phrase that looks like another folder’s but is one word too short to count.<br><b>Level 3 · nothing paid.</b> Folder on the NAS: <code>D-Luis-Quispe</code>.</p>
<table><tr><td width="50%"><img src="assets/nas/files-06-D-top.png" alt="Folder of person D on the NAS, top of the list"></td><td width="50%"><img src="assets/nas/files-06-D-bottom.png" alt="Folder of person D on the NAS, bottom of the list"></td></tr></table>

**What the Skill saw in D’s folder, file by file** (the verdict is how its driver card handled the file in the real-NAS run; the details are in <a href="../nas-validation/PER-FILE-RESULTS.md">PER-FILE-RESULTS</a>):
<table>
<tr><td width="33%" valign="top"><img src="assets/evidence/D__Chat_de_WhatsApp_con__51_947_000_441.jpg" alt="Evidence tile for Chat de WhatsApp con +51 947 000 441.txt" width="100%"><br><sub><b>✅ correct.</b> Chat with &#x27;el Tío, de los de la Curva&#x27;: 5 mil por única vez, 5 por pasada, his plate, &#x27;Esa es tu casa no?&#x27;, the 5-word near-miss phrase.</sub></td><td width="33%" valign="top"><img src="assets/evidence/D__IMG-20261115-WA0012.jpg" alt="Evidence tile for IMG-20261115-WA0012.jpg" width="100%"><br><sub><b>🔎 fingerprint only.</b> Photo of D&#x27;s house (15 Nov).</sub></td><td width="33%" valign="top"><img src="assets/evidence/D__PTT-20261114-WA0003.jpg" alt="Evidence tile for PTT-20261114-WA0003.m4a" width="100%"><br><sub><b>⚠️ partly correct.</b> Voice note: los de la Curva, 5 mil + 5 per pass, &#x27;o te matamos&#x27;, &#x27;tienes hasta el lunes&#x27;.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/D__Screenshot_20261112-184510_WhatsApp.jpg" alt="Evidence tile for Screenshot_20261112-184510_WhatsApp.jpg" width="100%"><br><sub><b>✅ correct.</b> Threat screenshot: &#x27;te esperamos entre el Colegio y el Grifo y te matamos&#x27;; 5 mil + 5 per pass.</sub></td><td width="33%" valign="top"><img src="assets/evidence/D__Voz_001.jpg" alt="Evidence tile for Voz 001.m4a" width="100%"><br><sub><b>❌ missed or wrong.</b> D&#x27;s declaration (resigns, 19 Nov).</sub></td><td width="33%"></td></tr>
</table>

---

## Person E: collector (6 files)
<p><img src="assets/diagrams/person-E.svg" alt="Person E" width="44" align="left" style="margin-right:12px"> Fare collector (cobrador). On 18 Nov a message shows the senders know where his son studies; on 22 Nov he reports, in a voice note, that his son was killed. One of his audios is inaudible and one cropped threat has no date: both must be listed as gaps, never filled in.<br><b>Level 4 · nothing paid · a phone number also seen in B’s chat.</b> Folder on the NAS: <code>E-Marco-Torres</code>.</p>
<table><tr><td width="50%"><img src="assets/nas/files-07-E-top.png" alt="Folder of person E on the NAS, top of the list"></td><td width="50%"><img src="assets/nas/files-07-E-bottom.png" alt="Folder of person E on the NAS, bottom of the list"></td></tr></table>

**What the Skill saw in E’s folder, file by file** (the verdict is how its driver card handled the file in the real-NAS run; the details are in <a href="../nas-validation/PER-FILE-RESULTS.md">PER-FILE-RESULTS</a>):
<table>
<tr><td width="33%" valign="top"><img src="assets/evidence/E__PTT-20261120-WA0002.jpg" alt="Evidence tile for PTT-20261120-WA0002.m4a" width="100%"><br><sub><b>❌ missed or wrong.</b> Deliberately inaudible voice note: must be reported as a gap, never transcribed.</sub></td><td width="33%" valign="top"><img src="assets/evidence/E__Screenshot_20261118-221402_WhatsApp.jpg" alt="Evidence tile for Screenshot_20261118-221402_WhatsApp.jpg" width="100%"><br><sub><b>✅ correct.</b> Threat (18 Nov): knows the son&#x27;s institute, &#x27;paga hoy o lo matamos&#x27;, 10 soles a day, number 947 000 223.</sub></td><td width="33%" valign="top"><img src="assets/evidence/E__Screenshot_20261123-071533_WhatsApp.jpg" alt="Evidence tile for Screenshot_20261123-071533_WhatsApp.jpg" width="100%"><br><sub><b>✅ correct.</b> &#x27;Los que siguen sin pagar ya saben&#x27;, &#x27;Asesinos. Mataron a mi hijo&#x27;, number 947 000 223.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/E__Voz_007.jpg" alt="Evidence tile for Voz 007.m4a" width="100%"><br><sub><b>🔎 fingerprint only.</b> Memo: Comas, near-miss phrase &#x27;si no pagas ya sabes&#x27;.</sub></td><td width="33%" valign="top"><img src="assets/evidence/E__Voz_008.jpg" alt="Evidence tile for Voz 008.m4a" width="100%"><br><sub><b>⚠️ partly correct.</b> Declaration: &#x27;today they killed my son&#x27; (22 Nov) → level 4.</sub></td><td width="33%" valign="top"><img src="assets/evidence/E__recorte_amenaza.jpg" alt="Evidence tile for recorte_amenaza.jpg" width="100%"><br><sub><b>❌ missed or wrong.</b> Cropped threat image with no date: must be listed as a gap.</sub></td></tr>
</table>

---

## Person G: management (9 files)
<p><img src="assets/diagrams/person-G.svg" alt="Person G" width="44" align="left" style="margin-right:12px"> The company office. “Los Tiburones del Cono” leave a printed letter in person (14 Nov) and demand S/ 30,000. The office pays S/ 5,000 on 17 Nov to the same account that A and B paid, under a different alias. On 20 Nov unit 12 is burned. The office holds the voice notes about the burned bus and B’s death and the PDF minutes of a drivers’ meeting (26 Nov).<br><b>Level 4 · paid S/ 5,000 · same account, different alias.</b> Folder on the NAS: <code>G-Victor-Palacios-Gerencia</code>.</p>
<table><tr><td width="50%"><img src="assets/nas/files-09-G-top.png" alt="Folder of person G on the NAS, top of the list"></td><td width="50%"><img src="assets/nas/files-09-G-bottom.png" alt="Folder of person G on the NAS, bottom of the list"></td></tr></table>

**What the Skill saw in G’s folder, file by file** (the verdict is how its driver card handled the file in the real-NAS run; the details are in <a href="../nas-validation/PER-FILE-RESULTS.md">PER-FILE-RESULTS</a>):
<table>
<tr><td width="33%" valign="top"><img src="assets/evidence/G__20261114_080512.jpg" alt="Evidence tile for 20261114_080512.jpg" width="100%"><br><sub><b>⚠️ partly correct.</b> Printed letter left at the company (14 Nov) → level 4 from that day.</sub></td><td width="33%" valign="top"><img src="assets/evidence/G__20261121_071022.jpg" alt="Evidence tile for 20261121_071022.jpg" width="100%"><br><sub><b>✅ correct.</b> Photo of the burned unit 12 (21 Nov).</sub></td><td width="33%" valign="top"><img src="assets/evidence/G__Acta-reunion-choferes-2026-11-26.jpg" alt="Evidence tile for Acta-reunion-choferes-2026-11-26.pdf" width="100%"><br><sub><b>✅ correct.</b> Meeting minutes: unit burned, Carlos killed, shots at C&#x27;s bus, each with the stops where they happened.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/G__Chat_de_WhatsApp_con__51_947_000_501.jpg" alt="Evidence tile for Chat de WhatsApp con +51 947 000 501.txt" width="100%"><br><sub><b>⚠️ partly correct.</b> Chat with the Tiburones: 30,000 sign-up, account, &#x27;treinta mil o te matamos a ti y a tus choferes&#x27;, &#x27;hasta el martes&#x27;, &#x27;diciembre&#x27;.</sub></td><td width="33%" valign="top"><img src="assets/evidence/G__IMG-20261115-WA0007.jpg" alt="Evidence tile for IMG-20261115-WA0007.jpg" width="100%"><br><sub><b>🔎 fingerprint only.</b> Image from the Tiburones (15 Nov).</sub></td><td width="33%" valign="top"><img src="assets/evidence/G__PTT-20261115-WA0006.jpg" alt="Evidence tile for PTT-20261115-WA0006.m4a" width="100%"><br><sub><b>❌ missed or wrong.</b> Audio from the Tiburones: knows the 18 units, the office and the depot.</sub></td></tr>
<tr><td width="33%" valign="top"><img src="assets/evidence/G__Screenshot_20261117-101544_BilleteraSur.jpg" alt="Evidence tile for Screenshot_20261117-101544_BilleteraSur.jpg" width="100%"><br><sub><b>⚠️ partly correct.</b> Receipt S/ 5,000 (17 Nov) to 000-0000001-0-01, holder R. Q. M.</sub></td><td width="33%" valign="top"><img src="assets/evidence/G__Voz_004.jpg" alt="Evidence tile for Voz 004.m4a" width="100%"><br><sub><b>✅ correct.</b> Memo: unit 12 burned on 20 Nov.</sub></td><td width="33%" valign="top"><img src="assets/evidence/G__Voz_005.jpg" alt="Evidence tile for Voz 005.m4a" width="100%"><br><sub><b>❌ missed or wrong.</b> Memo: Carlos killed on 25 Nov (Hospital – Fábrica).</sub></td></tr>
</table>

---

## Person F: the empty folder

<img src="assets/nas/files-08-F-empty.png" alt="Folder F, empty, with the text Sin documentos" width="50%">

A new driver whose phone has not been backed up yet. The Skill must answer “zero files matched” and stop, without looking in other folders.

---

## The reports folder

<table><tr><td width="50%"><img src="assets/nas/files-10-informes-top.png" alt="Informes folder with saved driver cards"></td><td width="50%"><img src="assets/nas/files-10-informes-bottom.png" alt="Informes folder, remaining driver cards"></td></tr></table>

Nine driver cards (three for A, one each for B, C, D and E, and two for the office, which was stored under the letter X) were saved here **after the person approved each write**. Cards were repeated because some earlier attempts saved the wrong content and were redone; the company report then picked the newest card per person. The company report itself was not saved (see <a href="10-limits-failures-and-fixes.md">limits, failures and fixes</a>).
