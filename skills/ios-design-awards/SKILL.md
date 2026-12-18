---
name: ios-design-awards
description: "Review iOS design and UX against Apple Design Awards finalists. Use for a 10+20 audit, art direction, screen mockups, faithful SwiftUI or UIKit implementation, and state-by-state visual verification. Routine iOS changes do not require this workflow."
---

# iOS Design Awards

Complete the stage the user requested. Write in English unless the user requests another language. Preserve the product's identity. Judge task completion, composition, and execution separately, in that order: a defect in function, data, or trust outranks a visual one. Spend originality on one signature surface that grows from the product's main action, and use platform conventions and shared components everywhere else. If a local usability fix weakens the screen as a whole, explore another solution.

## Choose the stage from the latest request in context

- **Audit** by default. Read [audit.md](references/audit.md). Explore the app and deliver visual evidence, up to 10 product-wide recommendations, and up to 20 specific fixes. Leave app code unchanged.
- **Design plan and mockups** for requests to develop an audit, refine details, or review the work as an art director. Read [design.md](references/design.md). Improve the actual designs and prototypes. Leave app code unchanged.
- **Implementation and verification**. Read [transfer.md](references/transfer.md). Implement only when asked. Carry over every approved decision in scope, including visual polish. For a comparison alone, report findings without edits. For a request to compare and fix, repeat the comparison after corrections.
- **Full cycle** when explicitly requested. Follow all three guides in sequence and continue through the authorized stages. If the request is only for a prompt or handoff, provide just that.

When resuming, recover the original brief, subsequent corrections, permissions, and current targets. Reuse an existing audit when reviewing completed mockups. Keep the full requested scope even when recent discussion focused on one module. Respect requests limited to a specific screen or section.

## Environment and evidence

1. Read applicable AGENTS.md files, design guidelines, brand assets, navigation rules, and shared component contracts. Locate prior audits, plans, galleries, owner decisions, and the implementation. Check the branch, revision, local edits, and build provenance. Protect existing work, reference images, and original captures.
2. For a full visual audit or verification, use **one iPhone Simulator**. Reuse a suitable modern device by UDID throughout the review. Match the target screen dimensions for verification. Change settings sequentially and restore them afterward. Leave other devices alone. Reuse a current build or make an authorized Debug build.
3. The skill grants no permissions. Honor explicit authorization already given for this task, including a direct handoff. When project rules require a request for builds, simulator use, or a local API, group any missing permissions into one question and keep working on independent tasks. Respect requests to finish implementation before launching. If a live run is unavailable, state what you could verify. Installing on a personal iPhone, publishing, starting another session, and changing code each require a corresponding instruction.
4. Follow project limits on machine load and checks. Where agent-slot applies, run each finite heavy iOS job through `agent-slot ios <seconds> -- <command>`. Keep caches enabled. Permission for a visual walkthrough does not cover full test suites or release builds.
5. Before launching, check data isolation, API endpoints, and telemetry. Use a local demo, fixtures, or a dedicated test database. Keep test events out of production through supported controls, preserving release analytics. When needed and authorized, start the local API and create a fresh test account with realistic data. Avoid personal profiles, real invitations, and purchases. Keep secrets and personal information out of artifacts. Give fully synthetic profiles, private messages, assignments, and restricted roles the same attention as other states. Include them in the local gallery and verify visibility rules for each role.
6. Keep audit, design, and review materials separate, for example in design-audit/, design-plan/, and design-review/, following the project conventions. Store large working files outside tracked code. Use relative links, a clear index, and versioned results.

## Maintain one inventory throughout

Track coverage by **screen and state**, including nested surfaces. Verify each individual design decision within that state.

- Before drawing conclusions, reconcile routes, tabs, data and permission branches, modals, editors, details, widgets, component states, prototypes, and plans. Check for gaps in both directions. Top-level navigation and galleries can both omit screens.
- Assign a stable ID to each state. Record reproduction steps, role, data, settings, the one primary action, capabilities to preserve, original, target, and evidence. One mockup can contain several states, and one state can have several revisions. Link the beginning, middle, and end of a transition.
- Cover meaningful variations in the product contract. Consider first and repeat visits, empty, single, typical and maximum counts, long values, duplicate names, media present or absent, loading, errors, retries, missing permissions, cancellation, return, lost connectivity, and input recovery. Distinguish zero, unknown, and unavailable. Skip combinations that cannot affect the result.
- Give every module equal scrutiny. Keep inaccessible states in the inventory with reasons and reproduction paths. Report discovered, observed, designed, implemented, and verified counts separately. Duplicate captures never increase coverage. Keep hard cases in the denominator.
- When handing off, include the original request, current scope, inventory and final frame links, rejected alternatives, decisions, constraints, permissions and their scope, environment, actual revision, open questions, and next action. Recheck the environment. Keep one writer per branch.

Report the requested outcome, the most informative comparisons, coverage as counts out of totals, unresolved differences, and checks needed before release. Distinguish user evidence, live observations, source-code findings, and hypotheses. Scores and recommendations are expert judgment: tie each hypothesis to the metric it should move and the test that would confirm it.
