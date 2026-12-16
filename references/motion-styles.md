# 15 estilos de motion graphics para Concat

Referencia adaptada de [15 Motion Design Styles, de Vincentwei1021](https://vincentwei1021.github.io/mg-styles-15/). Cada ficha contiene un prompt en español pensado para un plano o un montaje en Concat y enlaza el vídeo, el prompt original y el código del ejemplo. Los nombres y enlaces siguen el orden de la galería.

## Cómo elegir y adaptar un estilo

- Para **explicar**, considera 02 (isométrico), 03 (vectorial) o 07 (pegatinas y datos). Para un **logo, transición o cierre**, 04 (línea), 05 (3D), 06 (morph), 10 (aurora) o 14 (líquido). Para dar un **carácter reconocible**, 01 (dibujo), 08 (HUD), 09 (collage), 11 (Bauhaus), 12 (VHS) o 13 (píxel). Para **reacciones sobre metraje**, 15 (rótulos de variedades).
- Completa el prompt con el objetivo, el material disponible, el punto de entrada, la duración, el formato y los fotogramas por segundo del proyecto, el texto y los colores. Trata los diez segundos de la galería como una muestra. Si combinas estilos, asigna una función concreta a cada uno, como collage para el gancho y rótulos de reacción para el remate.
- Haz coincidir los cambios visuales con un gesto, palabra, corte o golpe musical. Anota los momentos clave en segundos o fotogramas. Esta lista también puede guiar el sonido. Revisa el encuadre vertical y la lectura de texto al tamaño de un móvil.
- Conserva el metraje, los cortes y los subtítulos de diálogo como capas editables en Concat cuando sea posible. Para trazados complejos, refracción, simulaciones o 3D, prepara un insert con el renderizador disponible y verifica un fragmento corto según la [guía de composición](motion.md). Comprueba en Concat los bordes, el encuadre y la transparencia antes de montar el plano entero.

## 01 · Dibujo fotograma a fotograma (Line Boil)

**Prompt adaptable.** «Anima [objeto o gesto] como un dibujo hecho a mano. Usa un contorno que cambia ligeramente entre poses y una paleta corta sobre papel. Para [acción rápida], exagera una sola pose de paso y vuelve enseguida al trazo tranquilo. Cierra con [texto o símbolo] legible y sincroniza un roce o un golpe suave con el gesto.»

**Aplicación en Concat.** Usa una textura y un título editable para una versión sencilla. Si el contorno cambia de verdad, genera varias poses en Canvas o SVG, alterna los dibujos a una cadencia más baja que la del proyecto y renderiza el insert. Revisa que el temblor conserve la silueta.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#05-cel-boil) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/05-cel-boil.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/05-cel-boil)

## 02 · Isométrico 2.5D

**Prompt adaptable.** «Representa [proceso o lugar] como una maqueta isométrica. Monta primero la base, incorpora las piezas en el orden en que importa entenderlas y muestra [acción] con un único recorrido animado. Mantén el ángulo estable y acaba en una vista donde se lea la relación entre las partes.»

**Aplicación en Concat.** Monta un diagrama ya dibujado con piezas en capas y keyframes de posición. Para construir la maqueta recurre a SVG o a una cámara ortográfica de Three.js. Si hay etiquetas largas, mantenlas como títulos en Concat.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#03-isometric) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/03-isometric.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/03-isometric)

## 03 · Vectorial plano

**Prompt adaptable.** «Explica [beneficio] con figuras planas y dos o tres colores de la marca. Haz que [forma principal] entre, active [estado] y se convierta en la máscara que lleva al siguiente plano. Dale una pequeña anticipación antes del cambio y deja quieto el resultado el tiempo necesario para leerlo.»

**Aplicación en Concat.** Usa formas y títulos con keyframes para movimientos sencillos. Si una forma se convierte en la transición, construye el movimiento como SVG o Canvas y alinea su posición con el plano entrante.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#01-flat-vector) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/01-flat-vector.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/01-flat-vector)

## 04 · Dibujo de línea (Line Art)

**Prompt adaptable.** «Deja que una línea revele [recorrido, objeto o monograma]. Haz que la velocidad del trazo baje en los giros y que cada tramo aporte algo al dibujo. Al finalizar, abre el encuadre para mostrar la figura completa y acompaña el último gesto con un sonido corto.»

**Aplicación en Concat.** Alinea la entrada del trazo con el plano de fondo o prepara una transición a pantalla completa. Para una línea que sigue una trayectoria, anima la longitud de un trazado SVG y renderiza el resultado. Comprueba el grosor en vertical.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#02-line-art) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/02-line-art.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/02-line-art)

## 05 · Render 3D de producto

**Prompt adaptable.** «Muestra [producto] como la pieza central de un set de estudio. Empieza con un detalle del material, introduce un movimiento que afecte físicamente a los objetos de alrededor y resuelve en un plano donde el producto se reconozca al instante. Coloca el acento de sonido en el contacto y reserva sitio para [título].»

**Aplicación en Concat.** Renderiza el plano en Blender u otro motor 3D disponible, con la relación de aspecto y la cadencia del montaje. Añade el título y los acentos de audio en Concat para ajustarlos al corte. El [proceso de render del ejemplo](https://github.com/Vincentwei1021/mg-styles-15/blob/main/demos/04-3d-render/README.md) detalla el paso de Blender a la secuencia de imágenes.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#04-3d-render) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/04-3d-render.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/04-3d-render)

## 06 · Transformación de formas (Shape Morph)

**Prompt adaptable.** «Conecta [figura A] y [figura B] mediante una transformación que explique su relación. Alinea sus puntos de referencia y pasa por una silueta sencilla si el contorno se enreda. Haz coincidir la llegada a la segunda forma con [corte o golpe] y sostén esa figura para que se reconozca.»

**Aplicación en Concat.** Un corte por silueta funciona si basta con sugerir el cambio. Para interpolar el contorno, prepara SVG con un motor como GSAP o Flubber y comprueba el fotograma intermedio antes de importar.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#08-morph) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/08-morph.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/08-morph)

## 07 · Explicador con pegatinas y datos

**Prompt adaptable.** «Presenta [pregunta concreta] con recortes de objetos, contornos claros y etiquetas cortas. Pasa del objeto entero a [detalle clave] y después a un gráfico que responda a la pregunta. Usa datos verificados, deja reposar la cámara al mostrar números y sincroniza cada etiqueta con la narración.»

**Aplicación en Concat.** Combina recortes PNG, títulos y encuadres con keyframes. Prepara el gráfico en SVG si necesita escalas precisas o si hay que animar muchas partes. Usa un solo acento cromático para los datos que importan.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#19-paperclip) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/19-paperclip.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/19-paperclip)

## 08 · HUD cyberpunk y UI ficticia

**Prompt adaptable.** «Crea una interfaz ficticia que haga visibles los estados de [sistema imaginario]. Construye por capas una retícula oscura, una lectura central y un barrido. Reserva el segundo color para [cambio de estado] y apóyalo con un bip discreto. Da prioridad a la señal principal y marca los datos inventados como simulación cuando puedan confundirse con datos reales.»

**Aplicación en Concat.** Deja las lecturas importantes como títulos editables. Usa SVG o Canvas para líneas, indicadores y máscaras. Renderiza el conjunto fuera si incluye un holograma 3D o reflejos complejos.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#22-hud) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/22-hud.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/22-hud)

## 09 · Collage y recortes

**Prompt adaptable.** «Convierte [tema] en una página editorial animada. Combina recortes con borde de tijera, papel y un punto de semitono. Presenta las piezas con poses escalonadas y usa [recorte] como bisagra o máscara para revelar el remate. Marca uno o dos contactos con sonidos de papel.»

**Aplicación en Concat.** Apila recortes con transparencia y pivotes bien colocados, o alterna imágenes fijas para obtener poses discretas. Si el recorte atraviesa otras capas o hay muchas piezas, precompón el plano y deja el texto principal fuera del render.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#06-collage) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/06-collage.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/06-collage)

## 10 · Aurora y vidrio translúcido

**Prompt adaptable.** «Crea un ambiente pausado para [producto o idea]. Haz que luz de tonos cercanos se mueva detrás de paneles de vidrio. Usa la profundidad para guiar la vista hacia [detalle] y deja que una sola lente o reflejo destaque el momento central. Mantén el título contrastado durante todo el desplazamiento.»

**Aplicación en Concat.** Usa el render como fondo y superpón títulos y tarjetas estáticas si basta con sugerir profundidad. Para que una lente desvíe el fondo o una tarjeta lo refracte, renderiza esa interacción en WebGL y revisa que no haya bandas visibles en el degradado.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#12-aurora-glass) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/12-aurora-glass.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/12-aurora-glass)

## 11 · Geometría Bauhaus

**Prompt adaptable.** «Compón un cartel cinético para [tema] sobre una retícula modular. Haz que círculos, triángulos y rectángulos cambien de módulo o giren en pulsos claros. Reserva el último compás para que las piezas formen un cartel con jerarquía tipográfica y espacio para [texto].»

**Aplicación en Concat.** Coloca cada forma en una pista y fija posiciones de origen y destino en la retícula. Elige pocos puntos de sincronía con la música. Para una cascada de muchos módulos, compón en SVG o Canvas y conserva la posibilidad de cambiar el texto en Concat.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#09-bauhaus) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/09-bauhaus.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/09-bauhaus)

## 12 · Synthwave y VHS

**Prompt adaptable.** «Construye una entrada nocturna para [tema o marca] con horizonte geométrico, luces de neón y movimiento hacia el fondo. Usa un solo salto de cinta para cruzar al plano principal y coloca el título sobre un golpe de batería o un cambio de armonía. Conserva una zona limpia para la lectura.»

**Aplicación en Concat.** Trabaja con siluetas, texto y un tratamiento VHS suave al final de la cadena si la compilación dispone de él. Si el plano exige una cuadrícula con perspectiva y profundidad, genera el fondo en WebGL y monta el corte y el sonido en Concat.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#10-synthwave) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/10-synthwave.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/10-synthwave)

## 13 · Pixel art

**Prompt adaptable.** «Traduce [recorrido o acción] a una escena de píxel con sprites originales, una paleta corta y fondos que se desplacen a ritmos distintos. Mueve cada sprite en píxeles enteros y reserva un destello y un sonido breve para [descubrimiento o recompensa]. Cierra en una composición nítida.»

**Aplicación en Concat.** Renderiza al tamaño final con escalado entero y vecino más cercano antes de importar. Comprueba el resultado al 100 % y evita reescalar el insert con un filtro que difumine los bordes.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#20-pixel) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/20-pixel.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/20-pixel)

## 14 · Movimiento líquido

**Prompt adaptable.** «Haz que gotas de [material o color] se acumulen, se unan y formen una ola que revele [imagen o identidad]. Da a la unión un instante de tensión y a la llegada un rebote suave. Usa el frente de la ola como límite visible del cambio de plano y deja el resultado nítido.»

**Aplicación en Concat.** Una máscara animada puede bastar para una ola simple. Para que los bordes de las gotas se fusionen, usa un shader de metaballs u otro renderizador y prueba la transparencia sobre el plano real. Si falla, renderiza la transición junto con las placas.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#07-liquid) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/07-liquid.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/07-liquid)

## 15 · Rótulos de reacción de variedades (Hanazi)

**Prompt adaptable.** «Sobre [clip vertical], elige dos o tres reacciones que merezcan un rótulo propio. Dale a cada palabra una forma y un peso acordes con la emoción. Usa una entrada elástica breve o un acercamiento puntual en el remate y deja tiempo para leer. Mantén los subtítulos de diálogo en su pista y coloca los rótulos lejos de la cara y de la interfaz de la plataforma.»

**Aplicación en Concat.** Usa títulos con contorno y keyframes de escala. Separa rótulos expresivos, subtítulos y efectos de sonido para ajustar cada elemento. Comprueba la sincronía en el fotograma del gesto y que el texto siga legible con el sonido apagado.

[Ver ejemplo](https://vincentwei1021.github.io/mg-styles-15/#18-hanazi) · [Prompt original](https://github.com/Vincentwei1021/mg-styles-15/blob/main/prompts/18-hanazi.md) · [Código y recursos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/demos/18-hanazi)

## Recursos comunes

- [Plantilla de prompt](https://github.com/Vincentwei1021/mg-styles-15/blob/main/template.md) para definir un estilo nuevo y [rúbrica de revisión](https://github.com/Vincentwei1021/mg-styles-15/blob/main/rubric.md) para revisar el acabado.
- [Renderizador de los ejemplos](https://github.com/Vincentwei1021/mg-styles-15/blob/main/harness/render.mjs) y [biblioteca de audio](https://github.com/Vincentwei1021/mg-styles-15/tree/main/lib/audio). En la carpeta de cada ejemplo, consulta las pistas de sincronía y el script de audio para adaptar ritmo y acentos.
- [Activos compartidos](https://github.com/Vincentwei1021/mg-styles-15/tree/main/assets), [lista de tipografías](https://github.com/Vincentwei1021/mg-styles-15/blob/main/assets/fonts/README.md) y [licencias](https://github.com/Vincentwei1021/mg-styles-15#license). El autor distingue lo publicado bajo MIT de los archivos de terceros. Comprueba la licencia del recurso concreto y usa contenido original o debidamente licenciado para el montaje.
