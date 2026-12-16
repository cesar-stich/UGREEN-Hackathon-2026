# The ten Round 1 answers. Limit: 500 English words in total.
ANSWERS = [
 ("1. One sentence: what does the Skill do?",
  "Extortion Case Hub turns the threat audios, screenshots, chats and payment captures bus drivers store on their company's UGREEN AI NAS into hash-verified reports that expose verifiable links between cases, while nothing leaves the NAS."),
 ("2. Target user and problem",
  "Private bus companies in Lima and Callao, each running one fixed route. Gangs charge a daily \"cupo\" per bus and shoot those who refuse. Peru logged 26,585 extortion complaints in 2025; transport leaders say about 80% of 400 companies are extorted, often by several gangs. Threats arrive as WhatsApp audios from disposable numbers; drivers delete them, and police get loose, unverifiable files."),
 ("3. Proposed solution",
  "The Skill orchestrates NAS experts to inventory members' folders, read every item, fingerprint originals and build a driver report for the police complaint; a company report with cross-member matches, escalation levels, cupos paid and incidents per route segment; and an anonymized indicator file other companies can cross-check. It reports coincidences, never conclusions."),
 ("4. Core user flow",
  "Drivers' phones back up chat media to private NAS folders over depot Wi-Fi; after a threatening call they record a voice memo. The manager asks Uliya for the company report. The Skill confirms folders and period, then shows the report with gaps. After platform approval it saves the report and copies originals, verifying checksums."),
 ("5. Substantive difference",
  "Chatbots need victims' evidence uploaded to a cloud; police portals receive complaints but do not connect them. This Skill links cases through what extortioners cannot easily change (collection accounts, identical files, aliases, demand patterns), not disposable numbers, across drivers and, via anonymized indicator files, across companies."),
 ("6. UGREEN AI NAS capabilities and workflow steps",
  "file-agent: inventory, cross-folder duplicates, SHA-256, approved copy (steps 1, 6, 9). photo-agent: OCR, image description (2). knowledge-agent: Spanish transcription, saving, reading indicator files (3, 9, 10). document-agent: cited chat extraction, formal draft (4, 8). security-monitor-agent: optional depot camera events (5). Accounts, permissions and phone backup are native NAS features."),
 ("7. Technical approach",
  "SKILL.md plus seven references. The parent only delegates instructions and passes real results downstream. Inputs: mode, folders, period, optional route file. Reads precede writes; writes need platform approval. All delegation states, empty and partial results are handled. Only the NAS local AI model is used. Reports default to pseudonyms and respect folder permissions."),
 ("8. Current development status",
  "Implemented: full package passing the official checker (0 errors, 0 warnings), with match rules, escalation ladder and synthetic example. Not implemented: nothing has run on a NAS. Pending validation: transcription quality, batching, approval flows, cameras."),
 ("9. Final validation plan",
  "Synthetic five-driver set with planted answers. Core 1: exactly two strong matches (shared account, identical image), none for two unrelated drivers. Core 2: full report, then approved save and copy with every checksum matching its original. Edge: inaudible audio, undated screenshot, ambiguous stop, restricted account; gaps listed, nothing invented, own report only."),
 ("10. Known limitations",
  "No voice or face biometrics. A match suggests, never proves, a link: accounts can be borrowed, numbers spoofed. Slang-heavy Spanish transcription is unverified. Calls and view-once messages are not captured. Hashes support, not replace, official forensics. Drivers must opt in. No external dependencies."),
]
if __name__ == "__main__":
    import re
    tot_ws = tot_re = 0
    for q, a in ANSWERS:
        ws = len(a.split()); rx = len(re.findall(r"[A-Za-z0-9]+(?:[.,'/][A-Za-z0-9]+)*", a))
        tot_ws += ws; tot_re += rx
        print(f"{ws:4d} {rx:4d}  {q}")
    print("TOTAL whitespace-split:", tot_ws, "| strict (hyphens split):", tot_re)
