![Social Video for Concat](assets/cover.png)

[English](README.md) · [Instalación](#instalación) · [Ejemplos](#ejemplos) · [Seguridad](SECURITY.md) · [Cambios](CHANGELOG.md)

# Social Video for Concat

Convierte un guion, tus grabaciones o un primer montaje en un vídeo vertical con una línea de tiempo editable. Esta [skill](https://agentskills.io/specification) independiente guía al agente en la selección de planos, los subtítulos, el sonido y la revisión del vídeo exportado en [Concat](https://github.com/jub0t/Concat).

> «Usa subtítulos de lectura durante la entrevista y cambia a cinéticos cuando enumero los fallos. Respeta las pausas y corta al plano del producto en el último golpe de música».

## Vídeos de Made by Ian

| Showreel · Inglés · 34,5 s | A contratiempo · Español · 20,7 s |
| :---: | :---: |
| https://github.com/user-attachments/assets/fd87c505-1a0b-455d-bc79-b9ef107f97f2 | https://github.com/user-attachments/assets/5037d5fb-6cd1-4151-9426-33ab693e6f4a |

<details>
<summary>Ver portadas originales</summary>

<p>
  <img src="assets/showreel.png" width="228" alt="Social Video for Concat — Showreel">
  <img src="assets/a-contratiempo.png" width="228" alt="A contratiempo — Este vídeo lo editó una IA">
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

Para convertir un logo en partículas que se reúnen formando una onda de audio, el agente puede recurrir a [Cinetic Studio](https://github.com/Leonxlnx/cinetic/tree/main/skills/cinetic-studio). Se instala por separado. Sin ella, el agente puede usar las herramientas del proyecto o proponer una transición más sencilla. [Cuándo usar Cinetic y cómo comprobar el resultado](skills/social-video-concat/references/skill-routing.md#when-to-involve-cinetic-studio)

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

Descarga el [ZIP de la versión 1.4.0](https://github.com/madebyian-es/social-video-concat/releases/download/v1.4.0/social-video-concat-v1.4.0.zip) y descomprímelo. Copia la carpeta `social-video-concat` que contiene `SKILL.md` en una de las ubicaciones de la tabla. Si has clonado el repositorio completo, copia solo `skills/social-video-concat/`. Los vídeos y portadas pertenecen a la página del proyecto en GitHub.

| Agente | Carpeta del proyecto | Carpeta de usuario |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |

### Primera ejecución

La instalación por terminal o ZIP solo añade la skill. Al usarla por primera vez, el agente comprueba qué herramientas puede utilizar y te sugiere un perfil. Puedes pedir «Revisa mis dependencias de Social Video for Concat» en cualquier momento.

- **Esencial** incluye Concat y su conexión MCP para editar. FFmpeg y FFprobe ayudan a revisar las exportaciones.
- **Creativa** sugiere Animacedario para buscar movimientos y opciones de animación con GSAP, Remotion, HyperFrames y Motionmaxxing.
- **Avanzada** suma Cinetic Studio, Video Shotcraft y herramientas de diseño y efectos según el plano.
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

## Compatibilidad y créditos

[Animacedario](https://animacedario.com/) es obra de [Máximo Gavete](https://github.com/omixam/animacedario). Su diccionario, sus demos y su skill se distribuyen por separado.

La guía incluye comprobaciones realizadas con Concat 0.2.11. Ambos modos de subtitulado se probaron en macOS con Concat 0.2.13. Las funciones disponibles dependen de la versión instalada y del conector. [Notas de la versión](CHANGELOG.md)

La guía de motion adapta material de la [galería de Vincentwei1021](https://github.com/Vincentwei1021/mg-styles-15). Este proyecto independiente se distribuye bajo [licencia MIT](LICENSE). Concat, las herramientas externas y los recursos enlazados tienen sus propias licencias.

El banner, las portadas y los vídeos son ejemplos de Made by Ian. La licencia MIT de la skill cubre las instrucciones y el código. Consulta con el autor antes de reutilizar el material de marca o los vídeos.
