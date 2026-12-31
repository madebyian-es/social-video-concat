# Routing by scene and editorial task

Use this guide for a Concat task that needs a distinct visual direction, specialist motion, or a deliverable outside the timeline. Straightforward cuts, captions, colour tweaks and exports can use the core Concat references directly.

## Turn the brief into an edit

Start with the [short creative brief](../SKILL.md#start-with-a-short-creative-brief). Pick an approach for each scene. A skill supplies guidance. A renderer or editor must also be available to execute it.

| What leads the scene | Editorial decision | Software and fallback |
| --- | --- | --- |
| Interview or personal story | Open on the strongest spoken idea. Preserve pauses and build coverage around the voice. | Use [Concat](https://github.com/jub0t/Concat) for cuts, audio and editable captions. Follow the [caption selector](../SKILL.md#choose-a-caption-mode). |
| Demonstration | Show the result, then the action that caused it. Start with real footage or a screen recording. | Use native crops, masks and callouts. For a capture-driven sequence with many timed steps, consider [Remotion](https://www.remotion.dev/) if available. |
| Music-led montage | Mark a few musical accents, cut for movement between them and reserve a transition for a reveal. | Use Concat, the [cut guide](editorial.md) and [sound cues](expressive-edits.md). Use approved stock only for specific gaps. |
| Graphic or animated poster | Derive hierarchy and movement from the brand. Separate editable copy from complex artwork. | Try native keyframes first. For layered HTML animation, [GSAP](https://gsap.com/) can choreograph motion and [HyperFrames](https://github.com/heygen-com/hyperframes) can render the insert. For frame-driven React graphics use Remotion. Simplify to timed layers when a renderer is unavailable. |

Check the current project stack, available skills and working tools separately. Links below point to the source collections for optional skills. Do not fetch code, install dependencies, configure a connector or upload project material just because a link is present. Use the user's approved resources and available local tools. If a specialist is missing, follow the [contextual recommendation and consent steps](setup.md#offer-only-what-helps). Offer a working fallback, disclose any visible limitation and use it when the user declines installation. For external renders, test one shot at the correct size and frame rate, verify the join and retain the editable source with the project.

## Decide what the scene needs

1. Start with the requested change, the actual footage or timeline, and the role of the scene in the edit. Identify the decision that would improve it now, such as type hierarchy, an entrance, a complex transition, a tracked insert or a visual review.
2. For an existing project, look for the user's brief, approved examples, brand rules, `DESIGN.md` if relevant, and decisions already made in the edit. Carry forward its visual identity, pacing and chosen tools. Use the new request to resolve what changes and preserve the rest. For a one-off task, take the reference from the request and the visible material.
3. Choose the most specific available skill or reference for the current decision. Add a second when it handles a different part of the job, such as choreography followed by a renderer. Revisit the choice when the next scene poses a different problem. Prefer the established technique for repeated scenes unless a change serves the brief.
4. Resolve skills from what the session exposes and read the applicable instructions. Respect explicit-only settings and the user's named choices. Skills are optional collaborators. If one is unavailable, use the appropriate Concat reference or equivalent tool available for the task. Keep permissions and project scope unchanged.

## Match the task to the reference

| Current decision | Starting point | How to use it in this edit |
| --- | --- | --- |
| Identify, suggest or refine a gesture | [Animacedario by Máximo Gavete](#when-to-consult-animacedario) | Search by phrase or term. Choose the observable behaviour, then decide how to achieve it in the shot. |
| Choose or match a motion style | [15 motion graphics styles](motion-styles.md) | Select a style for the scene, adapt its prompt and pick the visual cues that support the message. The example's duration and production stack are adjustable. |
| Design a title, animated poster, cover or end card | The project's design assets and [Motion and compositing](motion.md) | Borrow hierarchy, type, spacing, colour and art direction from design guidance when useful. Compose for the video frame, real reading time and platform overlays. Keep type editable if the piece will be revised. |
| Design or polish an actual interface | [`impeccable`](https://github.com/pbakaus/impeccable) for interface craft, [`awwwards`](https://github.com/juliobsz/skills) for an actual web project with an ambitious visual brief | If the deliverable is a video graphic, borrow only the relevant design principles. Full web scaffolding, responsive interaction, SEO and website scoring apply to a web deliverable. Use [`jury`](https://github.com/juliobsz/skills) for reviews of actual websites. |
| Develop an original mark for the piece | [`logo-design`](https://github.com/kaankiziltug/logo-design-skill) when logo or identity design is requested | Respect existing approved artwork. For a logo reveal, use the approved mark and route to motion unless redesign is within scope. |
| Plan entrances, exits or multiple elements in motion | [`choreograph`](https://github.com/emilkowalski/skills) for a sequence, [`animate`](https://github.com/emilkowalski/skills) for implementing web animation, [`transitions-dev`](https://github.com/Jakubantalik/transitions.dev) for a suitable CSS recipe | Decide what leads, what follows and what holds. For native Concat layers, translate positions, times and easing into keyframes. Use the web implementation skill when the insert is HTML. |
| Transform artwork, animate a reveal or build a custom transition | [Cinetic Studio motion and VFX](#when-to-involve-cinetic-studio) for compositing from the actual logo, type, footage or masks | Plan the key transformation before rendering. Test the join in context and leave unaffected layers editable. |
| Time a headline to speech, bend lettering or open a word onto footage | [Cinetic Studio 3.1](#when-the-lettering-carries-the-story) | Rehearse the phrase or follow the source shot through a letter. Keep regular captions native. |
| Build a procedural shot, track a label or animate depth | [Bloodshot](#when-to-involve-bloodshot) | Check motion, occlusion and camera movement on a short proof. Return only the finished insert to the cut. |
| Build a JavaScript insert | The existing stack and the narrow GSAP skill that fits, such as [`gsap-core`](https://github.com/greensock/gsap-skills) or [`gsap-timeline`](https://github.com/greensock/gsap-skills) | Add GSAP only when it suits the piece or the existing project. For frame rendering, drive animation from the target frame or time. Confirm duration and the first and last intended frames in the actual renderer. |
| Design a brand-driven motion sequence | [`motionmaxxing`](https://github.com/Tejashmakwana/motionmaxxing) for motion direction when the piece benefits from it | Use its visual development and motion principles for the requested sequence. Let the project brief determine the tool and how much of the film it affects. |
| Illustrate a system, object or mechanism | [`anatomy`](https://github.com/wheresryan22/anatomy) for a technical isometric SVG, [`colorfigures`](https://april-zhu.com/colorfigures) for an illustrated object, [`3dviz-pro-max`](https://github.com/viettranx/3dviz-pro-max) for a spatial scene | Use the attributes that improve the explanation. Set the view and expose only the motions the viewer needs to see at the time the narration refers to them. |
| Demonstrate a product interface | Actual captures for product claims, [`stageshow`](https://github.com/benjitaylor/skills) for a clearly illustrative mockup, [`video-shotcraft`](https://github.com/Vincentwei1021/video-shotcraft) for a specifically chosen capture-driven Remotion shot | Choose footage based on what the scene should prove. For an externally rendered shot, keep the source and exact trim range available. |
| Render a precomposed animation | [`hyperframes`](https://github.com/heygen-com/hyperframes) for HTML-based video when it fits, or [`remotion-best-practices`](https://github.com/remotion-dev/skills) and its relevant specialist for a Remotion composition | Keep the project's existing renderer when it works. Use [Motion and compositing](motion.md) for the hand-off to Concat and test the insert on the destination timeline before rendering the whole piece. |
| Review timing, type or the finished cut | [Editorial decisions](editorial.md), [Sound, colour and delivery](finish.md), and any specialist whose scope fits the requested review | Review the actual frames and audio at final size. Evaluate legibility, holds, cut points and sound sync. Use browser animation or performance guidance only if the material under review includes that implementation. |

## Credit the work used in the edit

Use the [credits directory](credits.md) to identify authors and original links. When a skill or creative reference shapes the result, credit it once in the existing handoff or project notes and say what it contributed. For example, “Composición de partículas con [Cinetic Studio](https://github.com/Leonxlnx/cinetic/tree/main/skills/cinetic-studio) de Leon Lin”. Include only contributions actually used. Keep suggestions separate. A name-only or prompt-only reply stays concise.

For footage, music, fonts or other assets, follow the [source and licence guidance](media-sources.md). Preserve any required credit wording and placement. Otherwise keep credits off the picture unless the user requests them.

## When to consult Animacedario

Use [Animacedario](https://animacedario.com/) by [Máximo Gavete](https://github.com/omixam) when someone describes a movement in everyday language, wants to identify a reference, asks for a motion prompt or wants to refine how a shot feels. For an open brief, suggest a gesture only when it helps the eye follow the action. Skip it for routine trims, static design and unrelated audio work.

1. Identify the moving subject, anchor, cue and end state. Carry forward constraints such as “solo al salir” or “sin rebote”. For a question, prompt or review alone, stay within that request and leave the timeline untouched.
2. If available, consult the [official `animacedario` skill](https://animacedario.com/skill/) and the relevant module. Search the Spanish expression or technical term in its Markdown tables, for example `tiempo.md` for timing, `grafismo.md` for type and transitions or `montaje.md` for sound against picture. Use `direccion.md` for mood and `correcciones.md` for refinements. Compare the defining movement with the brief. Search hits are candidates. A negated word can describe what to avoid.
3. Preview a candidate in the skill's `assets/diccionario.html` or the [web dictionary](https://animacedario.com/) when available. Search with generic words only. If offline without a dictionary, describe the proposed gesture directly and disclose that the reference was unavailable. Never invent a match or imply a preview was watched.
4. For an edit, translate the gesture to start, peak, settle and hold frames at the actual frame rate. Prefer editable Concat keys or audio trims. Use [motion styles](motion-styles.md) for art direction, GSAP with an available renderer for coordinated HTML layers, or [Cinetic Studio](#when-to-involve-cinetic-studio) for a transformation that needs compositing. Check the first, peak and last frames, reading time and sound sync at playback speed. Keep the chosen [caption mode](../SKILL.md#choose-a-caption-mode).
5. In the [handoff](#credit-the-work-used-in-the-edit), name the gesture and link to its verified example, such as “Movimiento inspirado en [Stagger](https://animacedario.com/#stagger) · Animacedario, Máximo Gavete”. Create original motion with authorised assets. Check separate permissions before reusing a demo or its code.

### Search locally

From the Concat skill folder, the optional [Python 3.8+ lookup](../scripts/search_motion.py) reads the installed dictionary tables without a network request. It looks beside this skill, then in the user's `.agents/skills` and `.claude/skills` folders. Use `--skill-dir` for another trusted installation. Without Python, search the relevant table directly. Without a local copy, use the website and [offer the official skill](setup.md#offer-only-what-helps) if offline access would help.

```sh
python3 scripts/search_motion.py "que se pase un pelín"
python3 scripts/search_motion.py "texto escalonado" --limit 1
```

### Routing checks

| Request | Expected result |
| --- | --- |
| “¿Cómo se llama cuando se oye antes la voz del plano siguiente?” | [J-cut](https://animacedario.com/#j-cut). Answer without opening a project. For an explicit edit, lead with the incoming sound and check the cut by ear. |
| “Que entren en cascada los tres rótulos, sin rebote.” | [Stagger](https://animacedario.com/#stagger). At 30 fps try starts at frames 0, 3 and 6 on separate title layers. Let them settle without crossing the target. Preserve reading captions. |
| “Que se pase un pelín y vuelva una vez.” | [Overshoot](https://animacedario.com/#overshoot). Move just beyond the target and return once. For “sin pasarse” remove the crossing. |
| “Solo dame un prompt para que entren por letras.” | Use [Text stagger](https://animacedario.com/#text-stagger) to describe order, offset and a readable hold. Return only the prompt. |
| “Haz que el logo se convierta en partículas, pero conserva la salida.” | Use the dictionary if the gesture needs clarification. Route the particle work to Cinetic or an existing compositor. Preserve the approved exit. |

## When to involve Cinetic Studio

Choose [`cinetic-studio`](https://github.com/Leonxlnx/cinetic/tree/main/skills/cinetic-studio) at the planning stage when the motion depends on the shape, texture, light or depth of the material. The user can describe the result without naming a tool. For an open motion brief, look for a distinctive transformation in the approved assets. Sketch its first, middle and last frames and identify what the eye follows. Use Studio for that shot if it makes the idea clearer or delivers the requested look.

Keep ordinary cuts, keyframes, halo titles and both caption modes in Concat. A request for “more energy” alone leaves the technique open. Prefer GSAP for a sequence of text entrances or a straightforward SVG morph in an existing web animation. Use Motionmaxxing for brand direction and Video Shotcraft for capture-led demos. Keep the current Remotion or HyperFrames composition when it works. Studio can supply one effect or guide its implementation there.

### When the lettering carries the story

With [Studio 3.1](https://github.com/Leonxlnx/cinetic/releases/tag/v3.1.0) or later, consult its `references/motion-design.md` for direction and `references/graphic-tools.md` for implementation. Check the installed tools first. Check word spacing on a proof with the actual font. If letters shift or disappear after a space, switch to editable text layers or the existing renderer.

| Request | Choose and verify |
| --- | --- |
| “Que se vea el vídeo dentro de la palabra y se abra a pantalla completa.” | Use `footage.clip` and `footage.fill` with one continuous source timeline. Check the moving subject on both sides of the reveal for a jump or repeated frame. For printed texture try `fx.Halftone` away from the letter edges. |
| “Que cambie solo el verbo” or “Que el título siga la cinta.” | Keep shared words anchored with `graphic.Rewrite` or bind the lettering to a path. Try `Ribbon.prepare` and `Bend` when the stroke itself becomes a timeline. Check accents, spacing and the moving baseline at the extremes. |
| “Quiero que este titular entre justo con mi voz.” | Rehearse a featured line with the actual recording and font in `assets/phrasing.html`. Drag groups on the waveform and compare two timings by ear. This is manual rehearsal. Keep speech alignment, the chosen caption mode and editable subtitles in Concat. Avoid a duplicate line. |

For a motion reference, step through `assets/studies.html` offline. For a difficult read, inspect the rendered shot with `study.py --region` around the lettering and watch at normal speed. Use the decoded AAC peak check in `stage.finish` only when Studio delivers the final mix. Leave approved Concat audio alone.

### Build a motion insert

Read the available Studio skill and its `references/effects.md`. For moving type and intersections, also use its `references/type-and-vfx.md`. These examples describe the choice and the acceptance check for each shot.

| User intent | Studio technique | What to verify |
| --- | --- | --- |
| “Break the logo into particles and rebuild it as a waveform.” | Feed aligned masks from the approved artwork and target shape to `fx.Transfer`. Time the arrival to the sound attack. | The original mark holds cleanly, the particles travel between contours and the final shape resolves without residue. |
| “Open the headline to reveal the product.” | Measure the gap in the set line. Use `fx.split` on the artwork or drive a reveal from the selected contours with `fx.Front.from_mask`. | The line reads before it opens. The subject stays aligned through the join. Keep unaffected letters sharp. |
| “Change shots through the pixels or moving strips.” | Anchor `fx.coarse_cut` on a shared detail or stagger `fx.bands` along existing edges with directional blur. | The detail survives the change and the incoming frame fills the canvas without seams. |
| “Let photos rush past a word and bring it into focus.” | Use `fx.stamp` for moving layers with blur and `fx.rack` for a local focus change. | Protect the reading interval and check the closest pass at phone size. |
| “Make the edge light up as it touches the object.” | Drive `fx.spill` from the moving contact mask on an opaque plate. | Light follows the contact and fades fully. Check the original colours and nearby text. |

1. Pass Concat's actual aspect ratio, frame rate, duration, brand fonts, caption mode and sound constraints. Convert example timings through seconds. Use approved assets or create the needed masks, shapes and textures. Keep demo artwork out of the cut.
2. Check the project environment before rendering. Studio's `scripts/fx.py` needs NumPy and OpenCV. Its movie preview also uses FFmpeg. Use matching RGB or premultiplied RGBA crops as documented. For unavailable tools, implement the same movement in the existing renderer or simplify to a native masked reveal or match cut. Explain any visible compromise. Honour requirements for native editability.
3. Test the hardest join on a short section with both neighbouring shots. Follow the [insert hand-off](motion.md#render-outside-the-editor-when-helpful). Keep the source, masks and timing parameters with the project. A rendered clip can be trimmed in Concat, but its internal animation needs the source. Keep captions and dialogue separate. Check the exported join frame by frame and at normal speed with audio.

### Find sounds and review timing

For a missing accent or score, check the project's material first. Studio's `sound.py suggest` can shortlist music and effects offline. Treat the results as leads. Follow [media sourcing](media-sources.md) before using any recording. Align a chosen transient to the visual contact and check it against the voice.

| Decision | Studio contribution | Check in Concat |
| --- | --- | --- |
| “Where does this reel drag?” | Run `tempo.py` on a local proxy with the same timing. Compare changes in the centre and edges. | Watch the flagged range alongside a more active one. Give timecodes and protect intentional pauses and reading holds. Change the cut only when requested. |
| “Which score lands better?” | Align two local mixes to the same start, length and picture. Use `listen.py --compare --picture` for a level-matched audition. Use `rhythm.py` for candidate beats and sound attacks. | Listen against the dialogue at actual speed. Apply the chosen cues to the original tracks and check sync after export. |
| “Can we read this title before it becomes the product?” | Rehearse timed copy with `review.py --plan`. Use the type and VFX guide for the common shape and compare two short proofs with `study.py --pair`. | Inspect the last readable letter and first clear product frame. Keep the title editable when possible and use the project's renderer for any insert. |

If Studio is unavailable for review, compare short exports manually at the same timecodes and report what you could verify. Use Studio's local `references/tools.md` for command syntax. Check the dependencies of the selected tool first. Choose trusted local media and a fresh work directory per run. Some tools refresh existing reports. Keep private previews, local paths and source excerpts out of public deliverables.

## When to involve Bloodshot

[Bloodshot](https://github.com/anomalyco/bloodshot) by [Anomaly](https://github.com/anomalyco) is a film studio for scenes defined in code. The optional [`bloodshot` agent skill](https://github.com/anomalyco/bloodshot/tree/dev/skills/bloodshot) guides the work. Check [the CLI and renderer independently](setup.md#check-bloodshot-components). Use the existing renderer when it already handles the shot well.

| Request | Route and acceptance check |
| --- | --- |
| “Make the clock hands unwind into a wave, then draw my logo.” | Choose Bloodshot when the curves must follow a precise path on specific frames. Derive the last pose from the approved artwork. Check the transition and the final silhouette at phone size. For particles moving between two masks, prefer [Cinetic Studio](#when-to-involve-cinetic-studio). |
| “Turn this talking shot into a 2.5D illustration.” | Use approved artwork or plan character drawing and facial animation separately. Bloodshot can composite the animated subject, matte and background at different depths. Tracking or lip animation may need another tool or manual keys. Check blinks, mouth closures and occlusions against the original voice. Never promise an automatic conversion. |
| “Keep a label attached as my hand passes in front.” | Test the track on both sides of the obstruction. Correct drift with keys or split the track. Use a foreground matte to hide the label during contact. A static callout can stay in Concat. |
| “Orbit the product in 3D.” | Confirm the model, materials and rendering support. Check a representative view for scale, reflections and silhouette. If only a still is available, offer a layered push-in and describe its limits. |

1. Read the installed skill if available. Use trusted [editing documentation](https://github.com/anomalyco/bloodshot/blob/dev/docs/editing.md) and the installed command help for supported operations. For an existing JSON project, validate it and check one still and a short range. For a custom Blood film, follow the [build guide](https://github.com/anomalyco/bloodshot/blob/dev/docs/setup.md). Keep new work in a separate directory.
2. Match the timeline frame rate, aspect ratio and duration. Test the hardest motion at playback speed. If the required render is unavailable, use Concat layers, masks and keyframes or another approved renderer. Do not install components silently.
3. Follow the [insert hand-off](motion.md#render-outside-the-editor-when-helpful). Keep the source scene, assets and masks. Import the rendered shot, retain one dialogue track and leave captions editable. Check the first and last frames, transparency, colour and sync in the actual export.
4. For a review request, use the installed `bloodshot qa` options on a decoded frame sequence at its real frame rate and on decoded WAV audio where supported. Inspect flagged spans, revise and recheck. Report coverage and warnings. Automated checks supplement playback and do not certify safety. For review alone, leave the cut untouched.

## Worked examples

- **“A calm 30-second interview for mobile, using only our footage.”** Start on a sentence that names the problem. Keep the speaker's audio continuous, cut to a supplied detail for evidence and use branded reading captions. Use Concat alone.
- **“Turn our event poster into an eight-second teaser. Here are the logo and website.”** Check the supplied logo and infer the visual hierarchy from the site. Hold the date for reading. Try native title keys. For interlocking type and shapes, use choreography guidance, build a GSAP timeline and render the graphic with the available HTML renderer. Keep the final date editable in Concat.
- **“Show three product actions in 20 seconds, with a counter in the corner.”** Use actual captures for the three actions. Consult video-shotcraft for shot planning and Remotion for the frame-timed counter if present. Otherwise use three editable numeric titles. Check each count against the recorded action.
- **“Just fix the subtitle timing.”** Keep the existing mode, typography and edit. Skip intake and external renderers. Align the affected entries to the final voice and review the boundaries.
