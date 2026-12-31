# Motion and compositing recipes

Choose an effect for a visual problem. Define what moves, what stays anchored, where it starts and ends, and what the viewer should notice. For a phone, check the crucial state at actual display size.

For a gesture described in words, [look it up in Animacedario](skill-routing.md#when-to-consult-animacedario) and decide how to time it in the shot. For style selection and prompt ideas, use the [15 motion graphics styles](motion-styles.md). For particles, contour reveals, moving bands, focus changes or light that follows a contact, check [Cinetic Studio techniques and selection tests](skill-routing.md#when-to-involve-cinetic-studio) before building the insert. For [type following a curve or opening onto footage](skill-routing.md#when-the-lettering-carries-the-story), check Cinetic Studio 3.1. For procedural shapes, tracked graphics, 2.5D or 3D, consider [Bloodshot](skill-routing.md#when-to-involve-bloodshot).

## Build native when the result stays editable

| Effect | Layering and execution | Review |
| --- | --- | --- |
| Type behind a person, with captions in front | Bottom to top: original, rear title, synced duplicate with a subject cutout, front captions or graphics. Match trim, speed and transforms. Mute duplicated source audio. | Step through frames where an arm or hair crosses letters, check that enough of the rear title remains readable and inspect typography after export. |
| Split screen with a moving boundary | Compose two separately reframed shots. Crop or mask the upper shot and animate its boundary. Use linked timing and give a wider share of the frame to the information the viewer needs to read. | Check start, middle and end. Avoid a brief empty strip or misaligned references across the split. |
| Screen replacement or local accent | Track or key the placement of the insert against the footage. Use a mask for the screen and a foreground cutout if fingers pass in front. Use a local adjustment layer for an area that needs light or contrast. | Check corners, motion blur, reflections and exposure from frame to frame. On a fixed shot, keep the insert still. |
| Match cut from object to illustration | Choose a shared silhouette or landmark before animating. Align the last real frame to the first graphic frame in position, size, angle and visible action. Start with a hard cut. Add a brief sound carry or transition if it clarifies the shift. | Toggle the two frames. If the shape jumps unexpectedly, refine framing or pick another frame. |
| Graphic over a comment or profile | Place one supplied screenshot or an original card with verified text. Crop to the useful detail, remove unrelated profile data when appropriate, and leave room for the platform UI. For a fictional example, identify it as such where confusion is likely. | Read at phone size, check live subtitles alongside the card, and keep the on-screen hold long enough for the specific words. |
| Tile or mosaic reveal | Partition the incoming frame into a small grid of non-overlapping tiles. Reveal them with a deliberate sweep or stagger; align all tiles to the same incoming frame/time. A rendered transition often makes this easier to manage. | Check seams, frame boundaries, reading order and that the whole grid resolves to the exact incoming image. Use sound when it helps the action. |

## Render outside the editor when helpful

An external tool can generate an animated interface, moving diagram, kinetic type, complex reveal, tracked insert or refined matte. Use a renderer already available and suitable for the medium. Author only the pieces the brief needs. For functional demos, animate actual states such as press, state change and result. If depicting a possible interface rather than shipping functionality, keep that distinction legible.

- Plan the insertion point, target rate and pixel size, expected duration and layer strategy. One strong action per graphic beat is usually easier to read.
- For **full screen**, export an ordinary clip that meets the timeline settings. For **overlay or split screen**, render transparency when supported by the toolchain. ProRes 4444 or VP9 with alpha are candidates, not promises of import on every build. Test a short patch over bright and dark footage in the destination editor. A file appearing in the media bin does not prove that alpha is being composited. If alpha fails, precompose the relevant shot with its original plate, or, where appropriate, use a deliberate key colour tested against the asset.
- Keep text as editable layers in Concat when that is practical. Keep editable motion source, useful asset files and the pre-rendered clip together when the user will iterate. Match any brand sizes, contrast and colour to the edit rather than to a generic template.

[Concat release notes for native transitions and transparent exports](https://github.com/jub0t/concat/releases).
