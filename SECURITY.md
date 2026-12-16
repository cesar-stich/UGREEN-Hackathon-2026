# Security and responsible use

## Reporting a problem

If you find in this repository anything that looks like real personal data (a real name, phone, account, plate, face or address), a credential, or a way to misuse the Skill against the people it is meant to protect, please **open a GitHub issue without including the sensitive data itself**, and say where it is (file and line). It will be removed first and discussed after.

## What this repository contains

- **Synthetic data only.** Every person, phone number, account, plate, address and face in the test case is invented. Any resemblance to real ones is coincidental.
- **No credentials.** No NAS password, token or key is stored here. The NAS used for testing was a temporary environment lent by UGREEN, reset after the testing window.
- **The Skill package is text only**: `SKILL.md` and Markdown references. No scripts, binaries, models or network calls of its own.

## Responsible use of the Skill

- It organises evidence people chose to keep. It is **not** a surveillance or investigation tool, and must not be used to profile anyone.
- A match between cases is a shared fact, **never proof** of who did something. Accounts can be borrowed, files forwarded, numbers spoofed and digits misread.
- Reports are not complaints and have no legal value on their own. The person decides whether to take them to the police.
- In immediate danger, call the police or emergency services first. In Peru, the police emergency number is **105**.
- A real deployment handles personal and sensitive data. In Peru that falls under Law 29733 and needs informed consent and a legal review. See the [threat model](docs/19-threat-model.md).
