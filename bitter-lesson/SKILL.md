---
name: bitter-lesson
description: Review an existing or planned system for a substantial change in what it can achieve. Use when people keep supplying answers, adding exceptions, or asking whether AI search, learning, or a workflow redesign will improve outcomes enough to justify the friction.
metadata:
  version: "0.3.0"
---

# The Bitter Lesson

**What important result is out of reach today, and what would let the system achieve it repeatedly?** A useful clue is a person who keeps supplying the same missing judgment. The answer may also be a new capability the current process never attempts.

Sutton observed that as computation got cheaper, methods that could search or learn overtook AI systems built around expert shortcuts. In Go, self-play could teach a system to value positions its designers had never studied. Applying this idea to teams and workflows is an analogy. A process can improve because someone connects the right record, because a reviewer teaches it something, or because a better question changes the next action. Identify which mechanism you mean. [Rich Sutton, “The Bitter Lesson,” March 13, 2019](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)

## Step back from the artifact

For a working system, trace one real case from request to the decision or experience it was meant to improve. Find the moment someone supplied a missing fact, invented an option, overruled a score, or explained the purpose again. For a planned system, walk a plausible case through the proposed handoffs. Mark assumed interventions and outcomes so they can be checked in a pilot.

Restate the job independently of today's artifact or org chart. Who needs what outcome, by when? Try a different brief, customer, product, or source. Which parts should travel? Which were choices for the first case? If a weekly report already writes itself, the remaining problem might be getting an exception to the buyer before the order closes.

## Decide whether the opportunity is big enough

Start with the strongest version of the current system, including what it already does and the cost of leaving it alone. If the proposed change worked perfectly, how much of the real problem could it remove? Could a different design eliminate a recurring job, prevent an expensive failure, reach a decision while someone can act, or make a valuable result possible for the first time? Examine the assumption that limits the whole system before optimizing an individual step.

Use the actual workload and consequences to judge scale. For a proposed review on every run, compare the frequency and cost of preventable failures with the review time on **all** runs, setup, upkeep, and shifted work. Small per-case gains can add up at high volume. For a claim that the system gets *better* with use, trace what one run leaves behind, how a later run finds it, and which decision changes without another human correction. A growing archive alone establishes no gain. Use ranges or name the missing observation when the economics are unknown.

## Decide where the judgment belongs

- **An authoritative fact or binding rule.** Retrieve the current record under the right access, or implement the exact rule directly. Keep budgets, rights, permissions and consequential approvals with their owners.
- **A guess about what works.** Keep the expert’s shortcut as a baseline, a candidate, or a starting example. Let the system find, invent, or combine alternatives. A library can grow. One approved treatment can express a preference for one brief.
- **A choice only a person can make.** Give the decision-maker the evidence, the tradeoff, and a way to resume the work after the choice. Capture what they preferred and why, with enough context to tell where it applies again.

## Design the next attempt

**Literal application.** For search, specify the candidates, how to generate them, and how to tell which is better. For learning, specify the experience, feedback, and what gets updated. Say what an extra unit of computation or a stronger model could improve with the same instructions. Compare with the strongest current approach on the same unseen cases. Where feasible, vary the compute budget and measure quality, cost, and latency.

When reviewing agents or prompts, try giving a capable generalist the objective, constraints, and access to relevant evidence. Compare what it discovers with the prescribed sequence. A separate role earns its place when it brings something useful, such as independent evidence, a different capability, or a check that can reject an answer.

**Systems analogy.** Pick one recurring intervention and show what happens on the next case. Who or what can obtain the missing evidence? Which options can it explore? Who judges the result? Where will the evidence and its limits be kept? Show how a finding changes the next choice, opens a different question, or stops the work. Sometimes the best change is deleting a handoff. Adding workers or logging feedback earns its cost only if it changes a decision someone cares about.

Use either lens or both where they explain the case. For [examples across creative, product, sales, and marketing](references/design-reviews.md), choose the closest decision and adapt the reasoning.

## Make the call

Give a verdict on the proposed change. Recommend adoption only when the evidence supports a material net benefit. If a substantially better capability is plausible, test the cheapest part that could disprove it. Set the adoption and stop conditions in units that matter to the user, such as an entire rewrite avoided or a buyer reached in time, with quality preserved. Use an existing decision point when possible. If both approaches make the same decision at comparable quality and cost, count that as zero demonstrated lift. A different recommendation in a replay establishes that the decision can change. Fresh cases and downstream observations show whether changing it helps.

When the upside is small, or every credible alternative costs more than it returns, recommend keeping the system as it is. Explain what evidence would reopen the decision. Deliver this judgment in the user's requested format without imposing a new recurring review.
