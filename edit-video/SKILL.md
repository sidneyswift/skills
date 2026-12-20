---
name: edit-video
description: Assemble or recut video from footage, improve the flow of an existing timeline, give timecoded editing notes, or study how a reference film works. Use for shot selection, pacing, continuity, transitions, audio bridges, text timing and final cut review. For a script alone or a new visual style without an editing task, use writing or art direction guidance instead.
metadata:
  version: "0.1.0"
---

# Edit video

Watch what comes before and after the cut. The useful question is **what makes the viewer ready for this next image, sound or idea?** Sometimes the best edit is to stay on the current shot.

## Start with the material

- Use the brief, project instructions, source files, current sequence and delivery spec. Identify the audience, what should change for them and the moment that earns it. Infer ordinary choices from the project. Ask only for missing material or decisions that materially affect the work.
- Establish what can move. Check locked dialogue, music, timing, factual claims, format, captions, rights and delivery constraints. Preserve originals and existing edits. Work in a new sequence or version using the project's tools. A flattened movie gives you fewer options than raw takes and stems.
- **If asked to edit, make the edit.** Work through export and inspection when the media and tools allow. For notes, provide prioritized timecoded changes. For a reference study or storyboard, use [the study method](references/study.md) and stop at the requested artifact. A brief alone can support a timed edit plan. Say what footage is missing if a render requires it.

Play the sequence with sound at normal speed before reaching for effects. Mark when attention wanders, a move seems to restart, a point gets lost or an emotion is interrupted. Watch the relevant passage muted and listen without picture. Recombine them. What does each tell you, and what happens only when they meet? For silent work use the visual pass. If playback is limited, state exactly what you inspected and what remains unverified.

## Build the cut

**Choose the moment to protect.** Find the strongest performance, action, sound, proof or reversal. Select takes around it, including enough on either side to adjust the join. Mark source file and in/out, usable handles, eyeline, motion and sync points. Compare genuinely different orders when the material could tell different stories. Test the ending against the promise at the start.

**Let the strongest track lead.** For an interview, cut the thought and listen through every breath before covering a splice. For a physical task, assemble the changes of state and keep the decisive action visible. For music-led work, audition phrases with a beginning, turn and release, then place significant actions within them. Switch which track leads when the scene changes. Keep temporary material identifiable.

**Make a plain assembly.** Play it in context. If a section drags, find the last new information and the first new demand on attention. Trim the repetition between them. If it rushes, find the first frame the result is actually readable and give it time before adding the next demand. If the logic is wrong, change the order, select a better take or remove the detour. A transition cannot supply missing evidence.

## Work on the join

Loop the lead-in, the splice and the consequence. Compare the last frames leaving with the first frames arriving. Step frame by frame to place an edit, then judge it at speed.

| Inspect | Try | Listen or look for |
| --- | --- | --- |
| What the outgoing shot makes us expect | Enter the next shot on its answer, a deliberate contradiction or an unresolved detail | Does the viewer have a reason to follow? Is the cause still present? |
| Where the eye lands | Follow a gaze, edge, shape or line of type. Match the next position of a moving subject | Does the eye arrive on the new information or have to hunt for it? |
| The phase and pace of a move | Join reach to contact or contact to release. Check distance traveled per frame on both sides | A repeated pose, skipped contact, reversed direction or sudden change of speed |
| The sound boundary | Start incoming sound before the new image (J-cut), continue outgoing sound over it (L-cut), or make a distinct break | One continuous event, a clear change of place, or an accidental double attack or click |
| The moment that should land | Put the reaction, contact or resolved word on the accent. Start its lead-in earlier | Does the beat highlight the event or just the cut? Does a caption give it away? |

Make a deliberate discontinuity when it serves the idea. For a few difficult frames try a **roll** to move a shared boundary without changing total length, a **slip** to change the action inside a fixed slot, or a **ripple trim** to change the time the whole sequence takes. Respect source handles, linked sync and downstream cues. With only a finished file, don't assume extra footage exists.

If individually strong shots still feel disconnected, put their last and first frames beside each other. Specify the state that has to survive the join, including object position, gaze, direction, speed and light. Try a new trim or a sound bridge. If no frame supplies the missing action, use a motivated cutaway or plan a pickup with usable lead-in and follow-through. For generated or coded footage, change the offending endpoint or timing where possible and inspect the actual rendered frames across the boundary.

## Find a relevant study

Open the section that addresses the current problem. These are starting points for judgment. A project can use none of the example styles.

| Problem | Studies |
| --- | --- |
| Repetition, music accents, jokes, pauses, a disconnected demo | [Pacing and story · 01–05](references/rhythm.md) |
| Unmotivated movement, wandering focus, speed ramps, flashes, transformations, color | [Motion and focus · 06–11](references/motion.md) |
| Competing effects, missing atmosphere, uneven pulses, abrupt endings, fragmented action | [Sound · 12–16](references/sound.md) |
| Proof, archive and texture, a recurring image, gestures, editable graphics, number reveals | [Launches and breakdowns · 17–22](references/launches.md) |
| An unfamiliar reference, a precise shot log or a frame-level diagnosis | [Study method and local review tool](references/study.md) |

The [original thread](https://x.com/beegnyc/status/2134363157141582132) supplied the reading list. The studies link to individual sources. Use them to recognize a decision, then solve it with this project's material. When the user specifies a sole creative reference, keep other examples out of the creative brief.

## Test the choice and finish

For a consequential uncertain decision, compare a short alternate with the same surrounding material. Move one boundary, remove one effect, restore a pause or swap the order. Hold unrelated variables steady, match listening levels and play through from before the setup. Decide what becomes clearer, what is lost and which version to keep. Keep the original if it wins. Distinguish a prediction from a rendered comparison or audience evidence.

- Check the **whole sequence** after local changes. Verify entrances, exits, repeated actions, screen direction, continuity of people and objects, claimed results, legibility after motion settles, caption timing and the ending or loop. Check delivery crops at viewing size.
- Check the **mix** for intelligible speech, sync, accidental silence, repeated transients, clipped peaks, noise jumps, phase problems in mono and chopped tails. Use the actual delivery loudness spec when provided. Keep audio that establishes cause and space. If a stutter might be intentional, compare the action and waveform on both sides. A repeated gesture in different places and an accidentally duplicated block of frames and samples need different treatment.
- Open the **encoded export**. Confirm duration, dimensions, aspect, cadence, color, audio tracks and captions against the request. Check timing near the end as well as the start for drift. Inspect difficult frames and listen through the joins. A successful render or contact sheet alone cannot establish that the cut works.
- Save the revised timeline or reproducible edit instructions and named export in the project's existing delivery location. Otherwise use a new version under `edits/` in the project. Keep inspection artifacts separate from deliverables. Link the result first, summarize important decisions and disclose any missing media, temporary elements or review limits. For notes alone give the time range, observed issue, exact proposed change and how to check it.
