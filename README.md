![Social Video for Concat](assets/cover.png)

[Español](README.es.md) · [Videos](#videos-by-made-by-ian) · [Install](#install) · [Examples](#try-it) · [Credits](#credits) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

# Social Video for Concat

Turn a script, raw footage or a rough cut into a short vertical video with an editable timeline. This independent [Agent Skill](https://agentskills.io/specification) guides your agent through shot selection, captions, sound and export review in [Concat](https://github.com/jub0t/Concat).

> “Keep the interview easy to read. Switch to kinetic captions when I list the mistakes. Leave the pauses in and cut to the product on the last beat.”

## Videos by Made by Ian

<table>
<thead>
<tr>
<th width="33.33%" align="center">Osmo × H2S · 39.2 s</th>
<th width="33.33%" align="center">Felices fiestas · 9 s</th>
<th width="33.33%" align="center">Bloom Azul · 10 s</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">

https://github.com/user-attachments/assets/f387dda4-6874-4f75-9c1b-71138e1c875a

</td>
<td align="center">

https://github.com/user-attachments/assets/429f6a75-d6a2-4bfa-9a30-2b0ac8498b18

</td>
<td align="center">

https://github.com/user-attachments/assets/c3462d1b-cc84-4545-b152-efb48bd6f0dd

</td>
</tr>
<tr>
<td align="center" valign="top">Two 3D-printed camera mounts, with close-ups and kinetic captions in Spanish.</td>
<td align="center" valign="top">A ribbon weaves through the lettering and folds into a holiday bow.</td>
<td align="center" valign="top">A blue flower scatters into particles before the IAN logo appears.</td>
</tr>
</tbody>
</table>

<table>
<thead>
<tr>
<th width="33.33%" align="center">Cinetic Studio · 12.8 s</th>
<th width="33.33%" align="center">Showreel · 34.5 s</th>
<th width="33.33%" align="center">A contratiempo · 20.7 s</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">

https://github.com/user-attachments/assets/30eb7e98-1606-4c99-a16e-f088f6a5ffc0

</td>
<td align="center">

https://github.com/user-attachments/assets/fd87c505-1a0b-455d-bc79-b9ef107f97f2

</td>
<td align="center">

https://github.com/user-attachments/assets/5037d5fb-6cd1-4151-9426-33ab693e6f4a

</td>
</tr>
<tr>
<td align="center" valign="top">Wipes, particles and shifts in focus. Silent motion study.</td>
<td align="center" valign="top">Cuts and titles timed to the music. In English.</td>
<td align="center" valign="top">Spanish narration with captions timed to the speaker’s delivery.</td>
</tr>
</tbody>
</table>

<details>
<summary>View stills and covers</summary>

<p>
  <img src="assets/osmo-h2s.jpg" width="30%" alt="Two Osmo camera mounts side by side">
  <img src="assets/felices-fiestas.jpg" width="30%" alt="A rainbow bow framed by the words Felices fiestas">
  <img src="assets/bloom-azul.jpg" width="30%" alt="Blue flower against ripples of cream">
  <br>
  <img src="assets/cinetic-studio.jpg" width="30%" alt="Yellow flower against a blue spiral">
  <img src="assets/showreel.png" width="30%" alt="Social Video for Concat — Showreel">
  <img src="assets/a-contratiempo.png" width="30%" alt="A contratiempo — Este vídeo lo editó una IA">
</p>

</details>

## How the edit takes shape

For a new video, the agent asks the unanswered questions in one message. Reply in a line or delegate creative choices. A focused revision uses the existing brief.

1. Who is watching, and what should they remember or do?
2. Where will the video run? Include duration, format, language and deliverables.
3. What drives the pace — voice, product, music or graphics? Share references and caption or sound preferences.
4. Which brand should it follow? Share a logo, colours, fonts, brand guide, website or approved example.
5. What material is ready, and what may the agent source or create?

The **router** selects available tools for each scene. An interview can stay in Concat. A motion poster might pair [GSAP](https://github.com/greensock/gsap-skills) with [HyperFrames](https://github.com/heygen-com/hyperframes). A walkthrough with a synchronised counter could use [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) and [Remotion](https://github.com/remotion-dev/skills). These skills are optional. [Explore examples, fallbacks and skill links](skills/social-video-concat/references/skill-routing.md)

### When to use Cinetic Studio or Bloodshot

- **[Cinetic Studio 3.1](https://github.com/Leonxlnx/cinetic/releases/tag/v3.1.0)** helps compose shots with type and footage. Time a headline to speech, follow a curve or open a word onto the same moving shot at full screen. Particle and lighting effects remain available. [Leon Lin’s skill](https://github.com/Leonxlnx/cinetic/tree/main/skills/cinetic-studio) · [Selection and examples](skills/social-video-concat/references/skill-routing.md#when-the-lettering-carries-the-story)
- **[Bloodshot](https://github.com/anomalyco/bloodshot)** is Anomaly’s code-based film studio. The agent can use it to turn clock hands into a waveform, composite an illustrated character against 2.5D layers at different depths or check flashes and audio. [Shot selection and review](skills/social-video-concat/references/skill-routing.md#when-to-involve-bloodshot)

**The Bloodshot skill and CLI are separate installations.** The [agent skill](https://github.com/anomalyco/bloodshot/tree/dev/skills/bloodshot) provides instructions. The [command-line interface (CLI)](https://github.com/anomalyco/bloodshot#install) runs commands locally. Some shots also need the [engine and build tools](https://github.com/anomalyco/bloodshot/blob/dev/docs/setup.md). The agent checks each part and tests a short section before rendering the full shot.

Cinetic Studio and Bloodshot are optional and distributed separately. Keep the edit, dialogue and captions in Concat. Retain the source project to change the animation inside a rendered insert.

### Find a movement by describing it

“Que los tres rótulos entren en cascada, sin rebote” points to [stagger](https://animacedario.com/#stagger). The agent offsets the three title entrances and lets each settle without bouncing. Ask for the name alone and the project stays untouched.

Browse [Animacedario](https://animacedario.com/) online or install the [official skill](https://animacedario.com/skill/) separately for offline lookup and previews. With that skill and Python 3.8+ installed, try `python3 scripts/search_motion.py "que se pase un pelín"` from the Social Video for Concat skill folder. [Local search helper](skills/social-video-concat/scripts/search_motion.py) · [Routing examples](skills/social-video-concat/references/skill-routing.md#when-to-consult-animacedario)

## Install

Choose one command. With Node.js and Git installed, run it from your project folder. Review the [skill instructions](skills/social-video-concat/SKILL.md) and the [optional helper](skills/social-video-concat/scripts/review_export.py) before enabling the skill.

**Codex**

```sh
npx skills add madebyian-es/social-video-concat --agent codex
```

**Claude Code**

```sh
npx skills add madebyian-es/social-video-concat --agent claude-code
```

**Other agents** · Select an available client in the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add madebyian-es/social-video-concat
```

Add `--global` for a user-wide install. Back up any local customisations before updating. For a fresh test, start a new session in the project.

### Install from ZIP

Download [the v1.5.0 ZIP](https://github.com/madebyian-es/social-video-concat/releases/download/v1.5.0/social-video-concat-v1.5.0.zip) and extract it. Copy the `social-video-concat` folder containing `SKILL.md` into one location below. From a full source checkout, copy only `skills/social-video-concat/`. The demo videos and covers belong to the GitHub project page.

| Agent | Project directory | User directory |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |

### First use

The CLI and ZIP install only the skill. On first use, the agent checks what it can access and recommends a profile. Ask “Check my Social Video for Concat dependencies” to run setup again at any time.

- **Essential** covers Concat and its MCP connection for editing, with FFmpeg and FFprobe for optional export checks.
- **Creative** suggests Animacedario for motion lookup and animation options with GSAP, Remotion, HyperFrames and Motionmaxxing.
- **Advanced** suggests Cinetic Studio 3.1, Bloodshot, Video Shotcraft or design tools to suit the shot. Pick only what you need.
- **Keep my current setup** continues without installing anything.

Before installation, the agent explains what is missing, what it enables and where it would be installed. You choose what to approve. For a specific effect, the agent can suggest an add-on and offer an alternative using your current tools. [Setup guide](skills/social-video-concat/references/setup.md)

### Connect the editor

1. For a script, shot list or style brief, start with the skill alone.
2. To edit a timeline, install Concat and follow the [official MCP guide](https://concatenate.pages.dev/docs/transports/mcp/) for your OS and client. Give the agent access to the intended project and media.
3. In a new session, ask “Use the Concat MCP to check its version without opening a project.” A version response confirms the connection. For your first edit, use a copy of the project.

## Try it

In Codex, invoke `$social-video-concat`. In Claude Code, start with `/social-video-concat`. Write the brief in your preferred language.

| Goal | Example brief |
| --- | --- |
| Plan a shoot | Turn this script into a 20-second Reel. Show the opening image, match each line to a shot and flag missing footage. |
| Edit a rough cut | Cut this down to 30 seconds. Keep the voice continuous, put the title behind the speaker and use one shutter sound on the freeze frame. Save a separate project and export a vertical MP4. |
| Animate a logo | Break the logo into particles and form a waveform on the first drum hit. Keep the captions editable and the frame vertical at 9:16. |
| Animate a headline | Open the word “SEA” onto the waves and continue the same shot full screen. Keep captions editable. |
| Composite a 2.5D shot | Use Bloodshot to place my illustration, the window and the city at three depths. Keep my voice. Test one second first and save the layers. |
| Check setup | Check the Bloodshot skill, the CLI and readiness for this shot separately. Do not install anything. |
| Caption a passage | Use branded reading captions for the interview. Switch to editorial kinetic captions on the three reasons. Keep “the first” together. |
| Review an export | Check the first two seconds, caption timing and audio transitions. Give me timecoded fixes. |

### Two caption modes

**Branded reading** presents a complete thought in one or two steady lines. **Editorial kinetic** groups one to three words around the speaker’s delivery. Both follow the project’s typography and palette. Existing edits keep their mode unless you request a change. [Caption examples and checks](skills/social-video-concat/references/finish.md#caption-acceptance-checks)

### Optional export check

From the skill folder, run the following command on a trusted local export. Choose a new name for each contact sheet. Python 3.8+ and FFprobe are required for the helper. Full decoding and contact sheets also use FFmpeg.

```sh
python3 scripts/review_export.py reel.mp4 --size 1080x1920 --audio required --decode --sheet review.jpg
```

The helper checks the file and samples frames. Review the finished cut with sound for rhythm, sync and readability. [Privacy and permissions](SECURITY.md)

## Inside the skill

- [Editing and shot selection](skills/social-video-concat/references/editorial.md) · [Concat operations](skills/social-video-concat/references/concat.md) · [Sound, colour and delivery](skills/social-video-concat/references/finish.md)
- [Masks and compositing](skills/social-video-concat/references/motion.md) · [Glow, transitions and sound effects](skills/social-video-concat/references/expressive-edits.md) · [Media sources](skills/social-video-concat/references/media-sources.md)
- [15 motion styles with Spanish prompts](skills/social-video-concat/references/motion-styles.md) · [Optional specialist skills](skills/social-video-concat/references/skill-routing.md)

## Compatibility

The editing notes include checks with Concat 0.2.11. Both caption modes were tested on macOS with Concat 0.2.13. Editor features depend on the installed build and connector. See [release notes](CHANGELOG.md) for the scope of testing.

## Credits

**Editor.** Social Video for Concat is an independent project by Made by Ian. It uses [Concat](https://github.com/jub0t/Concat) by [Jareer A. · jub0t](https://github.com/jub0t), its [documentation](https://concatenate.pages.dev/docs/) and [MCP guide](https://concatenate.pages.dev/docs/transports/mcp/).

**Adapted material.** The [Spanish motion guide](skills/social-video-concat/references/motion-styles.md) adapts [15 Motion Design Styles](https://vincentwei1021.github.io/mg-styles-15/) by [Yihao · Vincentwei1021](https://github.com/Vincentwei1021/mg-styles-15). Each entry links to the original prompt, example and code. The [MIT licence](LICENSE) retains the author's copyright notice.

### Optional skills and collections

The [router](skills/social-video-concat/references/skill-routing.md) suggests these projects when a shot calls for them. Their authors distribute them separately. The [credits directory](skills/social-video-concat/references/credits.md) travels with the skill.

| Skill or collection | Creator or team | Use in a video |
| --- | --- | --- |
| [Animacedario](https://animacedario.com/) · [skill](https://animacedario.com/skill/) | [Máximo Gavete](https://github.com/omixam) · [GitHub](https://github.com/omixam/animacedario) | Motion vocabulary and interactive previews |
| [Cinetic Studio](https://github.com/Leonxlnx/cinetic/tree/main/skills/cinetic-studio) · [3.1](https://github.com/Leonxlnx/cinetic/releases/tag/v3.1.0) | [Leon Lin · Leonxlnx](https://github.com/Leonxlnx) | Voice-timed titles, footage inside type, particles, compositing and timing checks |
| [Bloodshot](https://github.com/anomalyco/bloodshot) · [agent skill](https://github.com/anomalyco/bloodshot/tree/dev/skills/bloodshot) · [CLI](https://github.com/anomalyco/bloodshot#install) | [Anomaly](https://github.com/anomalyco) | Procedural motion, 2.5D compositing, tracking, 3D rendering and picture and sound checks |
| [Motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | [Tejashmakwana](https://github.com/Tejashmakwana) | Motion direction for a brand |
| [`choreograph` and `animate`](https://github.com/emilkowalski/skills) | [Emil Kowalski](https://github.com/emilkowalski) | Sequencing and web animation |
| [`transitions-dev`](https://github.com/Jakubantalik/transitions.dev) | [Jakub Antalik](https://github.com/Jakubantalik) | CSS transitions |
| [GSAP skills](https://github.com/greensock/gsap-skills) | [GreenSock](https://github.com/greensock) | JavaScript animation with `gsap-core` and `gsap-timeline` |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | [HeyGen](https://github.com/heygen-com) | HTML video and rendered inserts |
| [Remotion skills](https://github.com/remotion-dev/skills) | [Remotion](https://github.com/remotion-dev) | `remotion-best-practices` and specialist guides for frame-based React video |
| [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | [Yihao · Vincentwei1021](https://github.com/Vincentwei1021) | Product shots built around screen recordings |
| [`stageshow`](https://github.com/benjitaylor/skills) | [Benji Taylor](https://github.com/benjitaylor) | Interface mockups for demonstrations |
| [Impeccable](https://github.com/pbakaus/impeccable) | [Paul Bakaus](https://github.com/pbakaus) | Interface design and refinement |
| [`awwwards` and `jury`](https://github.com/juliobsz/skills) | [juliobsz](https://github.com/juliobsz) | Web design and critique |
| [`logo-design`](https://github.com/kaankiziltug/logo-design-skill) | [Kaan Kızıltuğ](https://github.com/kaankiziltug) | Original brand marks |
| [Anatomy](https://github.com/wheresryan22/anatomy) | [Ryan · wheresryan22](https://github.com/wheresryan22) | Technical isometric diagrams |
| [Colorfigures](https://april-zhu.com/colorfigures) | April Zhu | Illustrated objects |
| [`3dviz-pro-max`](https://github.com/viettranx/3dviz-pro-max) | [Viet Tran · viettranx](https://github.com/viettranx) | Spatial scenes and 3D visualisation |

<details>
<summary>Editing references, media libraries and tools</summary>

- **Editing and sound** · [C. J. Arellano](https://www.cjarellano.com/post/editing-12-hot-tips-for-video-editors) · [Joris Hermans](https://www.jorishermans.com/blog/5-tips-for-cinematic-video-editing)
- **Short-form storytelling** · [Creator Insider · Jenny Hoyos & Todd Sherman](https://www.youtube.com/watch?v=_tWy-_otnUc) · [YouTube Shorts](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/)
- **Platform guidance** · [TikTok Creative Codes](https://ads.tiktok.com/business/en-US/creative-codes) · [Meta Reels](https://business-auth.facebook.com/business/learn/lessons/create-fb-ig-reels) · [Instagram Reels](https://business-auth.facebook.com/business/ads-guide/update/video/instagram-reels/outcome-engagement)
- **Flash accessibility** · [W3C · WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)
- **Footage, images and archives** · [Pexels](https://www.pexels.com/) · [Unsplash](https://unsplash.com/) ([releases and trademarks](https://help.unsplash.com/en/articles/2612329-releases-and-trademarks)) · [Wikimedia Commons](https://commons.wikimedia.org/)
- **Music, effects and stock footage** · [Mixkit](https://mixkit.co/free-stock-music/lo-fi-beats/) · [Pixabay](https://pixabay.com/music/) · [Freesound](https://freesound.org/)
- **Platform libraries** · [Meta Sound Collection](https://www.facebook.com/sound/collection/) · [TikTok Commercial Music Library](https://ads.tiktok.com/help/article/commercial-music-library?lang=en) · [YouTube Audio Library](https://support.google.com/youtube/answer/3376882)
- **Animation and rendering** · [GSAP](https://gsap.com/) · [Remotion](https://www.remotion.dev/) · [React](https://react.dev/) · [Three.js](https://threejs.org/) · [Blender](https://www.blender.org/)
- **Processing and review** · [FFmpeg & FFprobe](https://ffmpeg.org/download.html) · [Python](https://www.python.org/) · [NumPy](https://numpy.org/) · [OpenCV](https://opencv.org/)
- **Installation and agent guides** · [Agent Skills](https://agentskills.io/specification) · [Vercel Skills CLI](https://github.com/vercel-labs/skills) · [Node.js](https://nodejs.org/) · [Git](https://git-scm.com/) · [OpenAI Codex](https://developers.openai.com/codex/skills/) · [Anthropic Claude Code](https://code.claude.com/docs/en/skills)

See the [media guide](skills/social-video-concat/references/media-sources.md) for individual licence checks. Credit each asset and its creator as required by its terms.

</details>

The banner, covers and videos showcase work by Made by Ian. The skill’s MIT licence covers the instructions and code. Check with the creator before reusing brand artwork or videos.
