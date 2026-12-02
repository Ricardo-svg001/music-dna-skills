---
name: music-dna-studio
description: Extraer y combinar elementos musicales de 2 a 5 canciones de referencia. Crear fichas Music DNA, un plan creativo original y prompts en inglés, y evaluar y mejorar los resultados generados.
license: MIT
metadata:
  version: "2.0"
---

# Music DNA Studio

Analizar, diseñar, generar, evaluar y mejorar. Presentar el análisis en español salvo indicación contraria. Si no hay herramienta de generación, entregar prompts listos para usar y evaluar el resultado cuando el usuario lo facilite. Declarar solo las escuchas y generaciones que se hayan realizado.

## Referencias y fichas

Usar la skill instalada `song-analysis-music-dna` o leer la [skill de análisis de una canción](../song-analysis-music-dna/SKILL.md) en la carpeta contigua. Si falta, ordenar primero los elementos, pesos y restricciones que dio el usuario con estas reglas. Solicitar la skill complementaria cuando se necesite un análisis completo.

Usar términos uniformes para género, ambiente, instrumentos, tempo y ritmo, tonalidad y armonía, voces, arreglo y producción. Analizar hasta el nivel que requiera la fusión. Etiquetar cada afirmación como **Verificado**, **Medición de audio**, **Juicio de escucha** o **Inferencia**. Indicar la fuente o la versión de audio, el método y el punto temporal. Solo atribuir a la escucha lo que se oyó de verdad. Considerar tempo a la mitad o al doble, modulación y ambigüedad modal. Dejar como desconocido lo que no tenga respaldo.

Usar estos campos para cada grabación:

```text
song_title, artist, release_year, version, primary_genre, secondary_genres, mood, atmosphere, bpm, time_signature, musical_key, chord_progression, instruments, vocal_type, vocal_timbre, vocal_delivery, arrangement, production_style, emotional_progression, confidence_level, sources
```

Normalizar los campos con varios valores y vincular fuentes y niveles de evidencia a cada campo. La confianza global depende del dato objetivo importante menos respaldado: high si está corroborado, medium para mediciones plausibles pero ambiguas, low si faltan pruebas o discrepan mucho. La seguridad sobre el ambiente no aumenta la del tempo o la tonalidad.

Si se pide guardar, buscar la base Music DNA existente en el lugar indicado o accesible. Preferir una hoja de cálculo y usar `music_dna.csv` si no está disponible. Mantener una fila por título, artista y versión. Diferenciar directos, remezclas, remasterizaciones y ediciones. Aclarar versiones ambiguas si afectan a la detección de duplicados. Conservar los campos y fuentes que sigan vigentes.

## Fusión

- Usar de 2 a 5 referencias. Con una, ofrecer análisis individual o un plan. Con más de cinco, ayudar a elegir un subconjunto.
- Extraer entre dos y cuatro rasgos distintivos y separables por referencia. Evitar melodías, letras y pasajes reconocibles.
- Normalizar los pesos no negativos al 100 %. Aclarar un total de cero o instrucciones contradictorias. Sin indicaciones, asignar pesos iguales y explicitarlo. Si un empate exige una única fuente por defecto, elegir la primera que se indicó y señalarlo.
- Los pesos representan influencia creativa. No son niveles de mezcla ni garantizan un resultado. Describir al principio y con más detalle los rasgos dominantes. Usar números en el prompt solo si la herramienta admite pesos explícitos.
- Asignar fuentes independientes a género, ambiente, instrumentos, tempo, tonalidad, voz, rasgos melódicos, arreglo, producción y estribillo. Las asignaciones explícitas tienen prioridad. Cuando no exista una, usar por defecto la referencia con más peso y señalarlo. Distinguir lo desconocido de las decisiones creativas nuevas.
- Si hay tensión, explicar el conflicto y proponer un punto medio. Considerar patrón rítmico, energía, sensación de medio tiempo o doble tiempo, y reparto por secciones.

## Plan creativo y prompts

Definir posicionamiento, público, tema emocional, género principal, voz, instrumentos, tempo, armonía, evolución del arreglo, estribillo y producción. Separar los hallazgos sobre las referencias de las decisiones nuevas.

Entregar bloques de código separados en inglés y una breve explicación. Los nombres de artistas, grupos y títulos pueden figurar en el registro interno, pero no en los prompts de generación ni en las instrucciones de letra.

1. **Full Prompt** — género, ambiente, tempo, instrumentos, voz, arreglo, producción y progresión emocional.
2. **Short Prompt** — etiquetas Style separadas por comas, con los rasgos de más peso primero. Apuntar a 200 caracteres con espacios y signos, salvo que exista un límite verificado distinto.
3. **Negative Prompt** — solo exclusiones pertinentes. Usar el campo correspondiente si existe. Si falta, considerar una indicación breve «no …» al final de Style según las limitaciones de la herramienta.
4. **Lyrics Direction** — tema, punto de vista, evolución, idioma y orientación para estrofa, estribillo y puente. No citar letras de referencia. Marcar como no aplicable en obras instrumentales.

Usar un formato genérico si no se indica una herramienta. Comprobar su documentación oficial si importan sus campos, su sintaxis o sus límites.

## Evaluación e iteración

Comparar el resultado con el plan. Con audio y herramientas, estimar BPM y tonalidad y medir energía por segmento. Explicar las ambigüedades. No deducir la estructura solo del RMS. Indicar cuando la evaluación se basa únicamente en una descripción o cuando no se puede medir.

Puntuar de 1 a 5, con pruebas, género, ambiente, instrumentos, voz, arreglo, estribillo y coherencia global. Si faltan pruebas, marcar como no evaluable. Señalar entre una y tres diferencias principales. Tratar la redacción imprecisa, los conflictos y el orden de etiquetas como hipótesis. Cambiar solo las partes relacionadas y registrar la versión, el motivo y la comparación.

## Entrega

Para una fusión completa, entregar análisis breves, rasgos Music DNA, pesos, tabla de fuentes por rasgo, plan y prompts. Si se pide una respuesta breve o solo prompts, preparar el plan internamente y entregar pesos, fuentes y Full, Short y Negative. Si la tarea es solo analizar, guardar o iterar, entregar la parte correspondiente. Verificar fuentes, versiones, suma del 100 %, instrucciones explícitas, originalidad y extensión de los prompts y acciones realmente realizadas.
