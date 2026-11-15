# Entrega Ronda 1 — Extortion Case Hub

Plazo: **domingo 15 nov 2026, 11:45 pm hora del Pacífico = lunes 16 nov, 1:45 am hora de Perú.**

## Qué subir en ugreenhackathon.devpost.com

| Campo del formulario | Archivo |
|---|---|
| PDF de la propuesta | `Extortion-Case-Hub_Round1-Proposal.pdf` |
| ZIP de la Skill (Initial Skill Package) | `extortion-case-hub.zip` |

Categoría: **Open Innovation**. Todo el formulario va en inglés.

## Textos listos para pegar en Devpost

**Project name**

```
Extortion Case Hub
```

**Tagline / elevator pitch**

```
A private, on-device case hub that turns the extortion threats bus drivers receive into hash-verified, connected reports on their company's UGREEN AI NAS.
```

**About the project**

```
## Inspiration
In Lima and Callao, urban public transport is run by hundreds of private bus companies. Criminal groups charge them a daily "cupo" per bus and enforce it with threats, shootings and murders. Peru recorded 26,585 extortion complaints in 2025, and transport leaders say most companies are extorted, often by several gangs at once. Threats arrive as WhatsApp voice notes from disposable numbers, drivers delete them out of fear, and what reaches the police is a pile of loose files nobody can verify or connect.

## What it does
Extortion Case Hub is an AI Skill for UGREEN AI NAS. Drivers' phones back up their chat media to a private folder on the company NAS. On request, the Skill reads every voice note, screenshot, exported chat, photo and payment capture, fingerprints each original with SHA-256 and produces:
- a driver report ready for the police complaint;
- a company report with cross-member matches (same collection account, identical file, same alias or demand pattern), an evidence-based escalation level per member, cupos paid and incidents per route segment;
- an anonymized indicator file that another transport company can cross-check on its own NAS.

It reports verifiable coincidences, never conclusions. It does not identify suspects, contact anyone or advise paying, and nothing leaves the NAS.

## How I built it
With the official UGREEN Skill Developer Package (Uliya Skill Kit 0.7.7). The package is a single SKILL.md plus six Markdown references. The Skill only delegates to registered NAS experts: file-agent, photo-agent, knowledge-agent, document-agent and, optionally, security-monitor-agent. All read steps run before any write, and every write waits for platform approval.

## Challenges
Designing matches around what extortioners cannot easily change (collection accounts, identical files, aliases) instead of disposable phone numbers, and wording every result so it states a fact without accusing anyone.

## Accomplishments
The package passes the official static checker with 0 errors and 0 warnings, and it includes a complete synthetic example and a validation plan with known expected results.

## What I learned
On a NAS, the value is not one clever prompt. It is volume, privacy, multi-user folders and evidence integrity working together.

## What's next
If selected as a finalist: run the planted-answer test set on the assigned UGREEN AI NAS, measure Spanish transcription quality, and record the demo.
```

**Built with**

```
ugreen-ai-nas, ugos, uliya-skill-kit, markdown
```

## Contenido de esta carpeta

- `extortion-case-hub/` — fuente de la Skill (`SKILL.md` + `references/`).
- `extortion-case-hub.zip` — el paquete a subir (solo archivos Markdown).
- `Extortion-Case-Hub_Round1-Proposal.pdf` — la propuesta (10 respuestas, 481 palabras).
- `proposal-src/` — script que genera el PDF. **No va en el ZIP.**

Regenerar el PDF con tu nombre:

```bash
python3 submission/proposal-src/build.py --entrant "Tu Nombre Completo"
```

Validar la Skill:

```bash
node uliya-skill-kit-0.7.7-en/uliya-skill-kit/scripts/check-skill.mjs submission/extortion-case-hub
```
