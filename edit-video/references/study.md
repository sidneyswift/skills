# Study a cut and use what you learn

For an editing job, examine the part that changes the decision. For a full breakdown, cover the requested range and save the evidence as you go. Keep the user's reference set intact. If one link in a collection fails, flag it, try a legitimate alternate source and continue. If the sole required reference is inaccessible, ask for the working file. Label silent, partial, written or sampled evidence accurately.

## Make the reference useful

1. **Play it once at speed.** Who is it for? What changes between the first image and the last? Record where you first felt a change, before trying to explain it. Distinguish your interpretation from the maker's stated goal.
2. **Separate the channels.** Watch muted for performance, framing, contrast, screen direction, focus, graphic changes and reading time. Listen without the image for words, delivery, musical phrases, rhythm, atmosphere, attacks, tails and silence. Return to sync. Find the decisions that only make sense in combination. For a clip with no audio stream, describe the visual rhythm and leave the sound unknown.
3. **Put both on one clock.** Identify the source version, track, range, frame rate or variable timing and any program timecode offset. Anchor observations to source timestamps. Mark shot boundaries between frames, and separately mark overlapping sound, text, cues and changes inside unbroken shots. A moving title or a new thought may begin before the visual cut. Give a dissolve its actual span.
4. **Explain the join.** Use the outgoing frame and the incoming one. What was the viewer tracking? Where is it now? What leads across the cut, what changes and what does the new shot answer or leave open? Point to the exact sound or movement. A shared hue alone tells you little without the gaze, subject or surrounding action.
5. **Challenge the explanation.** Try an earlier or later entry, a held reaction, the unscored passage or a different order. Record what you actually compared. Without the source handles or mix elements, label the counterfactual as a prediction. Keep the cases where removing the device improves the scene.
6. **Transfer the decision.** Save the cue that would make you reach for it again, how to place it, the failure signal and when to skip it. For an original application, work from the new audience, subject and available action. Change the setting, coverage, words, sound and order as needed. If you could swap the old product straight back in, find a more specific consequence. A timed storyboard should tell the next editor the shot, sound, words, intended realization and trigger for the next beat.

For a requested breakdown, return the actual evidence and decisions at the requested depth. For a library of examples, retain source links, verified times and original observations in the project's research notes. Keep reusable knowledge in the requested destination. Don't distribute source media or transcripts with a public skill.

## Local frame and listening kit

Use an editor's own markers or the bundled [review.py](../scripts/review.py). The optional script uses Python 3.9+, Pillow 10.1+ and a recent FFmpeg with ffprobe. It processes a local file and writes to a new directory. Choose a private project review folder outside the delivery export. Run from the skill directory with absolute paths or adjust them to your workspace.

```bash
python3 scripts/review.py /project/cut.mp4 --out /project/review/scan --detect 0.12 --audio
python3 scripts/review.py /project/cut.mp4 --out /project/review/detail \
  --start 35.5 --end 43 --step 0.1 --cut 37.1 --cut 37.633333 --audio
```

- All times are seconds from the start of media playback. The range includes frame starts at or after `--start` and before `--end`. Keep context on both sides. The script uses the first non-cover video stream. For a multicam project or alternate dub, export the desired sequence or track first.
- `grid-*.jpg` shows the first frame starting at or after each sample point and the final frame, with duplicate indices collapsed. The default spacing is 0.25 s. Labels use decoded presentation times rounded to microseconds. A 30 fps frame may start at 0.266667 s for a 0.25 s sample. Shorten the interval for rapid action. For a short disputed passage, `--step 0.000001` shows every frame.
- `frames.csv` records every in-range frame, including changes between samples. `--detect` asks FFmpeg for **candidate** boundaries based on image changes in reduced frames. A lower threshold finds subtler changes and more false positives. A flash may trigger one, a match cut may produce none. Check the original and rerun in a new folder with just the verified `--cut` values, one per first incoming frame. These snap to the nearest decoded timestamp. With neither option the whole interval is one span.
- `shots-*.jpg` gives each span's first, temporal middle and last frame. `cuts-*.jpg` pairs up to six frames immediately before a boundary with up to six starting there. Very fast sequences may include neighboring cuts. `shots.csv` has editable notes, the last frame time and an exclusive out point. If the last duration is unknown, the last out point stays blank. Check the original before locking it.
- `--audio` creates `listen.wav` from the first audio stream, aligned to the requested range start, with initial delay preserved. If the range contains no audio samples, the report records the gap and no WAV is emitted. `review.json` identifies the range, stream availability when requested and candidate counts. Listen to the original for final sound judgments. For mute review, turn off the track in the player or editor.
- Open the sheets. Check the earliest and latest frames, the disputed joins and the source at full resolution. Confirm all spans meet with no unexamined intervals, including audio that outlasts the picture. Recheck final timing on the actual delivery timeline. Sampling, scene scores and a shot log don't replace playback.

## Worked example · A pause with two jobs

In the [GetHookd edit](https://x.com/beegnyc/status/2134363157141582132), the same question survives a succession of app windows. At 39.67 s an Enter key turns blue. A search status occupies the key, the mix drops away, then a rising sound starts before the blue field becomes a sign at 41.00 s.

I tried cutting 18 frames from the wait at 30 fps. The lead into the sign survived, but I had less time to read the scale of the search. A second version kept every picture and silenced the rise until the sign appeared. It left the text readable and made the musical return feel abrupt. I'd keep the original here.

The useful distinction is between **time to take in the current image** and **a cue to expect the next one**. If the first is short, find the last readable frame and move the competing action. If the second is missing, try letting the next sound arrive before changing the picture. Either decision can change independently.

## Where the studies came from

[@beegnyc’s GetHookd post](https://x.com/beegnyc/status/2134363157141582132) describes learning from human editors. The thread supplied [pacing](https://x.com/beegnyc/status/2134363169317675172), [motion](https://x.com/beegnyc/status/2134363181422367053), [sound](https://x.com/beegnyc/status/2134363193455857904) and [launch](https://x.com/beegnyc/status/2134363205405433970) references. A [follow-up](https://x.com/beegnyc/status/2134428897194414267) informed the separate viewing passes, sheets and transfer exercise. These notes and tests are an independent synthesis. The author describes [revising one pass at a time](https://x.com/beegnyc/status/2134406567218856265). For a longer edit, keep a short list of unresolved moments against each version. Recheck the same cue in the next export, especially if earlier trims shifted it. The post gives no controlled estimate of how a new edit will perform.

The list contains 16 tutorials, three articles or interviews and three recorded breakdowns. Entry 17 embeds a launch film and four silent animations. Entry 18 contains four moving examples. Entry 19 uses stills and names a film, linked from the filmmaker's portfolio in the study. Timestamps refer to the listed media or the named example, not timecode inside a creator's editing application. The studies were prepared using timecoded image sequences and separate audio review, including accelerated listening on longer pieces and finer inspection of selected moments. Observations describe what was visible or audible or what a creator explained. The suggested edits, checks and reasons to skip them are transferable judgments.
