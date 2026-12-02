---
name: song-analysis-music-dna
description: Analizar el género, el ambiente, la instrumentación, el ritmo, la armonía, las voces, el arreglo y la producción de una canción. Documentar su Music DNA con fuentes y crear prompts originales en inglés. Para análisis de audio, comprobación de versiones y referencias de Music DNA Studio.
license: MIT
metadata:
  version: "1.1"
---

# Análisis de una canción y Music DNA

Descomponer una grabación concreta en rasgos musicales comparables para diseñar una canción original. Presentar el análisis en español, salvo indicación contraria.

## Evidencia

Etiquetar cada hallazgo e indicar su fuente. Para la evidencia de audio, incluir la versión, el método y el punto de la grabación.

- **Verificado** — Una fuente oficial, partitura, entrevista con el equipo de producción u otra fuente fiable respalda el dato para esta versión. Los catálogos y las bases de tempo sirven de pista y pueden mezclar versiones o publicar estimaciones.
- **Medición de audio** — Cálculo sobre un archivo que se procesó. Indicar método, entrada e incertidumbre de las estimaciones de BPM y tonalidad.
- **Juicio de escucha** — Observación de una escucha real. Identificar como tal cualquier recuerdo. En Studio solo cuenta la escucha efectuada para la tarea. Atribuir los resúmenes de fuentes escritas.
- **Inferencia** — Explicar qué indicios sostienen la interpretación. Marcar como desconocidos los datos sin respaldo.

Si no hay audio accesible, aclarar qué fuentes públicas o recuerdos se usaron y qué se pudo verificar. No inventar mediciones, escuchas, créditos, instrumentos ni secciones.

## Procedimiento

1. Identificar título, artista, álbum y versión. Distinguir el lanzamiento original de un directo, remezcla, remasterización o versión de otro intérprete.
2. Buscar tempo, tonalidad, compás, duración y créditos para esa versión. Priorizar fuentes primarias. Si discrepan, presentar los valores en paralelo y considerar tempo a la mitad o al doble y tonalidades relativas.
3. Si se puede procesar el archivo, usar herramientas como Python y librosa para estimar el tempo y la tonalidad y medir duración y energía por segmento. La correlación de cromas con los perfiles de Krumhansl permite proponer tonalidades candidatas. Registrar frecuencia de muestreo y método. Considerar modulación, modo y ambigüedad polifónica. La energía RMS no basta para identificar la estructura. Señalar discrepancias con datos publicados.
4. Analizar estas dimensiones según la evidencia disponible:
   - **Género:** géneros principales y secundarios, estilo de arreglo y rasgos de época con su justificación.
   - **Ambiente:** carácter emocional, atmósfera y cambios entre secciones confirmadas.
   - **Instrumentos:** timbre, función, ubicación y efecto emocional. Distinguir fuentes acústicas de imitaciones y sonidos sintéticos ambiguos.
   - **Tempo y ritmo:** BPM, compás, patrón rítmico y velocidad percibida. El BPM por sí solo no revela el compás. Rangos orientativos: lento 60–80, moderado 80–110, medio 110–125, animado 125–140, rápido desde 140.
   - **Tonalidad y armonía:** tonalidades candidatas, modos, modulaciones y rasgos de los acordes con respaldo. El modo mayor o menor no determina por sí solo la emoción. Dar progresiones completas solo con evidencia.
   - **Voz:** impresión de tesitura, timbre, interpretación, armonías, doblado de voces, reverberación y retardo. No inferir identidad ni clasificación vocal formal a partir del timbre.
   - **Arreglo y producción:** secciones observadas, crecimiento, clímax, espacio estéreo, compresión y balance. Separar lo audible de equipos, plugins y créditos sin confirmar.

## Prompts para música original

Usar rasgos concretos y reutilizables de género, ambiente, tempo, tonalidad respaldada, instrumentos, voz, arreglo, producción, estribillo y desarrollo emocional. Separar decisiones nuevas de los datos de la referencia. Evitar reproducir melodías, letras, pasajes distintivos o la voz de un artista. Excluir nombres de canciones, artistas y grupos de los prompts de generación. Consultar la documentación oficial antes de afirmar funciones o límites específicos.

Entregar dos bloques de código en inglés con una breve explicación: una versión Style separada por comas, con objetivo de 200 caracteres incluidos espacios y signos, y una versión completa. Si se pide una estructura de letra, dar marcadores de sección y ejemplos originales sin citar la referencia.

## Entrega

Indicar título, artista y versión, con dos o tres frases que resuman los rasgos respaldados. Cubrir género y ambiente, instrumentos, BPM, compás, tonalidad, duración, voz, arreglo, producción y prompts. Cerrar con cinco a ocho palabras clave de Music DNA. Ajustar el detalle a la evidencia. Si Studio solicita el análisis, devolver solo lo necesario para la fusión y no volver a invocar Studio.

Para una comparación o fusión simple, extraer uno o dos rasgos abstractos por canción, indicar su origen y explicar su compatibilidad. Para pesos, asignaciones por dimensión, base de datos o iteración, usar Music DNA Studio si está instalado. Comprobar fuentes, versión, incertidumbre, originalidad y extensión antes de entregar.
