<p align="center"><a href="README.md">Guide</a> · <a href="20-roadmap-1.0.9-proposal.md">1.0.9 proposal</a> · <b>Pilot plan</b> · <a href="22-design-decisions.md">Design decisions</a></p>

# A plan for a pilot with one real bus line

> **This is a plan. Nothing on this page has happened.** No company has been contacted for this project and no real evidence has been processed.

## Who does what

| Role | In the pilot | What they see |
|---|---|---|
| **Company manager** | Owns the NAS, creates one account and one folder per worker, asks for the company report | The company report, with letters instead of names |
| **Each worker** (driver or fare collector) | Decides whether to join; turns on phone backup to their own folder; asks for their own card | Only their own card |
| **A person they trust to approve saves** | Reads each card before clicking “Allow once” | The card being saved |
| **A lawyer or legal clinic** | Reviews consent, data handling and what may be shared with the police | What the company chooses to show |

## Steps

1. **Consent first.** Each worker signs a short consent in plain Spanish that says what is collected, who sees it, that joining is voluntary and that they can leave and have their folder deleted. Under Peru's Law 29733 this is personal and sensitive data, so the consent text is reviewed by a lawyer before the pilot starts.
2. **Setup on the NAS**, using standard NAS features only: the folders, the accounts, the reports folder, and the route file with the stops in order. See [install, test, remove](12-install-test-remove.md).
3. **Two weeks of backup.** Workers' phones back up their chat media to their folders over the depot Wi-Fi, so evidence survives even if a frightened person deletes it.
4. **One card per worker**, then **one company report**, each read by a person before saving.
5. **Ask the people who used it.** Was the card correct? Was anything dangerous in it? Would they take it to the police? What should change?

## What we would measure

The same numbers as in [`NUMBERS.md`](../NUMBERS.md), plus what a test case cannot give: whether the card is correct **in the worker's own judgement**, whether any card exposed a person, how long it took, and whether the company used the report for anything.

## Equipment

The test ran on a **UGREEN NASync iDX6011 Pro** with 64 GB of memory, the model UGREEN lent to finalists. Reviews list it with an Intel Core Ultra 7 255H and 64 GB of LPDDR5X memory ([TechRadar review](https://www.techradar.com/computing/ugreen-nasync-idx6011-pro-nas-review)); its pre-order price was reported as US$1,559 ([Macworld](https://www.macworld.com/article/3023252/why-ugreens-new-idx-nas-is-more-than-storage-and-superior-to-the-cloud.html)). We did not test whether a smaller or cheaper UGREEN AI NAS runs the Skill, so we make no claim about the minimum hardware or the cost for a company.

## When to stop

If any card or report exposes a worker, or if workers say it makes them less safe, the pilot stops.

<p align="right"><a href="22-design-decisions.md">Next: design decisions →</a></p>
