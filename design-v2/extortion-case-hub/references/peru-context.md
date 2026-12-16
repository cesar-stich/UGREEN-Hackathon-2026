# Problem context: extortion of public transport in Peru

Back to [SKILL.md](../SKILL.md). This page explains, for readers outside Peru, the situation the Skill is designed for. It is background only; the Skill does not need it to run. Everything here comes from published press and official statistics; the entrant did not interview victims.

## How urban transport works in Lima and Callao

- Most daily trips are served by hundreds of private companies, each holding one fixed route and running dozens of buses and vans along it.
- A company is a small organization: an office, a depot, a manager, and dozens of drivers and fare collectors who often own or rent their unit.
- The depot is where people meet every day and where a company NAS would sit.

## What a "cupo" is and how it is collected

A cupo is protection money, usually charged per vehicle and per day. Reported amounts range from a few soles per pass to S/ 20 to 60 per unit per day, plus a one-time "registration" fee of S/ 1,000 to S/ 30,000 and extra charges in July and December. Collection happens in cash at stops, or by transfer to accounts opened by third parties ("digital mules") who keep a share.

Reported patterns, each from named press reports:

- **Attack first, message after.** A driver is killed or a bus is hit, and a message follows with a deadline: "we already killed one driver, the others are next if you do not catch up on payments" (RPP, 2026).
- **Messages travel through drivers' own WhatsApp groups.** In one case a group of 300+ drivers was taken over and its first message read "whoever leaves the group gets shot" (La Republica, 2026). In another, a gunman made a driver record a death threat and post it to the drivers' alert group (Infobae, 2025).
- **Videos of the attack arrive in the same chats**, sometimes showing the plate of the vehicle that was hit (Infobae, 2026).
- **Infiltration.** Gang members work as drivers inside companies for weeks or months to learn routes and targets (Infobae, 2025 and 2026). Members' numbers, names and home addresses obtained from the chats are then used to threaten families at home (Infobae, 2026).
- **Several gangs at once.** Drivers describe paying by zone or stretch of route; one driver paid six groups and was shot anyway (RPP, 2026).
- **Paying does not end it.** A company paid S/ 20,000 and was still hit by an explosive (La Republica, 2025). Drivers who stop work are pushed back to work by the same gangs (Infobae, 2026).
- **Orders from prison.** Reports describe inmates profiling victims and sending orders by audio (Andina, 2026; Voz de America).

## Scale (named sources, check dates)

- Ministerio Publico figures cited by La Republica: 125 extortion attacks on transport between August 2024 and December 2025, with 169 victims (93 dead, 76 wounded).
- Peru's 2025 extortion complaints exceeded 26,000 (INEI and Police data as reported by the press; exact counts vary by source).
- Between 2020 and 2025 the police received about 85,000 extortion complaints and 1,470 people were sentenced, about 1.7% (former deputy interior minister Julio Corcuera, reported by Infobae in 2025).
- Eight in ten victims of crime in urban Peru do not report it (INEI, 2026 bulletin, as reported by Pulso27).

## Why reporting falls short today

- Evidence sits on many personal phones and is deleted out of fear.
- Phone numbers are disposable (a chip's useful life is "hours", while a court order to trace one can take months, according to El Comercio, 2025), so each complaint looks isolated.
- A complaint at a police station is forwarded to a specialized unit that exists in only 26 of Lima's 43 districts, and there is no protection for the person reporting before a case is opened (El Comercio, 2024 and 2025).
- Union leaders say complainants' names have leaked; this is an accusation without published evidence (Infobae, 2026). Separately, press and prosecutors documented police officers arrested for extorting from inside a station in Piura (Infobae, 2025).
- What reaches the authorities is usually a set of loose files with no order and no proof of integrity.

## How each fact shaped the Skill

| Fact | Design decision |
|---|---|
| Several gangs extort the same company | Matches are graded and kept separate; the Skill never merges everything into one group |
| Disposable phone numbers | Matching relies on collection accounts, identical files, aliases and demand patterns |
| Same attack video sent to many drivers | An identical file in several member folders is a strong match |
| Messages signed with a gang name | The signature is recorded as an alias indicator |
| Accounts opened by third parties | A shared account is reported as a coincidence, never as proof of who is behind it |
| Paying does not stop threats | The report lists cupos paid next to threats received later, as facts only |
| Threats that mention home, family or schedule | A dedicated "what the extortioner knows" section |
| Infiltration and leaks | Local processing only, pseudonyms by default, the administrator decides who receives a report |
| Weak or slow official response | Hash-verified copies of originals that the company keeps and chooses how to hand over |
| Longer routes face more groups | Incidents are counted per route segment |

## Assumption to state plainly

The Skill assumes a transport company or association keeps a UGREEN AI NAS at its office or depot. This is an assumption about adoption, not an observed fact.

## Source note

Named reports: RPP, Infobae, La Republica, El Comercio, Andina, Caretas, Voz de America and Pulso27, between 2024 and December 2026, plus Ministerio Publico and INEI figures as cited by those outlets. The entrant read these reports and conducted no interviews; statements by interviewees and some figures could not be independently verified. Figures differ between sources and are given with their source.
