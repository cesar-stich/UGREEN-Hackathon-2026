<p align="center"><a href="README.md">Guide</a> · <a href="12-install-test-remove.md">Install</a> · <b>Credits and licences</b> · <a href="14-faq-and-glossary.md">FAQ</a></p>

# Credits, licences and tools

Everything in the Skill package was written for this project and uses **no third-party code, libraries, models or data**. The synthetic test data and the documentation use the materials below, each with its source and licence.

## What was written for this project

The Skill package (`SKILL.md` and seven references), the test-data generator, the answer sheet, the documentation and the diagrams were written by the entrant for the UGREEN Hackathon 2026 on AI NAS. The package states this itself in its own [`disclosures.md`](../release/extorsion-case/references/disclosures.md).

## Images used in the test case

The synthetic case needed photographs of buses and streets. We used public-licence images from Wikimedia Commons, **edited** (company names, routes, plates and vehicle brand badges removed or blurred, and a “SYNTHETIC TEST” mark added). No real company is tied to the fictional scenario.

| Used for | Title and author (Wikimedia Commons) | Licence |
|---|---|---|
| A’s minibus | “Ruta 8720 hacia el norte”, Fabco09 | CC0 |
| C’s minibus (depot and shot bus) | “Ruta 8214 Salvador S.A.C. Toyota Coaster”, Fabco09 | CC0 |
| B’s bus with tape | “Ruta 8718 Novoa S.A.C. Foton View”, Fabco09 | CC0 |
| Burning bus (photo and video frame) | “Buses quemados dentro del caos. en Cali”, Juan Pablo Rueda | CC0 |
| Burned bus under the bridge | “Bus de Transantiago quemado la noche de 2019.10.18 en Santiago de Chile”, Jorge Morales Piderit | CC0 |
| Street at night | “Calle desolada de San Juan de Lurigancho”, Fabiola Navarro Espinal | **CC BY-SA 4.0**; the edited version is shared under the same licence |
| D’s house | “Casa en construcción”, Mariana Geraldine Mas Ayala | **CC BY-SA 4.0**; the edited version is shared under the same licence |

**Attribution for the CC BY-SA 4.0 images:** the street photo is by Fabiola Navarro Espinal and the house photo by Mariana Geraldine Mas Ayala, both from Wikimedia Commons, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). They were edited (cropped, blurred, marked “SYNTHETIC TEST”) and the edited versions in this repository are licensed under the same terms. CC0 images need no attribution; the authors are named above as a courtesy.

> The evidence tiles and the wall in the [gallery](04-evidence-gallery.md) show these edited images in small size.

## Tools used to make the test data

| Component | Source | Licence |
|---|---|---|
| Piper text-to-speech and the voices `es_MX-ald-medium` and `es_MX-claude-high` (original Spanish set) | OHF-Voice/piper1-gpl; rhasspy/piper-voices | GPL-3.0 (software); voice datasets Unlicense and Apache-2.0 |
| Font Permanent Marker (handwritten note) | Google Fonts | Apache-2.0 |
| Fonts Inter, DejaVu, Noto Color Emoji | Bundled with the build environment | SIL OFL 1.1; Bitstream Vera licence; SIL OFL 1.1 |
| FFmpeg, NumPy, Pillow, OpenCV, ReportLab, qrcode, Playwright with Chromium | Upstream projects | LGPL/GPL (FFmpeg build), BSD-3, HPND, Apache-2.0, BSD, BSD, Apache-2.0 and BSD-3 |
| faster-whisper with the Whisper small model; RapidOCR | Upstream projects | MIT; Apache-2.0. Used only locally to check that the test audio and images are legible, never as part of the Skill |
| matplotlib, Pillow | Upstream projects | PSF-based licence; HPND. Used to draw the charts and the evidence tiles in this documentation |

The English-audio voice notes of the real-NAS build were generated with the same kind of synthetic voice tools (see [`datos-prueba/nas-day-english/`](../datos-prueba/nas-day-english/README.md)).

## Tools used to check the Skill

| Tool | Source | Use |
|---|---|---|
| Uliya Skill Kit and its static checker | UGREEN, hackathon starter kit, copied unmodified into [`tools/uliya-skill-kit/`](../tools/uliya-skill-kit/) | Static validation of the package. It is **not** part of the package |

## The NAS and its assistant

The NAS, its assistant (Uliya, the Smart Task Agent) and its experts (file manager, photo recognition, audio transcription, document reading, checksum tool) belong to UGREEN. The Skill only **instructs** them. No UGREEN code is copied into this repository other than the starter kit above.

## AI tools used

An AI coding assistant (Claude Code, by Anthropic) was used to research public news for the problem context, to draft and revise the Skill text and references, to write the test-data generator and its checks, and to prepare this documentation. The entrant reviewed and decided all content. **No AI tool is part of the Skill itself**: at run time the Skill uses only the NAS’s own experts.

## Sources for the figures about extortion

Official statistics are from INEI; the other figures repeat official counts as reported by the press. Each figure is labelled in [the problem](01-the-problem.md).

* INEI, *Estadísticas de Seguridad Ciudadana*, Bulletin No. 05, October 2026 (ENAPRES, April–September 2026): <https://www.inei.gob.pe/media/MenuRecursivo/boletines/boletin-seguridad-abril-set-2026.pdf>
* Exitosa, head of INEI on complaints in 2025: <https://www.exitosanoticias.pe/actualidad/jefe-inei-2025-registraron-mas-26-mil-denuncias-extorsion-n167302>
* HBA Noticias, Public Ministry figures, January–October 2026: <https://hbanoticias.pe/violencia-criminal-deja-93-transportistas-asesinados-y-124-heridos-en-lima-durante-el-2026/>
* Infobae, 22 October 2025, complaints and sentences: <https://www.infobae.com/peru/2025/10/22/el-983-de-denuncias-por-extorsion-no-han-sido-resueltas-solo-el-1470-casos-terminaron-en-condena/>
* El Peruano, ATU: 448 routes, 333 companies, more than 22,000 vehicles: <https://www.elperuano.pe/noticia/292759-mejoraran-proteccion-de-transportistas-y-usuarios-con-visor-de-seguridad-de-la-atu>
* RPP, the guild’s statement: <https://rpp.pe/lima/seguridad/crisis-de-transportes-en-peru-2026-64-choferes-asesinados-y-extorsion-masiva-noticia-1692330>
* Ministry of the Interior, 77 arrests in November 2026: <https://www.gob.pe/institucion/mininter/noticias/1483518-comando-unificado-pnp-captura-a-77-extorsionadores-que-atentaron-contra-el-transporte-publico-durante-noviembre>
* El Peruano, emergency lines: <https://elperuano.pe/noticia/310599-a-que-numero-llamar-en-una-emergencia-conoce-las-lineas-gratuitas-del-mininter-para-fin-de-ano>
* gob.pe, Central 111 against extortion: <https://www.gob.pe/institucion/mininter/campa%C3%B1as/98274-central-111-contra-extorsiones>

A longer background note with more sources (in Spanish) is [`PANORAMA-EXTORSION.md`](../archive/working-notes-es/PANORAMA-EXTORSION.md).

* Caretas, Public Ministry figures, August 2024 to May 2026 (152 killed, 131 injured): <https://caretas.pe/?p=818065>

## Technical, legal and hardware references (checked on 16 December 2026)

* NIST, *FIPS 180-4, Secure Hash Standard*, August 2015, which defines SHA-256: <https://doi.org/10.6028/NIST.FIPS.180-4>
* NIST, *SP 800-86, Guide to Integrating Forensic Techniques into Incident Response*, August 2006. It describes collecting, examining, analysing and reporting digital evidence; the Skill's “seal before reading” follows the same idea of protecting data before working with it, but the Skill is not a forensic tool: <https://doi.org/10.6028/NIST.SP.800-86>
* Peru, Law 29733, Personal Data Protection Law (published 3 July 2011): <https://www.gob.pe/institucion/anpd/normas-legales/2018346-29733-2011>
* Peru, Supreme Decree 016-2024-JUS, new regulation of Law 29733 (published 30 November 2024): <https://www.gob.pe/institucion/minjus/noticias/1067368-ejecutivo-aprueba-nuevo-reglamento-de-la-ley-de-proteccion-de-datos-personales>
* UGREEN NASync iDX6011 Pro, specifications in a TechRadar review: <https://www.techradar.com/computing/ugreen-nasync-idx6011-pro-nas-review>
* UGREEN Hackathon 2026 on AI NAS: <https://ugreenhackathon.devpost.com/> and <https://ai.ugreen.com/pages/ugreen-hackathon>
* UGREEN SkillHub install guide for assistants (the page the install sentence points to): <https://api.ugnas.com/api/system/install/ugreen-skillhub.md>

## Licence of this repository

Code and the Skill: [MIT](../LICENSE). Texts, diagrams, animations and the synthetic test data: [CC BY 4.0](../LICENSE-docs.md). Third-party materials keep the licences above.

<p align="right"><a href="14-faq-and-glossary.md">Next: FAQ and glossary →</a></p>
