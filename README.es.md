![Social Video for Concat](assets/cover.png)

[English](README.md) · [Vídeos](#vídeos-de-made-by-ian) · [Instalación](#instalación) · [Ejemplos](#ejemplos) · [Créditos](#créditos) · [Seguridad](SECURITY.md) · [Cambios](CHANGELOG.md)

# Social Video for Concat

Convierte un guion, tus grabaciones o un primer montaje en un vídeo vertical con una línea de tiempo editable. Esta [skill](https://agentskills.io/specification) independiente guía al agente en la selección de planos, los subtítulos, el sonido y la revisión del vídeo exportado en [Concat](https://github.com/jub0t/Concat).

> «Usa subtítulos de lectura durante la entrevista y cambia a cinéticos cuando enumero los fallos. Respeta las pausas y corta al plano del producto en el último golpe de música».

## Vídeos de Made by Ian

<table>
<thead>
<tr>
<th width="33.33%" align="center">Osmo × H2S · 39,2 s</th>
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
<td align="center" valign="top">Dos soportes impresos en 3D, con planos de detalle y subtítulos cinéticos.</td>
<td align="center" valign="top">Una cinta de colores enlaza las letras y se pliega hasta formar un lazo.</td>
<td align="center" valign="top">Una flor se deshace en partículas y da paso a la firma de IAN.</td>
</tr>
</tbody>
</table>

<table>
<thead>
<tr>
<th width="33.33%" align="center">Cinetic Studio · 12,8 s</th>
<th width="33.33%" align="center">Showreel · 34,5 s</th>
<th width="33.33%" align="center">A contratiempo · 20,7 s</th>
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
<td align="center" valign="top">Barridos, partículas y cambios de foco. Sin audio.</td>
<td align="center" valign="top">Montaje y títulos al ritmo de la música. En inglés.</td>
<td align="center" valign="top">Narración en español y palabras sincronizadas con la voz.</td>
</tr>
</tbody>
</table>

<details>
<summary>Ver fotogramas y portadas</summary>

<p>
  <img src="assets/osmo-h2s.jpg" width="30%" alt="Comparativa de dos soportes para la Osmo">
  <img src="assets/felices-fiestas.jpg" width="30%" alt="Lazo de colores entre las palabras Felices fiestas">
  <img src="assets/bloom-azul.jpg" width="30%" alt="Flor azul sobre ondas de color crema">
  <br>
  <img src="assets/cinetic-studio.jpg" width="30%" alt="Flor amarilla sobre una espiral azul">
  <img src="assets/showreel.png" width="30%" alt="Social Video for Concat — Showreel">
  <img src="assets/a-contratiempo.png" width="30%" alt="A contratiempo — Este vídeo lo editó una IA">
</p>

</details>

## Cómo se decide el montaje

Al empezar un vídeo nuevo, el agente reúne las preguntas pendientes en un solo mensaje. Puedes responder en una línea o delegar decisiones. Para una corrección puntual aprovecha lo que ya sabe del proyecto.

1. ¿A quién va dirigido y qué quieres que recuerde o haga?
2. ¿En qué plataforma se verá? Indica duración, formato, idioma y entrega.
3. ¿Qué lleva el ritmo, la voz, el producto, la música o los gráficos? Añade referencias y preferencias de subtítulos o sonido.
4. ¿Qué marca seguimos? Puedes compartir logo, colores, tipografías, manual de marca, web o una pieza aprobada.
5. ¿Con qué material contamos y qué podemos buscar o crear?

El **router** elige herramientas por plano entre las que tienes disponibles. Una entrevista puede resolverse en Concat. Para un cartel animado, puede combinar [GSAP](https://github.com/greensock/gsap-skills) con [HyperFrames](https://github.com/heygen-com/hyperframes). Para una demo con capturas y un contador sincronizado, puede recurrir a [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) y [Remotion](https://github.com/remotion-dev/skills). Cada una de estas skills es opcional. [Ver ejemplos, alternativas y enlaces a las skills](skills/social-video-concat/references/skill-routing.md)

### Cuándo usar Cinetic Studio o Bloodshot

- **[Cinetic Studio 3.1](https://github.com/Leonxlnx/cinetic/releases/tag/v3.1.0)** ayuda a componer con letras y metraje. Puedes sincronizar un titular con la voz, hacer que siga una curva o abrir una palabra hasta que el vídeo de su interior llene la pantalla. También conserva los efectos de partículas y luz. [Skill de Leon Lin](https://github.com/Leonxlnx/cinetic/tree/main/skills/cinetic-studio) · [Criterios y ejemplos](skills/social-video-concat/references/skill-routing.md#when-the-lettering-carries-the-story)
- **[Bloodshot](https://github.com/anomalyco/bloodshot)**, de Anomaly, es un estudio de animación y vídeo que permite describir escenas mediante código. El agente puede usarlo para convertir las agujas de un reloj en una onda, componer un personaje ilustrado en 2.5D con fondos a distintas profundidades o comprobar destellos y sonido. [Cómo se elige y se revisa el plano](skills/social-video-concat/references/skill-routing.md#when-to-involve-bloodshot)

**La skill y la CLI de Bloodshot se instalan por separado.** La [skill del agente](https://github.com/anomalyco/bloodshot/tree/dev/skills/bloodshot) aporta instrucciones. La [herramienta de línea de comandos (CLI)](https://github.com/anomalyco/bloodshot#install) ejecuta las operaciones en tu equipo. Según el plano, también pueden hacer falta el [motor y las herramientas de compilación](https://github.com/anomalyco/bloodshot/blob/dev/docs/setup.md). El agente comprueba cada parte y prueba un fragmento antes del render completo.

Cinetic Studio y Bloodshot son opcionales y se distribuyen por separado. El montaje, la voz y los subtítulos siguen en Concat. Guarda el proyecto de origen para poder retocar la animación después de exportarla.

### Buscar un movimiento por cómo lo describes

«Que los tres rótulos entren en cascada, sin rebote» lleva a [escalonamiento](https://animacedario.com/#stagger). El agente desfasa el inicio de cada rótulo y conserva la frenada suave. Si solo preguntas cómo se llama el gesto, deja el proyecto intacto.

Consulta [Animacedario](https://animacedario.com/) en la web o instala la [skill oficial](https://animacedario.com/skill/) por separado para buscar y ver ejemplos sin conexión. Con la skill instalada y Python 3.8 o posterior, prueba `python3 scripts/search_motion.py "que se pase un pelín"` desde la carpeta de Social Video for Concat. [Buscador local](skills/social-video-concat/scripts/search_motion.py) · [Ejemplos y decisiones del router](skills/social-video-concat/references/skill-routing.md#when-to-consult-animacedario)

## Instalación

Elige un comando y ejecútalo desde la carpeta del proyecto con Node.js y Git instalados. Antes de activar la skill, revisa [sus instrucciones](skills/social-video-concat/SKILL.md) y el [verificador opcional](skills/social-video-concat/scripts/review_export.py).

**Codex**

```sh
npx skills add madebyian-es/social-video-concat --agent codex
```

**Claude Code**

```sh
npx skills add madebyian-es/social-video-concat --agent claude-code
```

**Otros agentes** · Elige un cliente compatible en el selector de [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add madebyian-es/social-video-concat
```

Añade `--global` para instalarla en tu perfil de usuario. Guarda una copia de tus personalizaciones antes de actualizar. Abre una sesión nueva en el proyecto para probarla.

### Instalación desde un ZIP

Descarga el [ZIP de la versión 1.5.0](https://github.com/madebyian-es/social-video-concat/releases/download/v1.5.0/social-video-concat-v1.5.0.zip) y descomprímelo. Copia la carpeta `social-video-concat` que contiene `SKILL.md` en una de las ubicaciones de la tabla. Si has clonado el repositorio completo, copia solo `skills/social-video-concat/`. Los vídeos y portadas pertenecen a la página del proyecto en GitHub.

| Agente | Carpeta del proyecto | Carpeta de usuario |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |

### Primera ejecución

La instalación por terminal o ZIP solo añade la skill. Al usarla por primera vez, el agente comprueba qué herramientas puede utilizar y te sugiere un perfil. Puedes pedir «Revisa mis dependencias de Social Video for Concat» en cualquier momento.

- **Esencial** incluye Concat y su conexión MCP para editar. FFmpeg y FFprobe ayudan a revisar las exportaciones.
- **Creativa** sugiere Animacedario para buscar movimientos y opciones de animación con GSAP, Remotion, HyperFrames y Motionmaxxing.
- **Avanzada** propone Cinetic Studio 3.1, Bloodshot, Video Shotcraft o herramientas de diseño según el plano. Puedes aceptar solo las que necesites.
- **Seguir con lo que tengo** permite trabajar sin instalar nada.

Antes de instalar, el agente explica qué falta, para qué sirve y dónde se instalaría. Tú decides qué autorizas. Si hace falta un efecto concreto, puede sugerir un complemento y ofrecer una alternativa con tus herramientas. [Guía de configuración](skills/social-video-concat/references/setup.md)

### Conectar el editor

1. Para preparar un guion, una lista de planos o una propuesta visual basta con la skill.
2. Para editar, instala Concat y sigue la [guía oficial del MCP](https://concatenate.pages.dev/docs/transports/mcp/) para tu sistema y tu agente. Dale acceso al proyecto y al material que vayas a utilizar.
3. En una sesión nueva, pide «Usa el MCP de Concat para consultar su versión sin abrir ningún proyecto». Si responde con la versión, ya tienes conexión. Haz tu primera prueba en una copia del proyecto.

## Ejemplos

En Codex empieza con `$social-video-concat`. En Claude Code usa `/social-video-concat`. Puedes escribir el encargo en tu idioma.

| Objetivo | Ejemplo de encargo |
| --- | --- |
| Preparar un rodaje | Convierte este guion en un reel de 20 segundos. Define la primera imagen, asigna un plano a cada frase e identifica qué falta grabar. |
| Editar un borrador | Reduce el montaje a 30 segundos. Mantén la voz continua, coloca el título detrás de la persona y usa un sonido de obturador al congelar la imagen. Guarda otro proyecto y exporta un MP4 vertical. |
| Animar un logo | Haz que el logo se deshaga en partículas y forme una onda en el primer golpe de batería. Conserva los subtítulos editables y el formato 9:16. |
| Animar un titular | Abre la palabra «MAR» sobre las olas y continúa el mismo plano a pantalla completa. Mantén los subtítulos editables. |
| Componer un plano en 2.5D | Usa Bloodshot para separar mi ilustración, la ventana y la ciudad en tres planos. Conserva mi voz. Prueba primero un segundo y guarda las capas. |
| Revisar la instalación | Comprueba por separado la skill de Bloodshot, la CLI y si puedes renderizar el plano. No instales nada. |
| Subtitular | Usa lectura de marca para la entrevista y cinético editorial cuando enumero los tres motivos. Mantén «el primero» en una sola entrada. |
| Revisar la entrega | Comprueba los dos primeros segundos, la sincronía de los subtítulos y los cambios de sonido. Indícame en qué segundo harías cada corrección. |

### Dos modos de subtitulado

**Lectura de marca** presenta ideas completas en una o dos líneas estables. **Cinético editorial** agrupa de una a tres palabras según la dicción. Ambos usan las tipografías y la paleta del proyecto. En una revisión se conserva el modo existente salvo que pidas otro. [Ejemplos y pruebas de aceptación](skills/social-video-concat/references/finish.md#caption-acceptance-checks)

### Verificación opcional de la exportación

Desde la carpeta de la skill, ejecuta este ejemplo con un vídeo local de confianza. Elige un nombre nuevo para cada hoja de fotogramas. El verificador necesita Python 3.8 o posterior y FFprobe. La decodificación completa y la hoja de fotogramas también requieren FFmpeg.

```sh
python3 scripts/review_export.py reel.mp4 --size 1080x1920 --audio required --decode --sheet review.jpg
```

El verificador comprueba el archivo y extrae fotogramas. Reproduce el montaje con sonido para valorar el ritmo, la sincronía y la legibilidad. [Privacidad y permisos](SECURITY.md)

## Contenido

- [Montaje y selección de planos](skills/social-video-concat/references/editorial.md) · [Operaciones de Concat](skills/social-video-concat/references/concat.md) · [Sonido, color y entrega](skills/social-video-concat/references/finish.md)
- [Máscaras y composición](skills/social-video-concat/references/motion.md) · [Glow, transiciones y efectos sonoros](skills/social-video-concat/references/expressive-edits.md) · [Fuentes de recursos](skills/social-video-concat/references/media-sources.md)
- [15 estilos de motion graphics con prompts en español](skills/social-video-concat/references/motion-styles.md) · [Skills complementarias opcionales](skills/social-video-concat/references/skill-routing.md)

## Compatibilidad

La guía incluye comprobaciones realizadas con Concat 0.2.11. Ambos modos de subtitulado se probaron en macOS con Concat 0.2.13. Las funciones disponibles dependen de la versión instalada y del conector. [Notas de la versión](CHANGELOG.md)

## Créditos

**Editor.** Social Video for Concat es un proyecto independiente de Made by Ian. Utiliza [Concat](https://github.com/jub0t/Concat), de [Jareer A. · jub0t](https://github.com/jub0t), su [documentación](https://concatenate.pages.dev/docs/) y su [guía de MCP](https://concatenate.pages.dev/docs/transports/mcp/).

**Material adaptado.** La [guía de estilos en español](skills/social-video-concat/references/motion-styles.md) adapta [15 Motion Design Styles](https://vincentwei1021.github.io/mg-styles-15/), de [Yihao · Vincentwei1021](https://github.com/Vincentwei1021/mg-styles-15). Cada ficha enlaza el prompt, el ejemplo y el código originales. La [licencia MIT](LICENSE) conserva el aviso de autoría.

### Skills y colecciones opcionales

El [router](skills/social-video-concat/references/skill-routing.md) sugiere estos proyectos según las necesidades de cada plano. Sus autores los distribuyen por separado. El [directorio de créditos](skills/social-video-concat/references/credits.md) se incluye en la descarga.

| Skill o colección | Autoría | Uso en el vídeo |
| --- | --- | --- |
| [Animacedario](https://animacedario.com/) · [skill](https://animacedario.com/skill/) | [Máximo Gavete](https://github.com/omixam) · [GitHub](https://github.com/omixam/animacedario) | Vocabulario de animación y ejemplos interactivos |
| [Cinetic Studio](https://github.com/Leonxlnx/cinetic/tree/main/skills/cinetic-studio) · [3.1](https://github.com/Leonxlnx/cinetic/releases/tag/v3.1.0) | [Leon Lin · Leonxlnx](https://github.com/Leonxlnx) | Titulares al ritmo de la voz, vídeo dentro de letras, partículas, composición y revisión del ritmo |
| [Bloodshot](https://github.com/anomalyco/bloodshot) · [skill del agente](https://github.com/anomalyco/bloodshot/tree/dev/skills/bloodshot) · [CLI](https://github.com/anomalyco/bloodshot#install) | [Anomaly](https://github.com/anomalyco) | Animación por código, composición 2.5D, seguimiento, render 3D y revisión de imagen y sonido |
| [Motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | [Tejashmakwana](https://github.com/Tejashmakwana) | Dirección de movimiento para una marca |
| [`choreograph` y `animate`](https://github.com/emilkowalski/skills) | [Emil Kowalski](https://github.com/emilkowalski) | Secuencias y animación web |
| [`transitions-dev`](https://github.com/Jakubantalik/transitions.dev) | [Jakub Antalik](https://github.com/Jakubantalik) | Transiciones CSS |
| [GSAP skills](https://github.com/greensock/gsap-skills) | [GreenSock](https://github.com/greensock) | Animación en JavaScript con `gsap-core` y `gsap-timeline` |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | [HeyGen](https://github.com/heygen-com) | Vídeo en HTML e insertos renderizados |
| [Remotion skills](https://github.com/remotion-dev/skills) | [Remotion](https://github.com/remotion-dev) | `remotion-best-practices` y guías para vídeo por fotogramas en React |
| [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | [Yihao · Vincentwei1021](https://github.com/Vincentwei1021) | Planos de producto a partir de capturas de pantalla |
| [`stageshow`](https://github.com/benjitaylor/skills) | [Benji Taylor](https://github.com/benjitaylor) | Maquetas de interfaz para demostraciones |
| [Impeccable](https://github.com/pbakaus/impeccable) | [Paul Bakaus](https://github.com/pbakaus) | Diseño y acabado de interfaces |
| [`awwwards` y `jury`](https://github.com/juliobsz/skills) | [juliobsz](https://github.com/juliobsz) | Diseño y evaluación de sitios web |
| [`logo-design`](https://github.com/kaankiziltug/logo-design-skill) | [Kaan Kızıltuğ](https://github.com/kaankiziltug) | Diseño de logos originales |
| [Anatomy](https://github.com/wheresryan22/anatomy) | [Ryan · wheresryan22](https://github.com/wheresryan22) | Diagramas técnicos isométricos |
| [Colorfigures](https://april-zhu.com/colorfigures) | April Zhu | Ilustración de objetos |
| [`3dviz-pro-max`](https://github.com/viettranx/3dviz-pro-max) | [Viet Tran · viettranx](https://github.com/viettranx) | Escenas y visualización 3D |

<details>
<summary>Referencias de montaje, bancos de recursos y herramientas</summary>

- **Montaje y sonido** · [C. J. Arellano](https://www.cjarellano.com/post/editing-12-hot-tips-for-video-editors) · [Joris Hermans](https://www.jorishermans.com/blog/5-tips-for-cinematic-video-editing)
- **Narrativa de vídeo corto** · [Creator Insider · Jenny Hoyos & Todd Sherman](https://www.youtube.com/watch?v=_tWy-_otnUc) · [YouTube Shorts](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/)
- **Guías de las plataformas** · [TikTok Creative Codes](https://ads.tiktok.com/business/en-US/creative-codes) · [Meta Reels](https://business-auth.facebook.com/business/learn/lessons/create-fb-ig-reels) · [Instagram Reels](https://business-auth.facebook.com/business/ads-guide/update/video/instagram-reels/outcome-engagement)
- **Accesibilidad de los destellos** · [W3C · WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)
- **Vídeo, fotografía y archivos** · [Pexels](https://www.pexels.com/) · [Unsplash](https://unsplash.com/) ([permisos y marcas](https://help.unsplash.com/en/articles/2612329-releases-and-trademarks)) · [Wikimedia Commons](https://commons.wikimedia.org/)
- **Música, efectos y vídeo de archivo** · [Mixkit](https://mixkit.co/free-stock-music/lo-fi-beats/) · [Pixabay](https://pixabay.com/music/) · [Freesound](https://freesound.org/)
- **Bibliotecas de las plataformas** · [Meta Sound Collection](https://www.facebook.com/sound/collection/) · [TikTok Commercial Music Library](https://ads.tiktok.com/help/article/commercial-music-library?lang=en) · [YouTube Audio Library](https://support.google.com/youtube/answer/3376882)
- **Animación y renderizado** · [GSAP](https://gsap.com/) · [Remotion](https://www.remotion.dev/) · [React](https://react.dev/) · [Three.js](https://threejs.org/) · [Blender](https://www.blender.org/)
- **Procesamiento y revisión** · [FFmpeg & FFprobe](https://ffmpeg.org/download.html) · [Python](https://www.python.org/) · [NumPy](https://numpy.org/) · [OpenCV](https://opencv.org/)
- **Instalación y guías de agentes** · [Agent Skills](https://agentskills.io/specification) · [Vercel Skills CLI](https://github.com/vercel-labs/skills) · [Node.js](https://nodejs.org/) · [Git](https://git-scm.com/) · [OpenAI Codex](https://developers.openai.com/codex/skills/) · [Anthropic Claude Code](https://code.claude.com/docs/en/skills)

La [guía de recursos](skills/social-video-concat/references/media-sources.md) explica cómo comprobar las licencias. Acredita cada recurso y a su autor según las condiciones de uso.

</details>

El banner, las portadas y los vídeos son ejemplos de Made by Ian. La licencia MIT de la skill cubre las instrucciones y el código. Consulta con el autor antes de reutilizar el material de marca o los vídeos.
