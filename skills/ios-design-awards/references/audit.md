# Visual and UX audit

Identify the audience, primary task, product promise, and first moment the user gets value. Describe the feeling to aim for and three recognizable qualities worth preserving.

## Choose benchmarks

Review [Apple Design Awards](https://developer.apple.com/design/awards/) winners and finalists from the latest three available seasons, the [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/), relevant Apple Design and WWDC sessions, and strong products in the same category. Choose five comparable examples. Cite each source, describe one concrete interaction, explain the lesson, and identify where the comparison breaks down. Disclose unavailable sources.

Choose a primary and secondary category using Apple's current descriptions. Explain what could catch the jury's attention in a short demonstration and where the product falls short. Treat “top 10” as a team ambition. Avoid promises of awards or attributing your scoring system to Apple.

## Walk through the app

Start with the first ten seconds as a newcomer. Which action stands out? How many steps lead to a useful result? Where does the user have to guess? Repeat the main task as an experienced user. Check return paths, interruptions, cancellation, and error recovery.

Work through the inventory in SKILL.md. Include onboarding, sign-in, all sections, infrequent tasks, nested routes, search, input and keyboard, menus, sheets, errors, confirmations, settings, permissions, and payment surfaces where applicable. Tap controls, scroll to the last row, and navigate back. On the same simulator, check light and dark appearance, standard and accessibility Dynamic Type sizes, Reduce Motion, contrast, cues beyond color, focus, and VoiceOver semantics. Report accessibility tree inspection separately from actual screen reader use.

Capture the full screen for each meaningful state. Inspect the images at native resolution. Record scale, device, OS, locale, settings, test data, and revision. Record key transitions and review them in motion and frame by frame. A still image cannot establish haptic quality, real-device performance, or user reactions.

Review the whole screen, each component, then neighboring states. What stands out in one second? What fits before scrolling? Look for competing accents, unnecessary labels, abrupt backgrounds at safe areas, missing photos, and excessive containers. What changes with different data? Which patterns feel carried over from the web? What could disappear without losing meaning? Separate documented guidance, observed defects, taste, and testable hypotheses.

## Deliverables in design-audit/

1. **Verdict.** Give the first impression, overall score, strongest quality, main weakness, three obstacles, two award categories, and what to preserve. Include the five benchmarks.
2. **Scorecard.** Give a current score, target, reasoning, and example for visual design, art direction, typography, composition, color, consistency, navigation, task flows, microinteractions, animation, native conventions, accessibility, copy, originality, emotion, and attention to detail. On the internal 1–10 scale, 5 means average, 7 professional, 8 category leader, 9 finalist quality, and 10 an exceptional reference. Mark unknowns as unverified.
3. **Exactly 10 product-wide recommendations, S01–S10**, ranked by impact. Give each a distinct root cause, affected screens, relevance to the goal, design intent, expected user benefit, reference, effort from S to XL, and priority from P0 to P2.
4. **Exactly 20 specific fixes, F01–F20.** Link each to an S-ID, state, component, screenshot or other evidence, and source file and view when known. Give reproduction steps, the obstacle, the change, the intended look and behavior, rationale, acceptance criteria, priority, and effort. Specify copy, type roles, spacing in points, materials, geometry, gestures, and transitions as appropriate. Separate measurements from proposals. Verify dimensions in code or at a known scale. Fill any shortfall with clearly labeled hypotheses and verification methods. Avoid splitting one defect to meet the count. Keep other observations in the inventory.
5. **Three original interaction ideas.** Cover value, sequence, appearance, motion, feedback, suitable technologies, a memorable detail, risk, and effort. Pick one and explain how it grows from the product's main action.
6. **Implementation sequence.** Address critical issues and accessibility, the design system, main flows, polish, and the signature interaction. Show dependencies and the five highest-return fixes.
7. **Evidence.** Caption the gallery and link flows, recordings, sources, and unverified cases. Plan checks on physical devices.

The audit records problems and candidate solutions. Reconsider them together when designing the final composition. In chat, give the verdict, score, five first actions, and links to the report and gallery.
