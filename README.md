![Social Video for Concat](assets/cover.png)

[Español](README.es.md) · [Install](#install) · [Examples](#try-it) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md)

# Social Video for Concat

Turn a script, raw footage or a rough cut into a short vertical video with an editable timeline. This independent [Agent Skill](https://agentskills.io/specification) guides your agent through shot selection, captions, sound and export review in [Concat](https://github.com/jub0t/Concat).

> “Keep the interview easy to read. Switch to kinetic captions when I list the mistakes. Leave the pauses in and cut to the product on the last beat.”

## Install

Choose one command. With Node.js and Git installed, run it from your project folder. Review the [skill instructions](SKILL.md) and the [optional helper](scripts/review_export.py) before enabling the skill.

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

Download [the v1.0.0 ZIP](https://github.com/madebyian-es/social-video-concat/releases/download/v1.0.0/social-video-concat-v1.0.0.zip) or use **Code → Download ZIP**. Extract it and copy the folder containing `SKILL.md` into one location below. Name the folder `social-video-concat` and check for a single `social-video-concat/SKILL.md` level.

| Agent | Project directory | User directory |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |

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
| Caption a passage | Use branded reading captions for the interview. Switch to editorial kinetic captions on the three reasons. Keep “the first” together. |
| Review an export | Check the first two seconds, caption timing and audio transitions. Give me timecoded fixes. |

### Two caption modes

**Branded reading** presents a complete thought in one or two steady lines. **Editorial kinetic** groups one to three words around the speaker’s delivery. Both follow the project’s typography and palette. Existing edits keep their mode unless you request a change. [Caption examples and checks](references/finish.md#caption-acceptance-checks)

### Optional export check

From the skill folder, run the following command on a trusted local export. Choose a new name for each contact sheet. Python 3.8+ and FFprobe are required for the helper. Full decoding and contact sheets also use FFmpeg.

```sh
python3 scripts/review_export.py reel.mp4 --size 1080x1920 --audio required --decode --sheet review.jpg
```

The helper checks the file and samples frames. Review the finished cut with sound for rhythm, sync and readability. [Privacy and permissions](SECURITY.md)

## Inside the skill

- [Editing and shot selection](references/editorial.md) · [Concat operations](references/concat.md) · [Sound, colour and delivery](references/finish.md)
- [Masks and compositing](references/motion.md) · [Glow, transitions and sound effects](references/expressive-edits.md) · [Media sources](references/media-sources.md)
- [15 motion styles with Spanish prompts](references/motion-styles.md) · [Optional specialist skills](references/skill-routing.md)

## Compatibility and credits

The editing notes include checks with Concat 0.2.11. Both caption modes were tested on macOS with Concat 0.2.13. Editor features depend on the installed build and connector. See [release notes](CHANGELOG.md) for the scope of testing.

The motion guide adapts material from [Vincentwei1021’s gallery](https://github.com/Vincentwei1021/mg-styles-15). This independent project is available under the [MIT licence](LICENSE). Concat, external tools and linked media have their own licences.
