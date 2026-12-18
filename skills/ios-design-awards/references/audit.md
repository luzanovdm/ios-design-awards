# Visual and UX audit

Identify the audience, primary task, product promise, and first moment the user gets value. Name the one metric that shows the primary task succeeds, such as activation, task completion, or week-one retention. Describe the feeling to aim for and three recognizable qualities worth preserving. Name the signature surface: the one place, grown from the main action, where custom design earns its cost.

## Choose benchmarks

Review [Apple Design Awards](https://developer.apple.com/design/awards/) winners and finalists from the latest three available seasons, the [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/), relevant Apple Design and WWDC sessions, and strong products in the same category. Use Apple's current design principles as review lenses; as of [WWDC26](https://developer.apple.com/videos/play/wwdc2026/250) they are purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, and delight. Delight results from the others, not from decoration.

Choose five comparable examples. Include at least two everyday leaders that the audience already opens daily: users arrive with habits formed in those apps. Many award finalists are games or showcase apps, so treat them as the bar for execution, not as templates. Cite each source, describe one concrete interaction, explain the lesson, and identify where the comparison breaks down. Disclose unavailable sources.

Choose a primary and secondary category using Apple's current descriptions. Explain what could catch the jury's attention in a short demonstration and where the product falls short. Treat “top 10” as a team ambition. Avoid promises of awards or attributing your scoring system to Apple.

## Gather user evidence

When available and authorized, read recent 1–2 star App Store reviews, support themes, crash reports, and funnel analytics. Keep personal data out of artifacts. Tag complaints by type: functional error, crash, missing feature, network, hidden cost, privacy, interface. In a study of 6,390 low-rated iOS reviews ([Khalid et al., IEEE Software](https://www.swag.uwaterloo.ca/www/assets/other/papers/khalid-ieeesw-2014.pdf)), functional errors, feature requests, and crashes made up over half of complaints; interface complaints were about 3%. Weigh this evidence before visual findings. Reviews show who complained, not who left silently. If no user data is available, say so.

## Walk through the app

Start with a fresh-eyes pass before reading code, plans, or prior audits. Alternatively, give a separate agent only the screenshots and the task. Record where a newcomer would tap first, where they hesitate, and what they misread. This is a proxy against the curse of knowledge, not user research.

Then take the first ten seconds as a newcomer. Which action stands out? How many steps lead to a useful result? Where does the user have to guess? Repeat the main task as an experienced user. Check return paths, interruptions, cancellation, and error recovery. Record every crash, wrong value, lost input, and dead end first.

Work through the inventory in SKILL.md. Include onboarding, sign-in, all sections, infrequent tasks, nested routes, search, input and keyboard, menus, sheets, errors, confirmations, settings, permissions, and payment surfaces where applicable. Tap controls, scroll to the last row, and navigate back. On the same simulator, check light and dark appearance, standard and accessibility Dynamic Type sizes, Reduce Motion, contrast, cues beyond color, focus, and VoiceOver semantics. Report accessibility tree inspection separately from actual screen reader use.

Capture the full screen for each meaningful state. Inspect the images at native resolution. Record scale, device, OS, locale, settings, test data, and revision. Record key transitions and review them in motion and frame by frame. A still image cannot establish haptic quality, real-device performance, or user reactions.

Review the whole screen, each component, then neighboring states. What stands out in one second? What fits before scrolling? Look for unnecessary labels, abrupt backgrounds at safe areas, missing photos, and excessive containers. What changes with different data? Which patterns feel carried over from the web? What could disappear without losing meaning? Separate documented guidance, observed defects, taste, and testable hypotheses.

- **Attention budget.** For each state, name the primary action. Count elements that demand attention at once: accent fills, color highlights, badges, motion, carousels, autoplay. More than two is a finding. If you cannot name the primary action, the task is unclear; resolve the task before polishing.
- **Core loop.** Count steps to the first useful result from launch and from a notification, and check one-handed reach. Give every decision a default that serves the user. Make every empty, end, and error state offer a useful next step or a clear finish. Review triggers, rewards, and retention with habit-loop-review if it is installed.
- **Novelty budget.** List custom navigation, controls, gestures, and visual treatments. For each, state what it does for the user. Keep it on the signature surface or where it clearly beats the platform convention. Otherwise propose the standard. Users learn the platform elsewhere; a custom back button or tab bar costs them that knowledge.

## Deliverables in design-audit/

1. **Verdict.** Give the first impression, overall score, strongest quality, main weakness, three obstacles, two award categories, the signature surface, and what to preserve. Include the five benchmarks and a summary of user evidence or its absence.
2. **Scorecard.** Give a current score, target, reasoning, and example in two groups. **Works:** task flows, navigation, reliability observed, data accuracy, trust, native conventions, accessibility, copy. **Feels:** visual design, art direction, typography, composition, color, consistency, microinteractions, animation, originality, emotion, attention to detail. The overall score cannot exceed the Works score. Rate originality on the signature surface. On the internal 1–10 scale, 5 means average, 7 professional, 8 category leader, 9 finalist quality, and 10 an exceptional reference. Scores are expert judgment. Mark unknowns as unverified.
3. **Up to 10 product-wide recommendations, S01–S10**, ranked by impact, with function and trust issues first. Give each a distinct root cause, affected screens, relevance to the goal, design intent, expected user benefit, the metric it should move, a validation method, confidence, reference, effort from S to XL, and priority from P0 to P2. Stop when the evidence runs out; report fewer rather than padding.
4. **Up to 20 specific fixes, F01–F20.** Link each to an S-ID, state, component, screenshot or other evidence, and source file and view when known. Give reproduction steps, the obstacle, the change, the intended look and behavior, rationale, acceptance criteria, priority, and effort. Specify copy, type roles, spacing in points, materials, geometry, gestures, and transitions as appropriate. Separate measurements from proposals. Verify dimensions in code or at a known scale. Label hypotheses with a verification method. Avoid splitting one defect to raise the count. Keep other observations in the inventory.
5. **Three original interaction ideas** for the signature surface. Cover value, sequence, appearance, motion, feedback, suitable technologies, a memorable detail, risk, and effort. Pick one and explain how it grows from the product's main action.
6. **Validation plan.** For the top hypotheses, write a usability test: about five participants per round, several rounds with fixes in between, realistic tasks, success criteria, and no help or explanation during a task. Watch behavior rather than collect opinions. Five participants find many problems, but results vary widely between groups. Use an A/B test only when traffic can reach a decision; most ideas do not move their metric. Otherwise compare funnels before and after.
7. **Implementation sequence.** Address functional and trust defects and accessibility, the design system, main flows, polish, and the signature interaction. Show dependencies and the five highest-return fixes.
8. **Evidence.** Caption the gallery and link flows, recordings, sources, and unverified cases. Plan checks on physical devices.

The audit records problems and candidate solutions. Reconsider them together when designing the final composition. In chat, give the verdict, score, five first actions, and links to the report and gallery.
