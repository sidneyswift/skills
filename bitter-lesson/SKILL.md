---
name: bitter-lesson
description: Step back one level when designing or reviewing a system, workflow, agent, swarm, prompt, or skill. Use when people keep supplying answers, correcting outputs, adding exceptions, or asking how a creative, product, sales, or marketing system could discover better approaches. Covers both literal AI search and learning and the broader systems-design analogy.
metadata:
  version: "0.2.0"
---

# The Bitter Lesson

**What is the person repeatedly figuring out for the system, and what would let the system figure it out next time?** Use this question on a working process or a sketch. Come back down one level with a concrete decision about the design.

Sutton observed that as computation got cheaper, methods that could search or learn overtook AI systems built around expert shortcuts. In Go, self-play could teach a system to value positions its designers had never studied. Applying this idea to teams and workflows is an analogy. A process can improve because someone connects the right record, because a reviewer teaches it something, or because a better question changes the next action. Identify which mechanism you mean. [Rich Sutton, “The Bitter Lesson,” March 13, 2019](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)

## Step back from the artifact

For a working system, trace one real case from request to the decision or experience it was meant to improve. Find the moment someone supplied a missing fact, invented an option, overruled a score, or explained the purpose again. For a planned system, walk a plausible case through the proposed handoffs. Mark assumed interventions and outcomes so they can be checked in a pilot.

Restate the job independently of today's artifact or org chart. Who needs what outcome, by when? Try a different brief, customer, product, or source. Which parts should travel? Which were choices for the first case? If a weekly report already writes itself, the remaining problem might be getting an exception to the buyer before the order closes.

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

Recommend what to keep, change, or try first. State the human work it addresses and the smallest comparison that could change your mind. Use a fresh brief, a held-out case, or a bounded pilot. Look at the downstream outcome and the human attention required. Count what remains unknown, including missing outcomes and biased feedback. If the current approach wins inside the actual constraints, say so.
