# Case report format

Back to [SKILL.md](../SKILL.md). Every value in a report must come from a delegation result. Write "unreadable", "undated", "inaudible" or "uncertain" instead of guessing.

## Indicator normalization

Normalize only for comparison; always show the value exactly as it appeared in the source next to the normalized form.

- Phone numbers: keep digits only and drop a leading Peru country code 51, so "+51 999 000 111" and "999000111" compare as equal.
- Bank accounts, interbank codes and wallet numbers: digits only.
- Aliases and group names: lowercase, no accents, no extra spaces.
- Amounts: number plus currency as printed (S/, soles, USD). Never add different currencies.
- Places: stop and street names as written; map to the route file only with the rules in [Cross-case rules](cross-case-rules.md).

Member identity data (their own phone numbers, ID numbers, the plates of their own buses) is never treated as an indicator.

Pseudonyms: when the report uses pseudonyms, replace every member folder name with the member label everywhere, including the paths shown in the evidence index (for example "Member B/IMG-20261005-WA0003.jpg"), because folder names often contain real names. The real paths are used only inside delegations. Inside quotes, sender names of exported chats and image descriptions, also replace:

- the first name or full name of a member with the member label in brackets: "[Member C], contesta el teléfono";
- the name of a member's relative with the relationship in brackets: "[son of Member C]";
- the name of a school, institute or workplace of a relative, and any home address, with "[withheld]".

Nothing else in a quote changes, and the original files keep the full text for the police. A driver report requested by the member about themselves keeps these details, because the member and the police need them for protection.

Quotes stay verbatim in the language of the source. When the user writes in another language, add a short translation in brackets after each quote, for example: "mañana pasamos por tu casa" [tomorrow we will come by your house].

Boilerplate is not content: the fixed labels of a payment app, the encryption notice at the top of an exported chat, and the "SYNTHETIC TEST" mark of test data are never treated as phrases or indicators.

## 1. Driver report

1. Header: member label, period covered, folders processed, generated on, "Built from files stored on the NAS; not a police record."
2. Summary: number of incidents, first and last date, current escalation level with its justification, total cupos paid per currency.
3. Timeline: one row per incident, sorted by time. Columns: date and time (as printed, or file time marked as such), channel (voice note, chat, screenshot, photo, call memo, camera), verbatim excerpt, demand (amount, frequency, deadline), source file.
4. Indicators table: type, value as written, normalized value, first seen, last seen, source files.
5. What the extortioner knows: each personal detail mentioned (bus plate, route, schedule, family names, home address, school) with the source file. This is for the member's safety planning and for the police.
6. Cupos paid: one row per readable payment capture (date, amount, currency, destination as written, source file). Unreadable captures are listed but not summed. Payments mentioned only in a chat, a memo or a document are listed as "stated, not verified" and not summed.
7. Payments and what followed: for each readable payment, the threats, attacks or deaths recorded after it, as dated facts ("paid S/ 140 on 16 Nov; note left at the depot on 23 Nov").
8. Evidence index: file name, member folder (or member label), type, size, original times, media metadata when present, SHA-256.
9. Gaps: unreadable, undated, inaudible, failed or inaccessible items, each with the documentation step that would close it. Allowed steps are only about keeping and documenting evidence: export the whole chat with its media from the phone, keep the original file instead of a forwarded copy, write down the date from memory and mark it as a member statement, back up the file to the NAS today. Never suggest contacting, paying, negotiating with or confronting anyone, and never suggest deleting anything.

## 2. Company report

1. Header and scope: folders and members included, members shown by pseudonym unless the user chose real names, period, generated on.
2. Overview: members affected, incidents, distinct phone numbers seen, distinct collection accounts seen, total cupos paid per currency.
3. Escalation board: one line per member with level, date reached and justifying quote or image description.
4. Cross-member matches: grouped by strength as defined in [Cross-case rules](cross-case-rules.md), each with the members, the shared value and the source file of every occurrence.
5. Alias profiles: one row per alias or group name, with the phone numbers, accounts or wallets and demand patterns found in files signed with it, the members whose files carry it, and the first and last date seen with their source files. A number or account that appears under more than one alias is repeated under each, with a note that it is shared. Numbers and accounts that no signed file ties to an alias are listed apart as "unattributed". Show how long each value was in use, never a conclusion about who is behind an alias; a phone number that changes while an account stays the same is reported as that fact.
6. Route segments: incidents per segment between consecutive stops of the route file, each event counted once with all its source files; places named only in threats and uncertain locations listed apart.
7. Payments and what followed, for the whole company.
8. Per-member driver report sections 3 to 6, condensed.
9. Combined evidence index and gaps.
10. Saved outputs, when Steps 9 and 11 ran: report path, copy folder with the checksum result, custody manifest path, tag names and counts, album name and count, Word copy path.
11. Closing statement: "Matches are verifiable coincidences between files. They do not establish that incidents are connected or who is responsible; that assessment belongs to the police and the prosecutor."

## 3. Indicator exchange file

Markdown, safe to hand to another company:

- Header: "Anonymized extortion indicator file", issuing company label chosen by the user, period, generated on.
- Collection accounts and wallet numbers (normalized).
- SHA-256 of threat files (images, audios, videos) received by members.
- Aliases and group names (normalized) and distinctive phrases (verbatim, at most 12 words each).
- Demand patterns: amount, frequency and payment day.
- Route segments with incident counts (stop names only).
- Phone numbers used by the extortioners, marked "low reliability: disposable numbers".

Never include member names or numbers, plates of member buses, file paths or file contents.

## 4. Integrity check result

Shown after Step 12. Header: the folder checked, the manifest it used and the number of rows. Then one line per count: copies unchanged, copies changed, copies missing, files in the folder that are not in the manifest, originals unchanged, changed or not found. For every difference give the path, the recorded SHA-256 and the current SHA-256 (or "not found"). Close with: "A difference shows that a file is not what was recorded. It does not show who changed it or why." When everything matches, say so in one line and list nothing else.
