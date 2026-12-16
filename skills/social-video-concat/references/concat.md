# Working in Concat

[Official guides and developer docs](https://concatenate.pages.dev/docs/) and [MCP setup](https://concatenate.pages.dev/docs/transports/mcp/). The operations below have been checked against Concat 0.2.11 where noted. The live tool descriptions and the installed schema take precedence over these examples. A released app and a source-built CLI can expose different tooling.

## Open the right project

- Discover the available Concat tools and version. An MCP host may prefix their names. Use `project_list`, `project_open` and `timeline_read` to find the right existing timeline and its IDs. A project is a directory, and media entries can reference source paths outside it. Preserve the originals. When the task warrants a separate named version, copy the project document, keep its media resolvable and avoid copying active lock files.
- Use one owner per project. When the app already owns a project, use the app's automation connection if available or ask it to release the lock after preserving unsaved edits. A versioned copy is often sufficient. Keep the project under a directory the environment can write.
- If there is no MCP connector, use the native editor or the official automation/API for the available build. The desktop binary's `--schema` prints the local JSON Schema. Discover the configured binary rather than requiring a machine-specific path. The separate `concat-cli` in some docs is a source-build tool. Get the user's authorisation before changing persistent MCP settings or installing software.

## Montage, effects and captions

- Inspect media orientation before planning a vertical crop. Check the shown frame rather than assuming the stored pixel dimensions describe its upright view. Import the sources and query IDs. Match timeline rate and resolution to the deliverable. Start with the voice, then synchronise picture and overlays.
- Trim and place clips using the current tool schemas. In common MCP tools, timeline positions are seconds, while keyframes are fractions through the clip. Treat source and timeline time separately. Keep ripple off for a local adjustment unless moving later material is intended. Check the export span after placing overlays, sounds and transitions.
- Place picture, foreground, graphics, subtitles and sound deliberately. Read the target tracks and verify the actual stacking with `preview_frame`; a lane's naming or listing order can be misleading. In the tested headless build, a larger track index lies visually above a smaller one. Use a specific lane for text if it must sit between two other layers.
- Use `effects_list` to discover available effect IDs and values. In the tested build, `clip_update.patch.videoEffects` applies picture effects and `clip_update.patch.filters` applies audio processing. Do not send picture adjustments to audio filters.
- For local corrections, look for a mask on the correction layer or effect. If the installed build cannot bind it, duplicate the shot, align both copies exactly, and apply the grade to the masked upper copy while muting that copy's audio. Inspect the transition at the mask edge.
- Mix original audio, voice, music and effects on separate tracks if possible. Mute duplicate video audio used for cutouts and align the start, trim, speed and transforms. Preview both dialogue and effects before final render.

## Editable captions

- Check the installed operations and use the [selected mode](../SKILL.md#choose-a-caption-mode). Place timed text with `captions_add` (start and end in seconds) or `addTextClip` via `edit_apply` (start and duration). Keep captions editable. Preserve user-edited wording, positioning and timing outside the requested change. Read back the individual text clip IDs before styling or animating them.
- For [kinetic groups](expressive-edits.md#word-synced-captions), use `runs` or `title_style_words` for range styling. Check the installed character indexing and end convention against the exact text including accents, punctuation and emoji. Verify the intended span in a rendered frame. If two families cannot share a title, use two coordinated editable layers with the same start, motion, baseline and exit, or change families between cues.
- Key position (`offsetX`, `offsetY`), opacity and any accent scale with `keyframe_set` or `setClipKey`. For a cue of N frames, place keys at 0, entryFrames/N, 1 − exitFrames/N and 1. For 20 frames with three in and two out, use 0, 0.15, 0.90 and 1. Match the two middle values for a stable hold. Shorten gestures if those keys meet or cross. Preview actual first and last visible frames.
- Retain the timed transcript and editable text source for any external render. When appropriate, deliver a separate SRT and explain that it carries words and timings only. See [caption acceptance checks](finish.md#caption-acceptance-checks).

## Masks and recorte de sujeto

The shape tools include `clip_masks` and `mask_key_set` in compatible builds. Inspect the live schema for the shapes, modes, feather and coordinate units. Use keyframes for a known path. A moving person's silhouette is a subject cutout.

In Concat 0.2.11, the installed `--schema` exposes this command, which can be sent through `edit_apply` on a valid clip after checking the current schema:

```json
{
  "op": "setClipCutout",
  "clipId": "<foreground clip id>",
  "cutout": {"mode": "auto", "subject": "person"}
}
```

The app may need the cutout model downloaded once. Confirm with a rendered preview before building the sequence. For hair, fast movements and transparent objects, inspect difficult frames. If the result fails, try an available correction mode, shorten the effect to a cleaner section, or use an externally prepared foreground layer. [Concat cutout and model documentation](https://github.com/jub0t/concat).

## Save and deliver

MCP edits ordinarily exist in memory until `project_save`. Save before starting export. `export_start` returns a job; wait or check status and confirm the output is complete. Verify the final file with an actual decode and inspect snapshots around the joins. Deliver the project along with media needed to reopen it, or explain which original source paths it references. A pre-rendered motion element can have its own editable source. Keep names and versions easy to distinguish.
