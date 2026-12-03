---
name: bitter-lesson
description: Apply Rich Sutton’s Bitter Lesson to AI design decisions. Use when choosing between hand-built heuristics and search or learning, reviewing a rule-heavy agent, or deciding whether more compute would improve a system’s answers.
metadata:
  version: "0.1.0"
---

# The Bitter Lesson

Ask **what could this system discover with more computation that an engineer would otherwise have to specify?** Sutton saw a pattern across chess, Go, speech recognition, and computer vision. Expert shortcuts delivered early gains. Over time, falling compute costs favored methods that could search for solutions or learn representations their designers had never supplied. In Go, for example, self-play taught a system how to value positions that search would encounter. [Rich Sutton, “The Bitter Lesson,” March 13, 2019](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)

## Review a design

1. **Find the judgment hidden in the implementation.** Inspect a representative success or failure when available. Identify a rule, feature, prompt branch, or weight that encodes someone’s guess about a good answer. Keep the requirements that define a valid answer, such as the legal moves of a game. If the specification already determines the answer exactly, a direct implementation can settle the decision.
2. **Describe a way to discover the answer.** For search, name the candidates, how to generate them, and how to recognize a better one. For learning, name the experience or examples, the feedback, and what changes as a result. Identify what another unit of computation buys, such as evaluating another feasible plan or training on another batch of outcomes. Check whether the scoring signal rewards the result the user actually wants.
3. **Test the tradeoff.** Start with the strongest practical baseline, including the existing rules. Compare on the same unseen, representative cases at today’s budget. Where feasible, vary one compute budget across at least two levels and track quality alongside the limiting cost or latency. Identify bottlenecks such as missing labels or a scorer that cannot distinguish candidates. If evidence is missing, propose the smallest comparison that could change the decision and label the expected gain as a hypothesis.
4. **Make the call for the user’s time horizon.** Say what to ship or investigate, what evidence supports it, and what result would change your recommendation. Account for the engineering time spent maintaining exceptions as well as the cost of running or training the alternative. A useful shortcut can stay while the team measures where it stops helping.

## Example

A warehouse planner always visits the nearest unfilled pick next. Forklift access rules define which routes are feasible. “Nearest next” is a guess about which feasible route will finish fastest. Keep it as the baseline and as the first candidate. Give search a budget to swap stops, discard infeasible routes, and score the rest by estimated completion time. Replay held-out shifts with a small and a larger search budget. Check predicted savings against observed travel times before trusting the scorer. Keep the current planner if the gain fails to justify the extra planning delay.
