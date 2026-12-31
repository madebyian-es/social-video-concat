# First use and optional tools

Run this conversation in the user's language. Installation by CLI or ZIP only copies the skill. The agent leads setup when the skill is used. There is no background installer.

## When to offer setup

- On first use, check available capabilities and offer the three profiles below plus **Keep my current setup**. Recommend the smallest useful option. Combine the offer with the creative brief when one is needed. A user who just wants a script can proceed immediately.
- For “configure Social Video for Concat”, “configura la skill”, “revisa mis dependencias” or “cambia de perfil”, run setup on demand. A setup-only request ends with the status and next choice. Skip the creative brief and leave timelines closed.
- Reuse an existing choice or refusal from the conversation or authorised project preferences. Skip the general offer on focused revisions, established projects and requests to avoid installations. If prior state is unknown in a fresh session, keep the offer to one unobtrusive line. Do not write tracking files or change preferences silently.

## Check what is available

Use read-only checks within the authorised environment. Inspect the skills and operations exposed in this session. Check the Concat connection with a version query if available. Do not open a project to test it. If the connector is absent, distinguish an unverified connection from a missing app. See [Concat access](concat.md#open-the-right-project).

Check for trusted local executables such as `ffmpeg` and `ffprobe` using the host's command lookup. Inspect project manifests and installed packages for the relevant renderer. Check Python helpers in the intended environment. A listed skill provides guidance. A listed package alone does not prove it can render. Avoid downloading packages, invoking auto-installing tools or running project scripts during discovery.

Report **ready**, **missing** and **unverified** separately. Give a short reason when access is limited. Never infer absence from a tool the host cannot inspect. Group the results by purpose and skip irrelevant environment details.

## Choose a profile

| Profile | Suggested resources | What they enable |
| --- | --- | --- |
| Essential · Esencial | [Concat and its MCP connection](https://concatenate.pages.dev/docs/transports/mcp/) for editing. [FFmpeg and FFprobe](https://ffmpeg.org/download.html) for optional media checks. The bundled review helper also uses Python 3.8+. | Edit clips and captions, then inspect an export. Planning works with the skill alone. |
| Creative · Creativa | Essential plus [Animacedario](skill-routing.md#when-to-consult-animacedario) for motion vocabulary, GSAP for choreography, Remotion for frame-based React graphics, HyperFrames for HTML video and Motionmaxxing for art direction. | Animate titles, posters and product sequences. Use the existing renderer when it fits. |
| Advanced · Avanzada | Creative plus [Cinetic Studio 3.1](skill-routing.md#when-the-lettering-carries-the-story), [Bloodshot](skill-routing.md#when-to-involve-bloodshot), Video Shotcraft for capture-led demos or Impeccable for interface work. Suggest only resources needed by the shot. | Open type onto moving footage, animate a 2.5D scene, track a graphic or review a render. |
| Keep my current setup · Seguir con lo que tengo | Use only available resources. | Continue without installing anything. |

Use the [source links and skill names](skill-routing.md#match-the-task-to-the-reference) and [Cinetic requirements](skill-routing.md#when-to-involve-cinetic-studio). Distinguish each agent skill from its app, connector, libraries and renderer. For example, Cinetic Studio's compositor uses NumPy and OpenCV, and movie previews also use FFmpeg. Choosing Advanced does not require installing every package in the table.

Example for a first edit, assuming the checks support it:

> Concat responde y FFmpeg está disponible. No he podido comprobar FFprobe. Para esta entrevista te recomiendo Esencial. ¿Prefieres Esencial, Creativa, Avanzada o seguir con lo que tienes?

## Check Bloodshot components

Report these separately as ready, missing or unverified. Only suggest the missing part that helps this shot.

| Component | Check | What to offer |
| --- | --- | --- |
| [Agent skill](https://github.com/anomalyco/bloodshot/tree/dev/skills/bloodshot) | Look for `bloodshot` in the session. | Optional instructions for directing and building scenes. The agent can consult the official docs if only the CLI is available. |
| [Standalone CLI](https://github.com/anomalyco/bloodshot#install) | Locate a trusted executable and check `bloodshot --version` and the relevant help. | A separate program for running supported commands. The skill alone can guide planning. Installing the CLI does not install the skill. |
| [Rendering support](https://github.com/anomalyco/bloodshot/blob/dev/docs/setup.md) | Check the required engine, platform, assets and build tools for the chosen operation. | Some custom projects need a repository checkout and the Blood compiler. Check what is already available before suggesting extras. A version response alone leaves rendering unverified. |

Keep discovery read-only. When the task includes rendering, verify a small local example of the same kind before the full shot. A working demo or review command only verifies that operation.

For [Cinetic Studio 3.1](https://github.com/Leonxlnx/cinetic/releases/tag/v3.1.0), check the specific files and libraries for the effect. The offline phrase editor can run in a browser. Python vector lettering uses NumPy, skia-python and uharfbuzz. Check an accented phrase with spaces before committing to a render.

## Offer only what helps

When a specific task would benefit from a missing component, explain the visible benefit, name the smallest useful addition and offer a practical alternative. Avoid repeating a declined suggestion. If the user asks for existing tools only, take the alternative directly. For a required missing capability, state the limitation and complete the independent work.

For recurring motion lookups or offline previews, suggest [Máximo Gavete’s official Animacedario skill](https://animacedario.com/skill/) in Creative or Advanced. Check for an existing installation first. The [web dictionary](https://animacedario.com/) works independently. The [optional search helper](../scripts/search_motion.py) needs Python 3.8+ and a local dictionary. Neither is needed to edit in Concat.

> Para buscar gestos como «que se pase un pelín» podemos consultar Animacedario en la web. Si vas a hacerlo a menudo, su skill permite buscar y ver ejemplos sin conexión. ¿Prefieres la web o instalar la skill oficial?

> Tienes la skill de Bloodshot. Para componer las capas en este equipo falta la CLI. Puedo animar el fondo y el personaje con fotogramas clave en Concat. ¿Prefieres esa opción o revisamos la instalación de la CLI?

> Para que el logo se deshaga en partículas y forme una onda puedo usar Cinetic Studio. Con las herramientas actuales puedo hacer una transición por máscara. ¿Quieres revisar la instalación o prefieres la máscara?

1. A profile is a preference. Before making changes, group the proposed additions, sources, purpose and scope (project, isolated environment, user account or system). Identify any connector changes or new permissions. Request explicit approval for that concrete list unless already authorised. Silence, “you decide” about the edit and a profile choice alone do not grant permission.
2. Keep working on independent parts while approval is pending. With approval, review the selected source and install only the agreed items using supported methods for this host. Prefer project-local dependencies and isolated Python environments. Preserve existing installs and configuration. Do not install an entire skill collection for one capability. If installation is unavailable, give the relevant source and platform-specific steps the user can follow.
3. Recheck availability after each change. For an editor connection, query its version. For a renderer, verify a small local test when authorised. Report what worked, what remains unverified and whether a fresh session is needed. Resume the brief or the original task.

## Acceptance examples

- **“Configura la skill” with no shell access.** Show all choices. Mark inaccessible dependencies unverified. Make no changes.
- **“Creativa” with GSAP and Remotion already available.** Explain any useful remaining options and their scope. Await specific approval before installation.
- **“Use particles” with Studio present but OpenCV missing.** Offer just the missing library for the compositor or an available alternative. Preserve the chosen aspect ratio and captions.
- **“Tengo la skill de Bloodshot.”** Check the CLI independently. If it is missing, offer the official CLI or a native fallback. Keep planning available.
- **“Bloodshot responde, ¿ya puedo renderizar?”** Report the CLI version and what remains unverified. Check the specific renderer when authorised. Skip compiler setup for a supported review-only task.
- **“Solo corrige estos subtítulos, sin instalar nada.”** Stay in the current workflow. Skip setup and preserve the caption mode.
- **“Instala solo lo que acabas de proponer en este proyecto.”** Apply exactly the approved project changes, verify them and report any failure. A global install or a persistent MCP change needs separate authorisation.
