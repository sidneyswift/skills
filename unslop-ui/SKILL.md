---
name: unslop-ui
description: Simplify a cluttered or AI-generated product UI using ten checks for visual noise, copy, dialogs, row interactions and loading states. Use when asked to unslop an interface, review a screenshot for clutter, or clean up an existing screen or flow.
metadata:
  version: "0.1.0"
---

# Unslop UI

Identify the user's task before changing the screen. On an orders screen, “find the late order and open it” tells you what should stand out and what can go. Work from the supplied screenshot, design, recording or running interface. Preserve the product's voice, visual identity and useful controls.

For a review, point to the specific element, explain how it impedes the task and give a concrete replacement. When asked to fix the UI, edit the existing components and test the same task again. A screenshot can show competing labels. It cannot establish how a row responds to a click or what flashes during loading.

## Ten checks

Use the checks that fit. Try removing the distraction before adding another visual treatment. Times mark examples in the video linked below.

1. **Remove decorative left borders** (0:02). If neighboring rows have different colored stripes with no meaning, drop the stripes. Let alignment and spacing group the content. Preserve real selection, focus and status cues, with a way to read them without color.
2. **Cut explanations the controls already give** (0:08). Under “Account,” remove “Choose the account to export.” Keep constraints that change the decision, such as “Only the last 90 days are available,” when true. Preserve disclosures and error messages.
3. **Avoid nested dialogs** (0:12). Put a guest picker inside the event form or switch steps in the same dialog. Going back should preserve the draft. Keep necessary confirmations and return focus to the opener on cancel.
4. **Use plain names and verbs** (0:20). Replace “Your next adventure awaits” and “Let's go” with “Trips” and “Book a trip.” Make destructive actions explicit, as in “Delete 3 files.”
5. **Critique the result and cut again** (0:24). Revisit whole blocks after the first edit. Hide the greeting, summary tiles, filters or repeated metadata one at a time. Which decision or shortcut did the user lose? Restore anything the task depends on.
6. **Reserve badges for exceptions** (0:32). Show a routine shipment’s arrival date in plain text. Give “Delayed” the badge. Where comparing statuses is the task, keep them legible in a consistent column.
7. **Prevent layout shifts** (0:36). Reserve space for late images and data using intrinsic dimensions, aspect ratios or the final layout. Slow the load and watch the action under the pointer through every intermediate state. Allow long text and zoom to reflow.
8. **Expand a row's primary target** (0:44). For a single destination, make the whole row a native link. For an in-place action, use a button. Keep checkboxes, menus and other actions independent. Avoid nesting controls. Click in the row’s padding, then tab to it and activate it by keyboard. Check that focus is visible.
9. **Study a real product doing the same job** (0:48). Look at how comparable apps handle the same decision in a working flow or recording. Identify the useful relationship, such as a checkout total immediately above the purchase action. Adapt it to this product. Name what you observed. If no example is accessible, label the pattern as a suggestion.
10. **Use one matching skeleton** (0:54). For a noticeable initial wait, use a single placeholder layout shaped like the final content. Replace it with content, a confirmed empty state or an error with a recovery action. Avoid flashing “No results” while waiting. Keep usable results visible during a refresh when still valid.

## Check the result

Compare the original and revised flow with the same realistic content at the same widths. Try the exception as well as the common case. For changed interactions, test keyboard and pointer use, cancellation and slow or failed responses where applicable. Undo a cut if people now have to guess, hunt or recover lost work.

Lead with the most useful change and what you verified. Flag anything still untested. If a worked example would help, open [Before and after](assets/before-and-after.html) locally to try the row targets, dialog and loading sequence offline.

Adapted from [@gkurttech’s How to unslop your UI, part 1](https://x.com/gkurttech/status/2136014514784989589), shared by [Cory House](https://x.com/housecor/status/2136478889828327878). The interactive examples and verification guidance are original additions.
