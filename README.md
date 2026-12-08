# OsdagBridge Project Management

How we plan, track, verify and release our work.

*Written by Nishi Kant Mandal · December 2026*

**The board:** [github.com/orgs/osdagbridge/projects/3](https://github.com/orgs/osdagbridge/projects/3)

If you're new to OsdagBridge, or new to working with a project board, read this once from start to finish, then keep it open next to the board. Short on time? Read [Using the board](#using-the-board) and the [cheat sheet](#cheat-sheet). That covers most of what you'll do day to day.

**Contents:** [Why we track work](#why-we-track-work-this-way) · [The words you'll hear](#the-words-youll-hear) · [Repositories](#our-repositories-and-our-one-board) · [Teams and workstreams](#teams-workstreams-and-epics) · [Types and labels](#issue-types-and-labels) · [Bugs and safety](#bugs-severity-and-engineering-safety) · [Who does what](#who-does-what) · [Using the board](#using-the-board) · [Reporting an issue](#reporting-an-issue) · [Life of an issue](#the-life-of-one-issue) · [Pull requests](#pull-requests) · [Evidence](#verification-evidence) · [Ready and Done](#ready-and-done) · [Sprints](#the-fortnightly-sprint) · [Releases](#monthly-releases) · [Joining and leaving](#joining-and-leaving) · [Cheat sheet](#cheat-sheet)

---

## Why we track work this way

OsdagBridge is real engineering software. It analyses and designs steel bridges, and people use its numbers to make decisions about real structures. Many people work on it at the same time, across a core library, a desktop app, a web app and a website.

For a long time our work lived in one long list of GitHub issues. You couldn't tell a wrong-answer bug from a typo, who was working on what, or which issues had to be finished before a release. Nobody did anything wrong. Every growing project ends up like that unless something organises the incoming work.

The goal isn't to make anyone work faster. It comes down to four things:

- **Nothing gets lost.** Every new report is sorted the same way.
- **One owner per piece of work.** "Someone should look at this" becomes "you are looking at this."
- **Proof, not just code.** A wrong number can mean an unsafe bridge. We need to show a result is right, not just that the code runs.
- **Honest releases.** We only claim what we have actually checked.

## The words you'll hear

| Word | Meaning |
|---|---|
| **Issue** | One piece of work on GitHub: a bug, a feature, or something as small as "rename this button". |
| **Epic** | A big goal with a clear finish line, like "Verify all supported main girder design checks". It's made of many smaller issues. |
| **Sub-issue** | A smaller issue inside a bigger one. GitHub shows the parent's progress automatically. |
| **Team** | The group of people responsible for an issue. Every issue belongs to one team. |
| **Workstream** | A permanent technical area, such as Steel Design or CLI. It never finishes. |
| **Backlog** | Accepted work we haven't started yet, most important first. It's a queue, not a graveyard. |
| **Sprint** | A fixed two-week window. We pick a realistic amount of work at the start and look back at the end. |
| **Triage** | The first look at a new issue: what kind it is, how bad, which team, how urgent. |
| **Severity** | How bad a bug is, on its own (S1 to S4). |
| **Priority** | How soon we deal with it, given everything else (Urgent, High, Medium, Low). |
| **Size / Estimate** | A rough bucket (XS to XL) and the expected hours. Leads plan sprints in hours. |
| **Verification** | Checking that a result matches the design code and an independent reference. |
| **Release** | A published version, such as v1.4.0. We plan one a month. |

## Our repositories and our one board

All repositories feed one shared board.

| Repository | What lives there |
|---|---|
| [OsdagBridge-Core](https://github.com/osdagbridge/OsdagBridge-Core) | Modelling, loading, analysis engine, design, optimisation, results, CLI |
| [OsdagBridge-Desktop](https://github.com/osdagbridge/OsdagBridge-Desktop) | Desktop application, CAD and visualisation |
| [OsdagBridge-Web](https://github.com/osdagbridge/OsdagBridge-Web) | Web application and API |
| [osdagbridge.github.io](https://github.com/osdagbridge/osdagbridge.github.io) | Website and documentation |
| OsdagBridge-Project-Management (this one) | Epics that span repositories, release records and this handbook. Leads maintain it. |

**Which repository should my issue go in?** The one whose code needs to change. If the desktop app shows a wrong moment because Core calculates it wrongly, file it in Core.

The analysis engine (built on OpenSeesPy) is now part of Core. Please don't use the old Setu or OspGrillage names in new issues.

## Teams, workstreams and epics

Every issue has exactly one **Team** and one **Workstream**. Leads set both at triage.

| Team | Workstreams |
|---|---|
| Structural Modelling & Analysis | Structural Modelling · Loading & Load Combinations · Structural Analysis Engine |
| Structural Design & Optimisation | Codal Requirements & DDCL · Steel Design · Concrete Design · Composite Design · Design Optimisation |
| 3D CAD & BIM | 3D Geometry Generation · 3D Viewer & Interaction · CAD & BIM Export |
| Desktop UI & 2D Graphics | Desktop UI & UX · Dynamic 2D Drawings & Previews |
| Results & Engineering Plots | Results Processing & Presentation · Engineering Plots |
| Report Generation | Engineering Reports |
| Core Architecture & CLI | Core Architecture & Integration · Data Management & Persistence · CLI |
| Web Development | Web Frontend · Backend & API · Web Visualisation |
| Testing & Engineering Verification | Software Testing · Engineering Verification & Validation |
| Packaging & Release Engineering | Packaging & Installation · CI/CD & Release Management |
| Website & Documentation | Website · Documentation & Training |

**Epics** live in this repository. Each has an owner, measurable acceptance criteria and target dates. Issues in Core, Desktop or Web are linked to their epic as sub-issues. The live list is the **Epics** view on the board.

## Issue types and labels

**Type** is what kind of work it is, set from the issue's sidebar:

| Type | Use it for |
|---|---|
| Bug | Something behaves incorrectly |
| Feature | New functionality, or an improvement |
| Task | Implementation, maintenance or refactoring with no visible behaviour change |
| Spike | A time-boxed investigation that ends in a decision, not code |
| Test | Adding tests or verification cases |
| Documentation | Manuals, website pages, tutorials |
| Epic | Created by leads |

**Area labels** start with `area:`. Add one for each part of the product the issue touches; two or three is normal.

| Group | Labels |
|---|---|
| Engineering | requirements, modelling, loading, analysis-engine, design-core, deck, connections, optimisation |
| Data and results | input-data, units, results, reports, boq, export, ifc |
| Visualisation | cad, plots, drawings |
| Interfaces | desktop-ui, web-ui, api, cli |
| Quality | architecture, performance, memory-stability, testing, ci-cd, packaging, security |
| Management | docs, website, verification, training, project-management |

**Special labels:** `engineering-safety` (the result could be unsafe, see below) · `release-blocker` (leads only) · `needs-repro` / `needs-information` · `good-first-issue` / `help-wanted` · `duplicate` / `wontfix`.

## Bugs, severity and engineering safety

In our software, a wrong number that looks right is far worse than a crash.

| Severity | What it means | We look at it |
|---|---|---|
| S1 Critical | Wrong or unsafe engineering results, lost data, security problem, or unusable | Same day, contained immediately |
| S2 Major | A main feature is broken with no reasonable workaround | Within 2 working days |
| S3 Minor | A limited error, or a workaround exists | Within 5 working days |
| S4 Cosmetic | Appearance, layout or wording | At the next grooming |

These are times to look and contain, not deadlines to fix. A careful fix to a calculation takes as long as it takes.

**When a result might be unsafe** (a moment that's too low, a check that passes when it should fail):

1. Add the `engineering-safety` label.
2. Tell the Engineering Lead the same day.
3. Write down exactly which inputs and which version produce it.

Containment comes before the fix: we may warn users, disable the feature or pull a release. A disclaimer is never enough on its own.

**Security problems** never go in a public issue. Use the repository's **Security → Report a vulnerability**.

## Who does what

These are roles, not job titles, and one person often holds several. One rule never bends: **the person who verifies a piece of work is never the person who wrote it.**

| Role | Responsible for |
|---|---|
| Project Lead | Roadmap, priorities and the final release decision |
| Technical Lead | Architecture and code quality |
| Engineering Lead | Engineering correctness and code compliance |
| Team Lead | Triage, assigning and reviewing work within their team |
| Release Manager | Packaging and publishing releases |
| Triage Coordinator | Sorting new issues every day (rotates among leads) |
| Contributor / Intern | Delivering assigned work, with evidence |

| You change | Leads change |
|---|---|
| Status of your own items | Team, Priority, Severity, Workstream |
| Size and Estimate on issues you'll take | Sprint and Assignee |
| Area labels, sub-issue and blocker links | Moving an issue to Done (the verifier does this) |

GitHub can't lock individual fields, so technically you can edit everything. Please don't. If you think a priority or assignment is wrong, say so in a comment.

## Using the board

Open [the board](https://github.com/orgs/osdagbridge/projects/3). The tabs along the top are **views**: the same issues, filtered for different jobs.

| View | Use it to |
|---|---|
| **Board** | See cards in columns by Status. Use the **Team** panel on the left to see one team. |
| **My Work** | Everything assigned to you that isn't finished. This is your home page. |
| **Current Sprint** | What everyone has this fortnight, one row per person |
| **Team Queue** | Ready work nobody has been given yet. Leads assign from here. |
| **Backlog** | Accepted work, most urgent first. Used at sprint planning. |
| **Epics** | Each epic with its issues underneath |
| **Triage** | New issues waiting to be sorted |
| **QA / Verify** | Merged work waiting for an independent check |

**To see only your team:** in Board, Current Sprint, Team Queue, Backlog or QA / Verify, click your team's name in the panel on the left. You can also type `team:"Web Development"` in the filter bar.

If you change a view's filter and **save** it, you change it for everyone. To narrow things down for yourself, type in the filter bar and don't save.

**Your first day:** open My Work. If it's empty, that's normal: your lead assigns your first issue at sprint planning. Meanwhile, look at issues labelled `good-first-issue`. Click any card to see its fields, parent epic, sub-issues and linked pull requests.

## Reporting an issue

1. **Search first**, open and closed. If it's already reported, add your details there.
2. **Pick the repository** whose code needs to change.
3. Click **New issue**, choose a template, and fill in every field.
4. Submit it. It lands on the board in **Triage** automatically.

A good bug report:

| Field | Example |
|---|---|
| Version | OsdagBridge Desktop 1.3.2 |
| Environment | Windows 11, conda installer |
| Input | Attach the actual input file, not a screenshot |
| Steps | 1. Open the file. 2. Click Design. 3. Open Girder Results. |
| Expected | Design moment matches the hand calculation (≈ 4,250 kNm) |
| Actual | 3,100 kNm is shown, and the flexure check passes |
| Evidence | Screenshot, log file or hand calculation |

Write it for someone who has never seen your screen. If they can reproduce it in five minutes from your description, it's a good report.

## The life of one issue

**Triage → Backlog → Ready → In Progress → In Review → QA / Verify → Done**, plus **Blocked**.

| Status | Set by | Meaning |
|---|---|---|
| Triage | Automatic | New, waiting to be classified |
| Backlog | Lead | Accepted, not ready or not scheduled yet |
| Ready | Lead | Scoped, sized and assigned; can go into a sprint |
| In Progress | You | You've started |
| In Review | You | Your pull request is open and a reviewer is asked |
| QA / Verify | You | All PRs merged and evidence posted; waiting for an independent check |
| Done | Verifier | Checked by someone else. The issue closes automatically. |
| Blocked | You | Something outside your control is in the way |

To drop an issue, the lead closes it as **Not planned** with a reason.

**Merging isn't the finish line.** When your PR is merged, the issue goes to QA / Verify, not Done. Merged means the code is in. Done means someone else confirmed it's right. Released means users have it. Three different moments.

**When you're blocked**, move the card to Blocked and comment:

```
Blocked:   what is stopping me
Waiting on: #123 / person
Next step: what happens once it's unblocked
Check again on: 14 Jan
```

**When review or QA finds a problem**, the card goes back to In Progress. That's normal. Fix it on the same branch and move it forward again.

## Pull requests

1. Branch from `dev` (or fork). Name the branch after the issue: `fix/123-girder-moment`.
2. Work in small commits. Run `pytest` and add tests for your change.
3. Open the PR against `dev` and fill in the template.
4. Link the issue with **`Refs #123`**. Never write "Fixes #123": GitHub would close the issue on merge and skip QA.
5. Move the issue to **In Review** and request your lead as reviewer.
6. Wait for CI. A PR that changes a calculation also needs an engineering review.
7. Answer review comments by pushing to the same branch.
8. Once every PR is merged, post your evidence and move the issue to **QA / Verify**.

## Verification evidence

Before an issue can be Done, someone else has to be convinced your result is right. Make that easy. Post this on the issue before moving it to QA / Verify:

```
### Verification evidence
Requirement / clause: IRC xx:yyyy, cl. …   (or n/a)
Input file:           attached
Reference:            hand calculation / published example / independent tool
Result vs reference:  …  (difference …%, tolerance …%)
Tests added:          tests/…::test_…
Commit:               <sha>
```

Good references: a hand calculation (ideally checked by someone else), a worked example from a code commentary or textbook, or an independent tool used together with one of those. "It matches MIDAS" isn't enough on its own; two programs can be wrong in the same way.

Not every issue needs engineering evidence. A UI fix needs a before-and-after screenshot, a docs change a link to the rendered page, a refactor proof that tests pass and results haven't changed.

## Ready and Done

| Ready: before a lead puts it in a sprint | Done: before the verifier closes it |
|---|---|
| Scope is clear, acceptance criteria measurable | Acceptance criteria met |
| Type, Team, Priority and labels set (Severity for bugs) | All PRs reviewed and merged, CI passed |
| One person assigned | Tests added or updated |
| Linked to its epic, dependencies linked | Evidence posted and independently verified |
| Size and Estimate filled in | Docs or changelog updated if needed |

"Ready" means everyone knows what done looks like. "Done" means someone other than you agrees it looks like that.

## The fortnightly sprint

Sprints run two weeks, Monday to Sunday. **Sprint 01 starts Monday 21 December 2026.** Nobody is expected to work weekends.

| When | What happens | What you do |
|---|---|---|
| First Monday | Sprint planning | Say how many hours you have; pick up your assignments |
| Every working day | Short written update | Done, next, blockers |
| Second Monday | Mid-sprint check | Flag anything at risk |
| Second Friday | Review and retro | Show what you finished, say what slowed you down |

| Size | Roughly | | Size | Roughly |
|---|---|---|---|---|
| XS | up to 2 hours | | L | up to a week |
| S | up to a day | | XL | too big: split it |
| M | up to 3 days | | | |

Leads fill a sprint to about three quarters of everyone's hours. The rest is for bugs and surprises.

- Keep **one** main item In Progress. Finish before you start something new.
- Leads assign work. If an unassigned issue interests you, comment "I'd like to take this".
- Don't change the Sprint field yourself. If something won't fit, tell your lead early.
- Unfinished work carries over. We never stretch a sprint.
- Urgent surprise work goes on the board like everything else.

We look at how the team is doing, never at how individuals rank.

## Monthly releases

One release window a month, on the first working Monday. The first is **4 January 2027**. If a release doesn't pass its checks, we delay it or narrow it. We never ship anyway.

**Planned → Feature freeze (a week before) → Release candidate → Go / no-go → Released**

A release needs:

- No open S1, `engineering-safety` or `release-blocker` issues in its scope
- Independent engineering verification of everything it claims
- All tests and CI passed, and installation tested
- Release notes, downloads and website matching what was actually approved

Your issue's **Target Release** field shows which month it's aimed at. Done and Released are separate: an issue can be Done well before it ships.

## Joining and leaving

Many of us are interns who come and go each semester. The board is built for that: work belongs to a **team**, and the person on it can change.

**Before you leave:** push any half-done work as a draft PR, and leave a handover comment on each open issue: what's done, what's left, anything tricky. Your lead moves the issue back to Ready for the next person.

**When you join or come back:** your lead adds you to your team. Start from My Work, or from your team's Ready issues.

## Cheat sheet

| Every working day | Moving your card |
|---|---|
| Open **My Work** | Started → In Progress |
| Check every Status is right | PR open → In Review |
| Post your update: done, next, blockers | Merged + evidence → QA / Verify |
| | Stuck → Blocked, with a comment |
| | **Never move your own card to Done** |

| Reporting | Pull requests |
|---|---|
| Search first | Branch from `dev` |
| Repository whose code changes | `Refs #123`, never "Fixes" |
| Use a template, attach the input file | CI passes, tests added |
| | Calculation changes need engineering review |

| Possible unsafe result | Leave these to your lead |
|---|---|
| Add `engineering-safety` | Team, Priority, Severity, Workstream |
| Tell the Engineering Lead today | Sprint and Assignee |
| Contain first, fix second | |

**Merged ≠ Done ≠ Released**

---

Questions go to your Team Lead. If something here is wrong or out of date, open an issue in this repository.
