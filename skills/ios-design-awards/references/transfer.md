# Faithful implementation and visual verification

## Before editing code

1. Reconstruct the full scope from the brief, owner feedback, main and nested plans, galleries, latest art review, screen specifications, and tasks. Include screens already implemented. Reconcile counts and IDs with the original catalogs. Explain every omission, duplicate, or replacement. If the agreed scope is 174 states, keep that denominator until the scope actually changes.
2. Open the images. Identify the final design from the legend and owner decisions. A frame's position in a triptych, file name, or date can mislead. Separate rejected drafts, illustrative examples, and actual targets. Resolve conflicts using the latest explicit owner correction. Keep unapproved design proposals clearly labeled.
3. Compare **original → target** for each state before reading completion claims. List every visible change separately from its implementation status. Record the first focal point, content above the fold, semantic groups, and measurable anchors in points or design system roles. Compare with current code. When a target is missing, keep the gap visible and continue elsewhere. Avoid inventing a replacement.

For a focused critique of one image pair, identify the target side, unknown conditions, and limits of the evidence. No build or full inventory is necessary. Check what differences in dates and numbers mean. A missing chevron alone does not establish that navigation was removed.

For example, both frames show an estimate and chart. In the target the primary figure dominates, the secondary figure is clearly smaller, the date and minimum share one line, the chart starts lower, and two actions appear before scrolling. These are five independent checks. Large text may require wrapping while preserving hierarchy and all values.

## Implementation

Implement every authorized change, including fine detail. Reuse the project design system. If it prevents the intended result, identify the exact limitation and a compatible system-level fix. Check other consumers. Group necessary questions about public contracts, privacy, and access according to project rules. Continue independent work.

Preserve live data, calculations, actions, permissions, accessibility, and recovery. Avoid screenshot backgrounds, fake charts, hardcoded values, hidden features, clipped text, and styling tuned to a single fixture. Correct obvious mockup defects such as overlaps, illegible text, and inaccessible actions with the smallest change that preserves intent. Show each departure and explain why. Personal taste alone cannot justify a redesign.

## Verify and repeat

- Respect the agreed launch order. If asked to finish implementation first, complete the authorized changes before launching. Verify that the binary reflects the working revision, including local edits.
- Collect the original, target, and actual screenshot from the running app. Use equal logical scale without stretching. Match dimensions, safe areas, OS version, language, theme, text size, role, data, scroll position, animation phase, and keyboard. Label incomparable pairs.
- Review each complete set, then compare the target and actual screen side by side, by overlay or toggling, and at 1:1. Look for old styles inside rearranged blocks. Check typography, weight, baselines, spacing, heights, priorities, edges, icons, cropping, photos, color, materials, shadows, chart density, the bottom edge, and content visible before scrolling. Measure deviations when renders are comparable. Separate system time, font smoothing, and dynamic data from defects. Never mask meaningful content. A similarity percentage cannot establish acceptance.
- Exercise actions, transitions, cancellation, retry, large datasets, and accessibility settings. Supply a recording or sequence for motion and reproducible observations for behavior. A still image verifies only appearance.
- Correct differences, recapture, and compare again. After changing a shared component, recheck neighboring screens and all affected states. Reassess prior findings against the new build. For review-only requests, return the differences without edits.
- Finish when the full expected set has been examined and authorized discrepancies resolved. For a real limitation, list open IDs, why they remain open, and how to verify them. A successful build, tests, installation on an iPhone, screenshots alone, or matching view names cannot establish visual fidelity.

## Evidence register

Use the project's equivalent tooling or [review.py](../scripts/review.py) with Python 3.9+. It builds a local gallery from two independent files and identifies gaps. Each actual screenshot must come from the running implementation. Prepare **scope.json** before implementation from the complete target inventory. Retain the initial set and version, and document replacements. Here is one state.

```json
[
  {
    "id": "summary.default",
    "name": "Summary · default text size",
    "before": "before.png",
    "target": "target.png",
    "checks": {
      "main": "The primary estimate dominates the screen",
      "period": "The date and minimum share one line"
    }
  }
]
```

Start **review.json** with `{}` and enter observations as you verify them. Resolve paths relative to the JSON file that contains them. Export separate full-screen PNGs for the current targets. A partially verified result might look like this.

```json
{
  "summary.default": {
    "build": "abc123+local7",
    "actual": "screens/summary.png",
    "checks": {
      "main": {"status": "match", "note": "Verified type role, scale, and chart position"},
      "period": {"status": "diff", "note": "The caption still wraps with identical data"}
    }
  }
}
```

Use `match` for a verified match, `code` for a code change awaiting a screenshot, `diff` for a mismatch, `decision` for an unresolved choice, `exception` for a justified deviation, and `open` for an unchecked item. To require evidence of a transition or action, replace the check string in scope with an object such as `{"text":"Returning preserves the selection","evidence":true}`. Add `"proof":"return.mov"` or a path to a local observation log to that check's result. Count exceptions separately from matches.

```sh
python3 /path/to/ios-design-awards/scripts/review.py scope.json review.json --build abc123+local7 --out review.html
```

Use the script under the installed skill directory. Set the build identifier to the version under review and change it when code changes. Exit code 0 means all checks have matching records, 1 means open items or exceptions, and 2 means invalid data. The script checks completeness. The reviewer must verify visual similarity, build provenance, and the original inventory. If the original is missing, flag that gap and compare the target with the actual image.

Report version and environment, counts of changed, reviewed, matched, divergent, and open states, individual check coverage, comparison links, reasons for exceptions, accessibility findings, and remaining checks on physical devices before release.
