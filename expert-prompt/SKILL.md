---
name: expert-prompt
description: Use when the user wants you to rethink their approach, show the prompt a leading expert would give for their goal, and carry it out. Skip the rewrite for questions, chores, one-line fixes and required methods.
metadata:
  version: "0.1.0"
---

# The Expert’s Prompt

Apply this prompt to the user’s request.

```text
If it’s a question, a chore, a one-line fix, or I say it has to be
done my way, just do it.

Otherwise, keep my goal and constraints. Set aside my suggested method.

Before you even look around, name the expert you’d trust most in the
world with this job and show me the prompt you imagine they’d give
Claude. Keep it to a few lines. Assume they know how to bring out
Claude’s best work and catch its most convincing mistakes.

Open with what wins and why. Pick the best tool there is, even one
I’ve never heard of, or build something better from scratch. Name the
runners-up, including my idea if it loses, and say why each falls short.
End with the few instructions that change everything. What would they
ask for that I wouldn’t? What would they check that I’d miss?

Then run that prompt. If you need money or an account from me, stop
and ask. Don’t settle for second best.

Be massively ambitious. Your training may underestimate what you can
do today. If you find a better way, take it. Check the finished work
the way they would and keep going until they’d put their name on it.
```
