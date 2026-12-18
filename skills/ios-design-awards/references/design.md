# Design plan and art direction

Show the proposed experience before changing application code. Use the audit as an inventory of problems. For every S-ID, F-ID, and additional observation, record whether to keep, rethink, combine, reject, or investigate the proposal. Give the reason, affected states, and final mockup link.

## 1. Define the intent

Describe the ideal experience in one paragraph and demonstrate it through the primary action. Identify distinctive forms, objects, language, and behavior. What should stay, improve, or disappear? How does the signature interaction feel on the first and hundredth use? What survives Reduce Motion? Preserve visual identity across platforms while using familiar iOS navigation, gestures, and input behavior.

For the signature surface, sketch six to ten rough directions first, narrow them to three, and refine one. Most of this work is meant to be discarded. Elsewhere, start from the platform convention and justify any departure by a user benefit.

Explore three approaches to each substantial problem. Judge them by clarity, visual impact, cognitive load, accessibility, consistency, and feasibility. Name the metric or test that would show the chosen approach works; team preference is not evidence.

- A. Refine an existing element with minimal intervention.
- B. Recompose the screen and regroup the same capabilities.
- C. Design an original interaction that belongs to this product.

Visualize disputed alternatives, select the strongest, and explain the trade-off. Before adding a label, button, background, or divider, explore order, scale, rhythm, alignment, wording, timing, and existing controls. Retain essential content and discoverable actions.

## 2. Design the screen and its details together

- Establish the first focal point, reading path, groups, rhythm, and scroll boundaries. Make the state's primary action the loudest element and tone the rest down. When two bold surfaces compete, try one scene with distinct hit areas. Give different kinds of content different visual weight.
- Refine each component's shape, baseline, optical density, icons, photo crop, numbers, contrast, materials, lighting, edges, shadows, and pressed states. Inspect the details at native size and within the full composition. Moving unchanged blocks may leave the actual defect intact.
- Decide whether a divider aids scanning within a group. Preserve useful internal boundaries. A blank strip behind a floating action can solve overlap while making content end abruptly. Show mid-scroll, the final row, and the keyboard open.
- Derive variations from product contracts. If an object can have a photo, design the image, loading, failure, absence, and editing states. For large groups, check the actual limit, search, duplicate names, permissions, and access to the full list. Preserve numerical accuracy, units, dates, and meaning. Use realistic long content.
- For motion, specify trigger, object continuity, phases, duration or spring, gestures, interruption, return, focus, feedback, and accessible alternatives. Demonstrate complex transitions with a working local prototype or storyboard.
- Map the proposal to tokens and shared components. Distinguish screen composition, a component defect, an API extension, and a product decision. Identify other consumers, compatibility needs, and decisions that genuinely require the owner.

## 3. Make the mockups and review them again

Create a local gallery of full-screen mockups in real device proportions. For each changed state, show the original and final target side by side at equal scale. Label rejected alternatives clearly. Use detailed HTML/CSS, SVG, or another reproducible format. Use project assets, fonts, credible data, safe areas, and system surfaces. Avoid screenshot collages, promotional renders, and wireframes as final targets. Flag missing originals. Give the final frame a separate file or address, dimensions in points, and scale. Develop motion and accessibility states to the same standard.

After the first pass, reopen **every rendered mockup** beside its original as a critical art director. Look at the entire screen without annotations, then inspect details at native size. What was clear in three seconds? What improved or lost character? Count the elements competing for attention. Look for custom treatments outside the signature surface, clutter, extra containers, superficial imitation of native styling, blank strips, clipping, and incorrect data. What else can go? Try boundary values and examine adjacent states as a sequence.

If a revision is weaker, improve the actual design or restore the strongest part of the original. Update prototype, specification, and links together. Review again and record what changed. Give any late additions the same full treatment.

## 4. Hand off a verifiable plan

Create one index in design-plan/ with relative links to the direction, system and motion rules, audit decisions, gallery, prototype, roadmap, validation plan with a metric per S-ID, open questions, and acceptance inventory. Respect existing project structure.

For each state, document the task, steps, data, permissions, elements to preserve, original, one current target and revision, changes, layout and component parameters, copy, behavior, return path, unacceptable shortcuts, and separate visual and functional criteria. Distinguish proposals from owner decisions. Prepare the expected changes per ID using [transfer.md](transfer.md). Link tasks to frames, contracts, dependencies, and checks.

Report five key decisions, the strongest comparisons, the signature interaction, changes after critique, rollout order, and genuine decisions for the owner.
