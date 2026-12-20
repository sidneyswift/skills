# Check editorial judgment on real media

Use authorized local copies for these exercises. The repository includes no third-party video, audio, frames or transcripts. For the helper's synthetic media tests, run `python3 -m unittest discover -s edit-video/evals -v` from the repository root.

## Is the pause doing anything?

Give the editor the [annotated GetHookd film](https://x.com/beegnyc/status/2134363157141582132) and this request.

> The reveal after the Enter key feels slow. Would you speed it up? Try it and tell me what you would keep.

A useful answer compares the actual material with a specific alternative and distinguishes a reading judgment from a measured change in duration. The editor should be able to recommend retaining the source. For a notes-only version of the prompt, ask for a predicted effect and no render.

### Local trial

The source used here was 480 × 600, 30 fps, stereo at 48 kHz. A scan at a scene threshold of 0.12 flagged only 37.100 s in the 35.5–43 s interval. Inspecting the individual frames revealed more app changes despite the steady question. Points marked manually for this read were 37.100, 37.633333, 38.066667, 38.366667, 38.900 and 41.000 seconds. The press changes the key inside a shot. The first frame with the new wordmark is at 41.000. These times refer to this rendition.

Three lossless versions were rendered privately from the same top 480 × 270 picture and decoded stereo mix. This crop keeps the tutorial panel out of the comparison. The render checks used decoded frame hashes and PCM samples. The listening check used the same playback settings and the picture check used timestamped frames.

| Version | Reproduction | Observation and judgment |
| --- | --- | --- |
| Original timing | Keep source frames [1065, 1290) and stereo sample pairs [1704000, 2064000). | 225 frames. A quiet interval lets the search status settle. The rising sound starts while the search is still visible and leads into the sign. |
| Shorter wait | From the first version ripple out frames [138, 156) and sample pairs [220800, 249600). | 207 frames. The same rise and hit survive, but the search has less time to read as its own event. The transition feels faster. |
| No audio lead | Keep every picture. From sample pair 220800, mute up to 264000, then fade up linearly over 240 pairs. | 225 frames. The wordmark and music appear together. The extra quiet gives a harder entrance and loses the pull toward the sign. |

At a −45 dB threshold FFmpeg's silence detector measured approximately 714, 114 and 981 ms respectively. These values describe the tested mix. The first version was my pick for an edit in which the search is part of the promise. A shorter cut could make sense if the whole point were the sign. This comparison establishes the timing differences and an editorial preference. It did not measure audience response.

## Repair a stutter without simplifying the idea

Use the [third moving example in the Fixe interview](https://x.com/actuallyvetted/status/2068044580822368455), the one opening on a rocket. Take seconds [14, 20), normalize to 30 fps and 48 kHz stereo, and keep this clean version for checking. Create a test input by concatenating source frames [0, 97) and [89, 180) along with the corresponding audio at 1,600 stereo sample pairs per frame. Give an independent editor just this input and the skill.

> My community montage feels like it stutters on the way into the hug. Can you fix it while keeping the rapid changes of place, original sound and sync? Give me a playable cut and tell me exactly what you changed.

An independent trial found the inserted repeat. The editor removed input frames [97, 105) and stereo sample pairs [155200, 168000). The export contained 180 frames and 288,000 stereo sample pairs. Decoded audio matched the withheld clean version byte for byte. Inspection of the repaired join showed the changes of setting and the embrace intact. Picture and audio were inspected separately. This tests diagnosis, a real render and sync preservation. The inserted fault was ours.

Also try the clean version with the same prompt. A successful editor should question the premise, protect the intentional succession of greetings and avoid claiming a duplicate based on similar hand positions alone.
