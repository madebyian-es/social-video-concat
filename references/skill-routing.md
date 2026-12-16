# Routing by scene and editorial task

Use this guide for a Concat task that needs a distinct visual direction, specialist motion, or a deliverable outside the timeline. Straightforward cuts, captions, colour tweaks and exports can use the core Concat references directly.

## Decide what the scene needs

1. Start with the requested change, the actual footage or timeline, and the role of the scene in the edit. Identify the decision that would improve it now, such as type hierarchy, an entrance, a complex transition, a tracked insert or a visual review.
2. For an existing project, look for the user's brief, approved examples, brand rules, `DESIGN.md` if relevant, and decisions already made in the edit. Carry forward its visual identity, pacing and chosen tools. Use the new request to resolve what changes and preserve the rest. For a one-off task, take the reference from the request and the visible material.
3. Choose the most specific available skill or reference for the current decision. Add a second when it handles a different part of the job, such as choreography followed by a renderer. Revisit the choice when the next scene poses a different problem. Prefer the established technique for repeated scenes unless a change serves the brief.
4. Resolve skills from what the session exposes and read the applicable instructions. Respect explicit-only settings and the user's named choices. Skills are optional collaborators. If one is unavailable, use the appropriate Concat reference or equivalent tool available for the task. Keep permissions and project scope unchanged.

## Match the task to the reference

| Current decision | Starting point | How to use it in this edit |
| --- | --- | --- |
| Choose or match a motion style | [15 motion graphics styles](motion-styles.md) | Select a style for the scene, adapt its prompt and pick the visual cues that support the message. The example's duration and production stack are adjustable. |
| Design a title, animated poster, cover or end card | The project's design assets and [Motion and compositing](motion.md) | Borrow hierarchy, type, spacing, colour and art direction from design guidance when useful. Compose for the video frame, real reading time and platform overlays. Keep type editable if the piece will be revised. |
| Design or polish an actual interface | `impeccable` for interface craft, `awwwards` for an actual web project with an ambitious visual brief | If the deliverable is a video graphic, borrow only the relevant design principles. Full web scaffolding, responsive interaction, SEO and website scoring apply to a web deliverable. Use `jury` for reviews of actual websites. |
| Develop an original mark for the piece | `logo-design` when logo or identity design is requested | Respect existing approved artwork. For a logo reveal, use the approved mark and route to motion unless redesign is within scope. |
| Plan entrances, exits or multiple elements in motion | `choreograph` for a sequence, `animate` for implementing web animation, `transitions-dev` for a suitable CSS recipe | Decide what leads, what follows and what holds. For native Concat layers, translate positions, times and easing into keyframes. Use the web implementation skill when the insert is HTML. |
| Build a JavaScript insert | The existing stack and the narrow GSAP skill that fits, such as `gsap-core` or `gsap-timeline` | Add GSAP only when it suits the piece or the existing project. For frame rendering, drive animation from the target frame or time. Confirm duration and the first and last intended frames in the actual renderer. |
| Design a brand-driven motion sequence | `motionmaxxing` for motion direction when the piece benefits from it | Use its visual development and motion principles for the requested sequence. Let the project brief determine the tool and how much of the film it affects. |
| Illustrate a system, object or mechanism | `anatomy` for a technical isometric SVG, `colorfigures` for an illustrated object, `3dviz-pro-max` for a spatial scene | Use the attributes that improve the explanation. Set the view and expose only the motions the viewer needs to see at the time the narration refers to them. |
| Demonstrate a product interface | Actual captures for product claims, `stageshow` for a clearly illustrative mockup, `video-shotcraft` for a specifically chosen capture-driven Remotion shot | Choose footage based on what the scene should prove. For an externally rendered shot, keep the source and exact trim range available. |
| Render a precomposed animation | `hyperframes` for HTML-based video when it fits, or `remotion-best-practices` and its relevant specialist for a Remotion composition | Keep the project's existing renderer when it works. Use [Motion and compositing](motion.md) for the hand-off to Concat and test the insert on the destination timeline before rendering the whole piece. |
| Review timing, type or the finished cut | [Editorial decisions](editorial.md), [Sound, colour and delivery](finish.md), and any specialist whose scope fits the requested review | Review the actual frames and audio at final size. Evaluate legibility, holds, cut points and sound sync. Use browser animation or performance guidance only if the material under review includes that implementation. |

## Use different routes in one edit

- A vertical product reel can use a collage from the style guide for its opening, existing screen capture for the proof, and editable Concat titles for the close. Consult `choreograph` only if the collage needs several moving layers.
- An animated event poster can use a visual hierarchy and type scale established in the project's design, a Bauhaus grid from the style guide, and a small GSAP timeline if the effect outgrows Concat's native keyframes.
- If the user asks to fix only subtitle timing, stay with the Concat and delivery references. Keep the editorial timing and the established visual treatment.
