# Sound, colour, captions and delivery

## Sound

- Treat voice as the reference in speech-led video. Listen for clipping, inconsistent recording levels, unnecessary noise and unnatural edits. Start with small gain adjustments and clip fades. Use de-essing, noise reduction or compression only where they solve a heard problem. Preserve pauses that give the picture meaning.
- Set music against key moments in the rough cut. Test a short section with narration and a gap without it. Choose rhythm and instrumentation that leave room for the words. Use automation or ducking where needed. In a montage, place the most important cuts on meaningful accents; let other cuts follow action. Use natural sound or a few effects for physical actions or state changes. [Joris Hermans on choosing music with the cut in view](https://www.jorishermans.com/blog/5-tips-for-cinematic-video-editing) and [C. J. Arellano on bringing sound in during the rough cut](https://www.cjarellano.com/post/editing-12-hot-tips-for-video-editors).
- Listen to the export on speakers and check a quiet bit and the loudest moment. Measure loudness or true peaks when useful. Apply a numerical target when the brief or delivery spec gives one. Voice-only and silent exports are valid when specified.
- Use supplied or appropriately licensed music. If a track needs to be added in-app, deliver a master with voice and effects plus a cue for the song excerpt and its entry in the edit. See [media sources and licenses](media-sources.md) for cross-platform and commercial use.

## Picture and typography

- Match a few neighbouring shots for exposure, white balance and contrast first. If the footage is log or HDR, inspect its metadata and choose an explicit colour-managed path before stylising. Check that faces, products and important highlights survive. Preview local fixes through motion. Make a small test look on anchor shots, then refine continuity after the cut settles. [Joris Hermans on preliminary grading and final refinement](https://www.jorishermans.com/blog/5-tips-for-cinematic-video-editing).
- Use the actual destination crop. A normal vertical master is 9:16, often 1080 × 1920 when suitable. Preview captions, key visuals and CTAs with the current platform overlays and check any required profile/cover crop independently. UI varies by device, placement and app; treat published safe-zone diagrams as placement-specific. [Meta Reels ad specs](https://business-auth.facebook.com/business/ads-guide/update/video/instagram-reels/outcome-engagement) and [TikTok Creative Codes](https://ads.tiktok.com/business/en-US/creative-codes).

## Caption preparation

Use the [mode selector](../SKILL.md#choose-a-caption-mode) first. Both modes share one timed transcript.

1. Align word times to the final voice track or set them by listening against the waveform. Preserve spoken wording, numbers, names, meaningful hesitations and pauses. Check punctuation and accents. Recalculate affected cues after cuts, trims and speed changes. Never distribute words evenly across a phrase.
2. Use clean footage or the editable timeline. Check for baked-in captions before adding text. If only a flat master exists, use a clear section when suitable or flag where a clean source is needed. On silent sections, use action-timed titles only when requested.
3. Extract font families, available weights, palette and margins from the project or brief. Render a sample and compare it with the intended type, including accents and punctuation such as “¿Qué pasó? ¡Sí!”. If a face fails to load, load the local font into the project where supported or disclose the substitute used. Check emoji glyphs when relevant.
4. Protect contrast with shadow, local darkening, a fine outline or a discreet plate as needed. Keep faces, hands, important controls and graphic labels clear. Check platform safe areas in the destination crop.

### Branded reading

Show a whole thought or meaningful fragment at once for long enough to read. Set one or two lines with natural breaks. Split an overlong phrase at a syntactic boundary before reducing type size. Hold the alignment axis, baseline, family, size and weight constant. When switching between one and two lines, check the rendered baseline and compensate for any shift caused by centring the block.

Use a clean cut or subtle fade and an occasional colour accent. Keep letters still throughout the hold. Avoid bounces, scaling and word-by-word reveals.

## Caption acceptance checks

For a comparison test, use the same recording for both versions in a scratch project. For a live edit, check only the requested modes and sections. In these examples `|` separates cues and `/` indicates a suggested line break.

| Mode | Example segmentation | Pass condition in the exported video |
|---|---|---|
| Reading | Los segundos se tapaban, \| se montaban / o se desplazaban. | With sound muted at phone size, the complete thought reads comfortably. The baseline stays steady across the line change. |
| [Kinetic](expressive-edits.md#word-synced-captions) | Los segundos \| se tapaban, \| se montaban \| o se desplazaban. | Listen at normal speed and check cuts against syllables and pauses. Inspect the first, middle and last visible frames of several cues. Check motion, a readable hold and visible hierarchy. Both words in “se montaban” enter and exit together. |

- In each version join the cue texts in order, counting coordinated layers once in reading order. Normalise whitespace and compare with the same spoken transcript, including punctuation. Verify positive durations, no overlaps or repeated phrases at switches, and quiet gaps for pauses.
- Correct identical static boxes in kinetic sections, flashing connectors, clipped letters and duplicate captions. Recheck the affected export with audio and muted. For an explicit single-word request, check one word per cue and shorten the gestures to preserve readability.

## Review the delivered master

1. Check duration, coded size, rotation, frame rate, and the expected audio streams. For a broadly compatible SDR social deliverable, MP4 with H.264 and, if needed, AAC is a practical option unless the user or destination specifies otherwise. Alpha overlays are separate assets.
2. View a contact sheet and watch the final file. Include the opening, a mid-clip dialogue passage, darkest and brightest captions, a transition and the close. At effect boundaries look a frame before and after for dropped layers, flash frames, misalignment or truncated sound.
3. Check the actual sound, visible language, credits and accessibility needs. If delivering an editable project, check that key referenced assets exist. Report what was verified and what the user still needs to supply.

Optional verification helper, with FFprobe and FFmpeg installed:

```sh
python3 scripts/review_export.py reel.mp4 --size 1080x1920 --duration 22.0 \
  --audio required --decode --sheet review.jpg --at 0.2 1.2 9 20.8
```

Run the command from the skill directory or use its absolute path. The helper reports the media properties, errors when explicit expectations fail, and can decode the streams and sample review frames. A passing report is a technical check rather than an audience or editorial score.
