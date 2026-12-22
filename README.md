![Social Video for Concat](assets/cover.png)

[Español](README.es.md) · [Install](#install) · [Examples](#try-it) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

# Social Video for Concat

Turn a script, raw footage or a rough cut into a short vertical video with an editable timeline. This independent [Agent Skill](https://agentskills.io/specification) guides your agent through shot selection, captions, sound and export review in [Concat](https://github.com/jub0t/Concat).

> “Keep the interview easy to read. Switch to kinetic captions when I list the mistakes. Leave the pauses in and cut to the product on the last beat.”

## Videos by Made by Ian

| Showreel · English · 34.5 s | A contratiempo · Spanish · 20.7 s |
| :---: | :---: |
| https://github.com/user-attachments/assets/fd87c505-1a0b-455d-bc79-b9ef107f97f2 | https://github.com/user-attachments/assets/5037d5fb-6cd1-4151-9426-33ab693e6f4a |

<details>
<summary>View original covers</summary>

<p>
  <img src="assets/showreel.png" width="228" alt="Social Video for Concat — Showreel">
  <img src="assets/a-contratiempo.png" width="228" alt="A contratiempo — Este vídeo lo editó una IA">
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

To turn a logo into particles that reassemble as a waveform, the agent can use [Cinetic Studio](https://github.com/Leonxlnx/cinetic/tree/main/skills/cinetic-studio). Install it separately if you want its effects. Otherwise the agent can use your existing tools or suggest a simpler transition. [When to use Cinetic and how to check the result](skills/social-video-concat/references/skill-routing.md#when-to-involve-cinetic-studio)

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

Download [the v1.4.0 ZIP](https://github.com/madebyian-es/social-video-concat/releases/download/v1.4.0/social-video-concat-v1.4.0.zip) and extract it. Copy the `social-video-concat` folder containing `SKILL.md` into one location below. From a full source checkout, copy only `skills/social-video-concat/`. The demo videos and covers belong to the GitHub project page.

| Agent | Project directory | User directory |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |

### First use

The CLI and ZIP install only the skill. On first use, the agent checks what it can access and recommends a profile. Ask “Check my Social Video for Concat dependencies” to run setup again at any time.

- **Essential** covers Concat and its MCP connection for editing, with FFmpeg and FFprobe for optional export checks.
- **Creative** suggests Animacedario for motion lookup and animation options with GSAP, Remotion, HyperFrames and Motionmaxxing.
- **Advanced** adds Cinetic Studio, Video Shotcraft and design or VFX tools suited to the shot.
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

## Compatibility and credits

[Animacedario](https://animacedario.com/) is by [Máximo Gavete](https://github.com/omixam/animacedario). Its dictionary, demos and skill are distributed separately.

The editing notes include checks with Concat 0.2.11. Both caption modes were tested on macOS with Concat 0.2.13. Editor features depend on the installed build and connector. See [release notes](CHANGELOG.md) for the scope of testing.

The motion guide adapts material from [Vincentwei1021’s gallery](https://github.com/Vincentwei1021/mg-styles-15). This independent project is available under the [MIT licence](LICENSE). Concat, external tools and linked media have their own licences.

The banner, covers and videos showcase work by Made by Ian. The skill’s MIT licence covers the instructions and code. Check with the creator before reusing brand artwork or videos.
