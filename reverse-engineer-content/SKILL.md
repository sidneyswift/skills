---
name: reverse-engineer-content
description: Reverse engineer the format of a video, carousel, thread or article. Use when someone wants to break down a reference, compare breakout posts with a creator’s usual work, adapt a format to their own material, or test which part of a post matters.
metadata:
  version: "0.1.0"
---

# Reverse Engineer Content

What could someone make again after changing the subject, the creator and every word? Describe that structure precisely enough for another person to build from it. Keep the question of why it performed well open.

Start with the user's question. “Does showing the finished repair before the tools make a difference?” is specific enough to check. Use the parts below that answer the request. A single reference is enough for a teardown or an original adaptation. A performance comparison needs ordinary posts too.

## Read the post

Number the sources. Record the URL or file, creator, platform and date where available. Use the supplied set when the user limits the sample. Inspect the actual opening frame, slides, audio or text before interpreting the caption or metrics. If access fails, use available excerpts and say what they cover. Request missing media only when it changes the answer.

For each post, separate **Seen** (something another reader can verify at a timestamp, slide, paragraph or frame) from **Inferred** (your explanation). Use **None found** for a missing element after inspection and **Unknown** for evidence you couldn't inspect. A transcript alone can't establish the opening shot.

| Layer | What to capture |
| --- | --- |
| Hook | The first visible frame and opening words, including any difference between them. |
| Promise | Where the viewer learns what they'll get. Mark an implied payoff as an inference. |
| Sequence | Number the beats in order. Record how much time or space each gets. |
| Proof | Locate each demonstration, comparison, example, number or source. What claim can it actually support? |
| Turn | Pinpoint the moment that changes the viewer's understanding. Describe the before and after. |
| Response | Record the specific action requested. Keep observed audience behavior separate. |

One beat can do several jobs. Preserve the actual order. For a worked teardown and an original rebuild, see [the repair example](references/repair.md).

## Compare like with like

1. Define each feature so two readers could count it the same way. For example, “the finished repair is visible before any tool appears.” Label the posts before looking at performance where possible.
2. Use a broader run of comparable posts to establish each account's median views on that platform. Record the baseline period, number of posts, measurement age and any known promotion. Avoid computing the baseline from a handpicked set of hits and controls.
3. Aim for **10 outliers** with at least **5×** their account's median views and **10 ordinary posts** nearest the median. Pair each outlier with a distinct ordinary post from the same account and platform, close in date and age at measurement. Avoid matching on the feature under study. Report shortfalls or mismatched exposure. If views or a positive baseline are missing, leave performance unclassified.
4. Count only observable features. Show yes / assessable for each group, missing counts, post IDs and the difference in percentage points. Exclude unknowns from denominators. Rank by the size of the gap, keep its direction and flag features that are equally common. Check whether one creator or topic accounts for the difference.
5. Pick a difference worth testing, or say when none stands out. A small sample and many comparisons can produce impressive gaps by chance. Treat explanations about retention, promotion or purchases as unknown unless directly measured.

## Give the creator a format they can use

Write a one-page brief in the user's medium. State the audience and payoff, then describe the beats with timing or page positions. Use three labels to show which choices the creator can change.

- **Fixed** — what to hold steady for this attempt. Cite the source IDs and locations. With one example these are provisional design choices.
- **Variable** — what the creator can replace, including the subject, setting, examples, data and visual treatment.
- **Unknown** — weak evidence, missing material and unresolved explanations. Name what would settle the most important uncertainty.

For a rebuild, keep the chosen order, approximate pacing and kind of proof. Use the user's own facts, demonstration, language, footage and visual identity. Write from the brief with the original put aside. If proof is missing, specify what to capture and narrow the claim.

Check the draft against both brief and sources. Point to unsupported claims, borrowed phrasing or imagery, the first likely point of confusion and the weakest layer. Explain why. For critique alone, stop there.

When asked to test or evaluate results, use [the 12-post test](references/test.md). Return the requested work in chat or the user's project folder. A test plan does not authorize publishing.

Adapted from [Tristan Rhee's post and Launchpoint's working paper, *Reverse Engineering Content Formats from Public Evidence*](https://x.com/tristanrhee3/status/2137393234909233548). The paper proposes a test. Its single case study did not run one.
