# Glow, transitions, sound cues and word-synced captions

Choose the treatment that fits the shot. Derive sound cues and speech timing from the destination edit.

## Glow titles and animated type

- Start from the intended type hierarchy. For a luminous title, use crisp uppercase sans-serif with a small soft white halo and simple placement. On a dark shot, build a large stacked heading one line at a time when that reveals information at the right moment. For a layered look, pair a clean sans-serif heading with one display or italic accent and check occlusion if the subject crosses in front.
- Place a sharp title over a lower, matching copy for the halo. Apply the blur or glow to that lower copy where supported. Use low opacity and preview over both bright and dark frames. Keep the halo attached to the lettering through movement. Check that the letterforms and counters stay readable at phone size.
- Match the reveal to the material when it matters. Use a held or stepped character/word reveal for typing, a stroke reveal for handwriting, or a switch on a physical action for a label. For handwriting, follow the order and direction of the drawn strokes. Pick a sound cue using the table below.
- Check the installed effects before building. If glow cannot be isolated to a title in Concat, keep the crisp type editable and make a matching transparent halo overlay. Keep their source, duration and placement together so a text change can be reflected in both.

## Transitions and cut accents

Put each transition at an action, reveal or change of subject. Preview a few frames on either side at the project frame rate and then watch at full speed. Keep enough handle on both shots for masks or effects that overlap the cut.

| Effect | How to build it |
|---|---|
| Exposure flash cut | Raise the outgoing exposure or opacity of a warm-white overlay into a single brief peak around the cut. Let the incoming shot resolve immediately. Put the peak on the action or beat that motivates the cut. |
| Film burn / light leak | Bring a textured, warm flare in from an edge. Start with an amber or orange gradient, an irregular bright core and soft falloff. Animate the flare across the cut and let it clear quickly enough for the new shot to read. |
| Grid reveal | Hold both shots over the transition. Reveal the incoming shot through staggered rectangular cells, starting with a simple 3×3 grid if it fits the frame. Use a subtle local highlight for a cell or cluster where useful. End with the grid fully cleared. |
| Invert accent | Use a single brief contrast or colour inversion and a directional smear that follows the motion across the cut. A soft local flare or tinted smear works when the shots are already contrasty. |
| Displacement wipe | Animate a soft-edged mask with an irregular, wavy boundary, and distort the image near that boundary. Reveal the incoming shot behind it. Keep faces and readable type clear of the distortion where possible. |

Use keyframes, masks and clip effects where the installed Concat build supports them. See [Concat workflow](concat.md) and [motion and compositing](motion.md) for working with native effects and prepared inserts. When rendering an insert externally, use the project's size and frame rate and verify the overlap, alpha and sound alignment after import. Keep the shots and effect source editable.

Prefer one subdued pulse or local flare per accent. Inspect clustered cuts and individual peaks in the final export, especially if the highlight covers much of the frame or uses saturated red. Use the visual threshold guidance when checking flash-heavy sequences. [W3C flash threshold guidance](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)

## Sound tied to picture

| Cue | Where it lands |
|---|---|
| Camera click or shutter | A short click suits a UI press or small graphic snap. Put a shutter on a capture, freeze frame or motivated exposure peak. |
| Metallic riser | Let the texture swell into the reveal, with its crest on the cut. Trim or fade the tail if it crowds the next word. |
| Zoom or whip whoosh | Shape the attack to the start of movement and land its peak on the arrival or cut. Pan lightly if the picture gives a clear direction. |
| Soft keyboard | Follow visible bursts of typing with small clusters of dry taps and rests. |
| Pencil on paper | Follow the start and stop of the drawn strokes with a quiet friction sound. |
| Typewriter | Use short mechanical keystrokes or word bursts. Save a carriage sound for a visible line return or equivalent beat. |

Listen to the action and the existing audio first. Layer effects on separate tracks, use short fades where needed and rebalance under voice. Use one sound for each intended accent and listen with and without the layer. Useful terms include `dry camera shutter`, `short metallic riser`, `zoom whoosh`, `soft keyboard taps`, `pencil writing paper` and `typewriter carriage`. Check [media sources and licenses](media-sources.md) for any sound you import.

## Word-synced captions

For **cinético editorial**, start with [shared caption preparation](finish.md#caption-preparation). Build one editable text clip per cue, with one cue visible at a time. Follow the [Concat text and keyframe instructions](concat.md#editable-captions).

1. **Group by delivery.** Give a stressed word, a pause or a change of thought its own beat. Normally show one to three words. Bind unstressed words to their head so “se montaban” appears and leaves as one unit. A word under about 0.25 s is a reason to consider grouping, never a forced minimum. Honour a strict one-word request throughout its scope.
2. **Time three visible phases.** Begin on the group's first syllable. Ease in, hold steady for reading, then ease out before the next cue or pause. At 30 fps try two or three frames in and two out. Scale for frame rate and available time. For a fast connector, reduce each end to a frame or regroup where permitted. Preserve the stable hold.
3. **Anchor the reading centre.** Start with short vertical travel and opacity. Reserve scale or stronger gestures for selected accents. For example, let “tapaban” drop, “montaban” settle with a short impact and “desplazaban” slide sideways. Inspect both extremes for clipped first or last letters.
4. **Give the group hierarchy.** Try connectors at 65–80% of the dominant size and a lighter weight. Emphasise the core word with weight, an accent colour or the brand's second family. Maintain reading order and a common baseline. Let meaning drive changes in type and colour.
5. **When poster treatment is requested**, handle the freeze as a separate picture edit. Hold an expressive gesture, use two brand inks and set the spoken phrase in the headline space. Suppress the lower caption for that phrase and keep the audio running continuously.

Check the result against the [export acceptance tests](finish.md#caption-acceptance-checks).
