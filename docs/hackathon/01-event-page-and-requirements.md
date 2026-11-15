# 01 — Event page, requirements, prizes, FAQ (UGREEN Hackathon 2026 on AI NAS)

Source: Devpost event page (ugreenhackathon.devpost.com). Tagline: **"Bring Your Skills to UGOS"**.
If anything here conflicts with `02-official-rules.md`, the Official Rules prevail.

## 1. Snapshot

| Item | Detail |
|---|---|
| Name | UGREEN Hackathon 2026 on AI NAS |
| Format | Online, public |
| Cash | $46,000 |
| Participants (when captured) | 2,650 |
| Host | UGREEN (America UGREEN Limited) |
| Themes | Lifehacks, Machine Learning/AI, Productivity |
| Deadline shown on page | **16 Nov 2026, 2:45 am GMT-5** (= 15 Nov 2026, 11:45 pm PT) — "about 16 hours to deadline" when captured |
| Who can participate | Above legal age of majority in country of residence; companies/professional organizations excluded; specific countries/territories excluded |

## 2. Pitch (from the event page)
- UGREEN is opening AI NAS to developers through **UGOS** and **Skills Hub**.
- Powered by **UGOS**, UGREEN's own Linux-based OS, UGREEN AI NAS brings local storage, computing and AI capabilities together in one platform. UGOS keeps data secure, helps find/organize files and get more done with AI.
- With the **UGOS Skill Creation Tool** and your preferred AI assistant, you create custom Skills that use supported NAS capabilities to organize files, find information and automate everyday tasks. **UGREEN Skills Hub** lets developers explore ideas and expand what AI NAS can do.
- Developer resources + technical support, prizes, exposure through UGREEN, possible future collaboration.
- **No UGREEN NAS required to enter.** Finalists get free access to a UGREEN AI NAS **iDX6011 Pro** environment for final development, testing and validation.

## 3. The two rounds

### Round 1 (open to all)
Share your idea and an early build of your Skill. No NAS needed. Download the **UGREEN Skill Developer Package**, then submit a short **PDF** and a **Pre-test Skill Package (ZIP)**.

### Round 2 (Finalists only)
UGREEN selects **up to 30 Finalists**. Each gets **one assigned testing day** of free remote access to a real UGREEN AI NAS to install, test and polish. Finalists submit the final Skill and a short demo video to compete for the $46,000.

## 4. Get started (as listed)
- Get to know UGREEN AI NAS.
- Join the UGREEN Community (find teammates, compare approaches, get help, official news, resources, perks): https://community.ugreen.com/nas/?utm_source=Devpost&utm_medium=hackathon&utm_campaign=glo
- Download the **UGREEN Skill Developer Package** — has the tools and technical docs. **You must use this package to build your Skill.** https://ai.ugreen.com/pages/hackathon-starter-kit
- Brush up on: Python or JavaScript/TypeScript, Linux and Docker, AI agent and tool design, file or media processing.

## 5. Why participate
- Compete for $46,000 cash; five winners share the pool, including two Most Creative awards.
- No NAS needed to start.
- Test on real hardware for free (one assigned day on UGREEN AI NAS iDX6011 Pro).
- Choose from four tracks: work automation, personal memories, creative media, or your own original idea.
- Connect with the UGREEN team.

## 6. What to build
Build an AI Skill that runs on UGREEN AI NAS, using the Skill Developer Package and its technical docs. Choose ONE track:

1. **Automate Your Workflow** — AI Skill that uses authorized NAS files and data, plus the file, document, knowledge and system capabilities provided for the Hackathon, to organize content, extract information, generate summaries and streamline repetitive tasks. (Rules tagline: "Turn repetitive work into executable AI workflows.")
2. **Bring Memories to Life** — AI Skill that works with authorized photos, videos and documents stored on UGREEN AI NAS to organize or search content, extract text, generate summaries or create albums. (Tagline: "Make family content and digital memories easier to find and enjoy.")
3. **Unleash Your Creativity** — AI Skill that helps photographers, editors, designers and other content creators search, tag, select, organize and review media stored on UGREEN AI NAS, making creative preparation faster. (Tagline: "Turn your media library into a starting point for creativity.")
4. **Open Innovation** — Go beyond the tracks: combine NAS, AI, media, file and knowledge capabilities to build an original AI Skill that addresses a real user need and runs on UGREEN AI NAS.

Tracks only help judges understand the idea; **all prizes are open to every track**.

## 7. Round 1 submission (deadline: Sunday 15 Nov 2026, 11:45 pm PT)
Submit on the Hackathon website. No NAS, no code repo link, no demo video required.

### 7.1 Project Proposal (PDF)
- Separate PDF file, **no larger than 1 MB**.
- Must address the **ten items** below in **no more than 500 English words in total**:
  1. What does your Skill do? (one sentence)
  2. Who is your target user, and what is their problem?
  3. What is your solution?
  4. What is the main user flow?
  5. How is your idea different from existing tools or common AI solutions?
  6. Which UGREEN AI NAS features does your Skill use, and at which step?
  7. What is your technical approach? (planned Skill workflow, supported NAS CLI capabilities, expert agent orchestration, required inputs, permissions, AI model choices, data handling, as applicable)
  8. What have you built so far? What is not built yet? What still needs testing on a NAS?
  9. How will you test your Skill if you become a Finalist? Name **two core test cases and one edge case**.
  10. What are the known limits, risks, or outside dependencies of your Skill?
- Any third-party components must be identified, including their sources and applicable licenses.
- Excluded from the 500-word limit: team consent declarations, member names, electronic signatures, third-party license information.

### 7.2 Pre-test Skill Package (ZIP)
Follow the official **Uliya Skill Development Standard**:
- `SKILL.md` (**required**): describe user goal, required inputs, supported CLI capabilities, expert agent orchestration workflow, completion/failure handling. Frontmatter: `name` (lowercase, hyphenated, 2–64 chars) and `description` (max 1,024 chars).
- `references/` (optional): supporting Markdown files, **each directly linked from SKILL.md**.
- In SKILL.md or linked references, **disclose**: third-party components and open-source libraries (sources + licenses), the principal functionality developed for this Hackathon, and AI tools used and their principal uses.
- Limits: ZIP and uncompressed package each **≤ 10 MB**; **≤ 1 MB per file**; **≤ 100 files**.
- **Prohibited**: separate manifests, scripts, executables, binaries, other unsupported files.
- Use placeholders in configuration examples; **no real credentials, personal data or API keys**.
- The package need not be fully installable or operational on UGREEN AI NAS in Round 1. Local test results optional.
- You may build on an idea conceived before the Hackathon, but the submitted Skill and its core workflow must be **newly developed during the Hackathon**. Do not reuse previously developed Skills or submission materials.

## 8. Round 2 (Finalists only)
- UGREEN invites up to 30 Finalists **by email on November 21**. Each gets a private submission link and **one assigned day** of remote NAS access between **Nov 22 and Nov 28**. For teams, login details go to the team Representative only.
- Submit via private link by **Monday, Nov 30, 2026, 11:45 pm PT**:
  - **Final Skill Package**: final version of the same Skill as one ZIP, same standard/structure/limits/disclosures. Must operate on the assigned NAS.
  - **Demo video**: public YouTube link, **≤ 3 minutes**, English narration or complete English subtitles. Record the Skill operating on the assigned NAS during the assigned testing day; show core workflow, key capabilities, actual results.
- **Do not delete Round 1 materials.**

## 9. Prizes
| Prize | Amount | Winners | Notes |
|---|---|---|---|
| Grand Prize | $20,000 cash | 1 | |
| Second Place | $10,000 cash | 1 | |
| Third Place | $6,000 cash | 1 | |
| Most Creative | $5,000 cash | 2 | Based on highest scores for the Innovation & Differentiation criterion |

Devpost achievements possible: First online hackathon, X Hackathons level 1, Hackathon Winner level 1, Generalist.

## 10. Judging criteria (equal weight)
- **User Value** — clear user problem; clear workflow, useful feedback, real result.
- **Innovation & Differentiation** — new function, interaction or workflow different from common AI tools/existing solutions.
- **Technical Quality** — core and repeat-use cases work; handles errors and edge cases; manages data, permissions, credentials, outside services, versions; docs/dependencies support install, setup, removal and testing.
- **AI NAS Fit & Validation** — NAS features add real value; uses NAS resources well.

Judges: "A panel of qualified judges."

## 11. Tools and technologies
- **UGREEN Skill Developer Package** (required): https://ai.ugreen.com/pages/hackathon-starter-kit
- UGREEN AI NAS: https://ai.us.ugreen.com/3xNZ5C
- UGOS: https://ai.ugreen.com/pages/operating-system
- UGREEN Skills Hub: https://skills.ugreen.com/skill-hub/

## 12. Community and support
- UGREEN NAS Community: https://community.ugreen.com/nas/
- Technical support: **nas-support@ugreen.com** or sign-in support ticket https://web.ugnas.com/account/login/#/login. Product suggestions are forwarded to the product team.

## 13. Helpful skills
Python or JS/TS; Linux (Debian 12) and Docker; LLM/AI agent tools, prompt and tool design, REST APIs; file/media/document processing (OCR, metadata, search); Vue or React.

## 14. NAS access for Finalists
- One assigned testing day on **UGREEN AI NAS iDX6011 Pro (64GB)**, between Nov 22 and Nov 28. UGREEN emails login details, testing date, setup steps. No purchase or application needed.
- Use the NAS only to install, test and record the Skill for this Hackathon.

## 15. FAQ (full)
- **Need a UGREEN NAS to enter?** No. Round 1 needs the Skill Developer Package, PDF and ZIP. Finalists get remote access in Round 2.
- **How does it work?** Round 1: build, submit PDF + Pre-test ZIP by Nov 15. Round 1 judging: UGREEN checks rules compliance, judges score eligible projects, up to 30 Finalists. Round 2: private link + NAS login, one testing day, submit final Skill + video by Nov 30. Round 2 judging: judges score Finalists and choose winners.
- **Teams?** Yes, up to three people; choose one Representative to submit.
- **Project started before the Hackathon?** Idea may predate; Skill and core workflow must be newly developed during the Hackathon; no reuse of earlier Skills/materials. Properly authorized third-party tools/resources allowed subject to technical requirements and licenses.
- **How much code for Round 1?** Must meet file-structure/technical requirements; need not be installable/operational on NAS; local test results optional.
- **Edit after deadline?** You may edit before the deadline. After a deadline keep that round's materials unchanged except as expressly permitted. Finalists may keep developing the same Skill for Round 2 but must retain original Round 1 materials.
- **Which track?** The one that best fits; tracks help judges; all prizes open to every track.
- **Demo video content?** Public YouTube, ≤ 3 min, English narration or complete English subtitles, Skill operating on assigned NAS on assigned day: core workflow, key capabilities, actual results. Focused and concise.
- **Can I use AI tools?** Yes. **List every AI tool used and how** in disclosures. UGREEN advice: "be human where it counts" — many projects sound the same because AI wrote them.
  - Great uses for AI: help write/debug code; speed up repetitive tasks; check spelling/grammar; add subtitles or voiceover to the demo video.
  - Skip AI for: **naming your project; writing your text description and PDF answers; coming up with your core idea.**
- **Must submission be English?** Yes, all materials; videos need English narration or complete English subtitles.
- **Where to get help?** Community; nas-support@ugreen.com; support ticket.
- **Can my Skill send data to outside services?** May transmit data to **cloud AI services supported by Uliya** when necessary for AI processing, subject to platform permissions and data security requirements. Use **synthetic or appropriately anonymized test data**. **Do not send** real personal/private/confidential information, sensitive NAS files, account credentials or API keys to external services. **Unauthorized external transfers, direct calls to unsupported third-party APIs and attempts to bypass platform security controls are prohibited.** Identify external services and data flows in the Proposal; comply with third-party terms and licenses.
