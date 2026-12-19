# iOS Design Awards

A design review skill for AI coding agents that support SKILL.md. Audit an iOS app, explore design alternatives, implement approved mockups in SwiftUI or UIKit, and verify each state in the running app.

Suppose the mockup and the app both show a balance and a chart. In the mockup, the balance dominates the screen, its caption fits on one line, and two actions are visible before scrolling. The skill tracks each of those decisions separately so you can see exactly what survived implementation.

This independent project uses the Apple Design Awards as a design reference. Scores reflect the reviewer's judgment. Apple has no role in the assessment.

## Install

On macOS, clone the repository and link the skill folder into the skills directory of your agent. The examples below are for Codex and Claude Code; other agents that read SKILL.md work the same way. These commands assume you have no existing skill with the same name.

```sh
git clone https://github.com/luzanovdm/ios-design-awards.git
cd ios-design-awards

# Codex
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
ln -s "$PWD/skills/ios-design-awards" "${CODEX_HOME:-$HOME/.codex}/skills/ios-design-awards"

# Claude Code
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD/skills/ios-design-awards" "$HOME/.claude/skills/ios-design-awards"
```

Start a new session in your app project. Call the skill by name, for example `$ios-design-awards` in Codex or `/ios-design-awards` in Claude Code. To update the skill, run `git pull --ff-only` in this repository.

## Example prompts

**Audit**

> $ios-design-awards Audit the entire iOS app. You may use one iOS Simulator and build a local Debug version if needed. Use test data. Give me up to 10 product-wide recommendations and up to 20 specific fixes, ranked by impact. Leave the app code unchanged.

**Design plan**

> $ios-design-awards Reconsider the audit recommendations together. Create full-size mockups and prototype the main interaction. Compare each screen with the original and refine weak spots. Stop before implementation.

**Implementation**

> $ios-design-awards Implement the approved plan. Compare every screen and state with the final mockups, fix discrepancies, and show the updated comparisons.

**Verification only**

> $ios-design-awards Compare the implementation with the mockups. Show which design decisions were lost and list any states you couldn't verify. Leave the code unchanged.

## How verification works

The [skill](skills/ios-design-awards/SKILL.md) connects the [audit](skills/ios-design-awards/references/audit.md), [design plan](skills/ios-design-awards/references/design.md), and [implementation review](skills/ios-design-awards/references/transfer.md). A live walkthrough requires the app, Xcode, and iOS Simulator on a Mac. You can also request a focused critique of existing screenshots.

The [local gallery generator](skills/ios-design-awards/scripts/review.py) uses Python 3.9+ and the standard library. It compares the expected inventory with the reviewer's findings and flags missing evidence. The reviewer judges visual fidelity. See [the evidence register](skills/ios-design-awards/references/transfer.md#evidence-register) for sample inputs and the command to run.

Keep screenshots, test data, and reports outside this public skill repository.
