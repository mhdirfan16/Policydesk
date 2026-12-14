# Market requirements: PolicyDesk

> Status note: No field interviews or live pilot measurements have been recorded yet. Every numeric target, count, and timeframe below is marked **[ASSUMED]** (to be replaced with **[MEASURED]** figures during discovery and the pilot).

## Problem and current workarounds
Employees need quick answers to everyday internal rules (travel limits, vendor payment approvals, leave, on-call, and IT access). Today they either skim long policy documents across shared folders or message HR, Finance, and IT directly. Those workarounds waste staff time, create repeated questions for support teams, and produce inconsistent answers depending on who replies.

## Users
| User | Who they are | What they need | Current workaround & pain |
| --- | --- | --- | --- |
| Employee | Any staff member looking up a company rule | A short, accurate answer with a clickable source citation they can verify, or an easy way to raise a ticket | Searches scattered policy files or asks colleagues/support and waits |
| Support agent | HR, IT, or Finance staff handling requests | Fewer repetitive policy questions and well-routed tickets with clear context | Answers the same policy questions daily and manually re-routes unclear tickets |
| Administrator | Security, compliance, or ops owner | Strict department/tenant access control, predictable AI spend, and a verifiable audit trail | Cannot see who asked what, which docs were used, or control token costs |

## Alternatives (including doing nothing)
| Option | Strengths | Weaknesses |
| --- | --- | --- |
| Do nothing | Zero build or running cost | Lost employee time and repeat helpdesk interruptions continue |
| Static FAQ page or folder search | Low cost, deterministic behavior | Breaks as policies grow; staff still have to read whole documents |
| Buy an off-the-shelf tool | Fast initial rollout | Ongoing license cost, vendor lock-in, and data-residency or permission mismatches |
| Build PolicyDesk | Enforces department-level access rules before retrieval, cites exact sections, and requires confirmation before creating tickets | Engineering, evaluation, and model hosting costs |

## Product intent
Give signed-in staff short answers with document and section citations strictly from policies they are allowed to read; when no readable policy answers the question, say so without guessing and let the user confirm before creating a routed helpdesk ticket.

## Success measures (pilot targets)
- **Answer quality:** At least **60% [ASSUMED]** of pilot questions receive a correct answer with an accurate document/section citation.
- **Deflection:** Repeat policy questions sent to the helpdesk drop by **30% [ASSUMED]** after **1 month [ASSUMED]** of pilot use (measured against a **2-week [ASSUMED]** pre-pilot baseline).
- **Access isolation:** **0 [ASSUMED target — hard requirement]** answers or cached replies reveal text from a document the asking user is not permitted to read.
- **Pilot scale:** Test with up to **50 users [ASSUMED]** for **1 month [ASSUMED]**, expecting roughly **5 questions per active user per day [ASSUMED]** (`~20%` daily active **[ASSUMED]**).

## Stop conditions (when to pause or cancel)
- Cited answer accuracy stays below **40% [ASSUMED]** after **2 rounds [ASSUMED]** of document cleanup and retrieval fixes.
- **1 or more** cross-department or cross-tenant access leaks occur that cannot be reproduced, fixed, and blocked by an automated test.
- Monthly running cost (model tokens + hosting) exceeds the estimated value of staff time saved over **1 month [ASSUMED]**.

## Top failure risks and cheap tests
1. **Stale or contradictory policy files** cause wrong cited answers -> *Cheap test:* Run **50 golden questions [ASSUMED]** against current docs with **2 domain owners [ASSUMED]** before inviting pilot users.
2. **Staff do not trust AI replies** and still message support -> *Cheap test:* Shadow **5 employees [ASSUMED]** using clickable citations on real questions and count how often they still ping HR/IT.
3. **Permission leaks** expose restricted Finance/HR text -> *Cheap test:* Ask the same restricted question from an unauthorized and an authorized account on every release.

## Discovery interview guide (for 5 staff members [ASSUMED])
Replace **[ASSUMED]** figures above with **[MEASURED]** notes from interviews:
1. Tell me about the last time you needed a company rule. Where did you look first, and who did you message?
2. How many minutes **[MEASURED when logged]** did it take to get an answer you trusted?
3. What would make you trust—or reject—an automated answer with a source link?
