---
name: bitter-lesson
description: Find material improvements to an existing or planned system using Rich Sutton’s Bitter Lesson. Use for repeated human intervention, a workflow that scales poorly, or a disappointing experiment when the underlying objective still matters.
metadata:
  version: "0.4.0"
---

# The Bitter Lesson

**What important result is out of reach, and what could the system discover that would put it within reach?** The current workflow is one candidate. If you started today with the same objective and constraints, would you build it this way?

Sutton observed that falling compute costs favored methods that could search for solutions or learn from experience. In Go, for instance, self-play taught systems to value positions their designers had never studied. Applying the idea to an organization is an analogy. Name the mechanism by which another attempt, better evidence, or more computation could improve a real decision. [Rich Sutton, “The Bitter Lesson,” March 13, 2019](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)

## Recover the objective

Trace one case from the user's request to the outcome they care about. In a plan, walk a plausible case through the proposed handoffs and identify what remains speculative. Find a consequential decision that a person had to rescue, an opportunity nobody saw, or a constraint that sets the ceiling.

Preserve the user's ambition in their terms. When you introduce a measure, label it as a candidate and ask what a design could sacrifice while scoring well on it. For instance, a team could finish more work per editor-hour by choosing safer ideas. If originality matters, the editor must still have a way to recognize a better, riskier idea. Resolve consequential ambiguity from available evidence or state the assumption.

## Search for a better mechanism

Compare the strongest current approach with a materially different way to achieve the objective. Look for a binding constraint. Removing a handoff, exposing an authoritative record, changing when a decision is made, or trying a general-purpose agent with the right evidence may open a different path. If the bottleneck is uncertain, consider rival explanations and choose the observation that would distinguish them.

- **Search or learning in AI.** Identify what can vary, how alternatives are generated, what signal distinguishes a better result, and what an extra unit of compute buys. For learning, name the experience and what gets updated. Compare on the same unseen cases under realistic cost and latency. Check that a more capable model has room to discover a solution beyond the workflow's examples.
- **Learning across a workflow.** Follow one correction or observation into a later, different case. Who can retrieve it, in what context, and which choice can they change on their own? Human preferences can be local to one brief. Preserve exact rules, permissions, and decisions for which a person is accountable.

Estimate the upside if the mechanism worked perfectly. Compare that with implementation, upkeep, and extra attention on *every* run. A small change at high volume can matter. A cheap test can investigate an ambitious design. For domain-specific illustrations, see [four design reviews](references/design-reviews.md).

## Interpret the evidence and act

Read each experiment literally. What actually varied? What was observed? Would the test have detected the improvement that matters? When the proposal under review differs from the intervention tried, name both and say which decision is still open. Equal intermediate outputs settle only the measured comparison.

Decide separately whether to use the proposed change today and whether the system meets the objective. When a tactic disappoints and a material gap remains, use the result to narrow the search. Try a different mechanism at the point where the outcome is decided. Name who can judge success and what they would need to see. If a safe, in-scope replay or comparison can answer the question now, carry it out. Otherwise specify the next decision, the evidence needed, and what would change your recommendation. Keep the working baseline available during exploration.

Recommend adoption when a material net benefit is supported. Close the broader search when the baseline meets the user’s goal, a credible bound makes the remaining opportunity immaterial, or further investigation would cost more than it could change. If evidence or authority runs out first, say which question remains open. Use the user's existing decision point wherever possible.
