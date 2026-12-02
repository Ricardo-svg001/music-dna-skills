---
name: music-dna-studio
description: Extract and combine musical elements from 2–5 reference songs. Build Music DNA records, an original creative blueprint, and English music prompts, then assess and refine generated results.
license: MIT
metadata:
  version: "2.0"
---

# Music DNA Studio

Analyze → design → generate → evaluate → refine. Default to English for analysis unless the user requests another language. If generation is unavailable, deliver prompts ready to use and assess the result when the user provides it. Never claim a generation or listening step was performed without evidence.

## References and records

Use the installed `song-analysis-music-dna` skill or read the sibling [single-song skill](../song-analysis-music-dna/SKILL.md). If missing, organize the user's elements, weights, and constraints using the following evidence rules. Request the companion skill if a full reference analysis is needed.

Use consistent terms for genre, mood, instruments, tempo/rhythm, key/harmony, vocals, arrangement, and production. Analyze only as deeply as the fusion needs. Label each claim **Verified**, **Audio measurement**, **Listening judgment**, or **Inference**, with a source or an audio version, method, and timestamp. Listening judgments require actual listening. Consider double/half tempo, modulation, and modal ambiguity. Mark unsupported facts as unknown.

Use these fields for each recording:

```text
song_title, artist, release_year, version, primary_genre, secondary_genres, mood, atmosphere, bpm, time_signature, musical_key, chord_progression, instruments, vocal_type, vocal_timbre, vocal_delivery, arrangement, production_style, emotional_progression, confidence_level, sources
```

Keep list fields consistent and map sources and evidence labels to their fields. Base overall confidence on the weakest important hard datum: **high** for corroborated facts, **medium** for credible estimates with ambiguity, **low** for missing evidence or substantial disagreement. Mood confidence does not increase confidence in tempo or key.

When asked to save, look for the existing Music DNA database in the specified or accessible location. Prefer a spreadsheet artifact; use `music_dna.csv` if unavailable. Use suitable spreadsheet tools. Keep one row per title, artist, and version. Distinguish live performances, remixes, remasters, and edits. Clarify ambiguous versions if deduplication depends on them. Preserve fields and sources that new evidence does not supersede.

## Fusion

- Use 2–5 references. With one reference, offer a single-song analysis or plan; with more than five, help pick a subset.
- Extract two to four distinctive, separable traits per reference. Use abstract musical elements, not recognizable melodies, lyrics, or signature sections.
- Normalize nonnegative weights to 100%. Clarify contradictions or all-zero weights. If unspecified use equal weights and state the assumption. If a single default is needed despite a tie, prefer the earliest listed reference and label it.
- Weights express creative influence, not mixing levels or a guaranteed generator response. Place strongly weighted traits earlier in the prompt and describe them more concretely. Use numeric prompt weights only if the tool explicitly supports them.
- Assign source songs independently to genre, mood, instruments, tempo, key, vocals, melody characteristics, arrangement, production, and chorus. Explicit assignments override weights. Default unassigned traits to the highest-weight reference and label them as defaults. Mark absent evidence as unknown and label new choices as creative settings.
- If traits conflict, explain the concrete tension and suggest a compromise. Consider groove, energy, half/double-time feel, or applying different traits in different sections before ruling out a combination.

## Creative blueprint and prompts

Define positioning, audience, emotional theme, primary genre, vocals, instrumentation, tempo, harmony, arrangement arc, chorus, and production. Separate reference evidence from new decisions.

Write the following as separate copyable English code blocks with brief explanatory context. Keep artist, band, and song names out of all generation prompts, including lyrics direction; the internal reference table may name them.

1. **Full Prompt** — genre, mood, tempo, instruments, vocals, arrangement, production, and emotional development.
2. **Short Prompt** — comma-separated Style tags, high-weight elements first. Aim for 200 characters including spaces and punctuation unless a confirmed platform limit differs.
3. **Negative Prompt** — relevant exclusions only. Use a dedicated field when supported. Otherwise consider concise “no …” wording at the end of Style, subject to limits and tool behavior.
4. **Lyrics Direction** — theme, perspective, progression, language, and verse/chorus/bridge guidance. No quoted reference lyrics. Mark not applicable for instrumentals.

Use a generic format for unspecified tools. Verify the official documentation when platform syntax, fields, features, or limits matter.

## Evaluation and iteration

Compare the resulting audio with the blueprint. If audio and tools are available, estimate BPM and key, note ambiguities, and measure segment energy without treating RMS as song form. Say when feedback relies only on the user's description or when measurement is unavailable.

Score genre, mood, instruments, vocals, arrangement, chorus, and overall consistency from 1 to 5 with evidence, or mark them unevaluable. Identify one to three largest gaps. Treat causes such as vague wording, conflicts, and tag order as hypotheses. Revise only the prompt parts tied to the gaps, preserve the rest, and record the change, reason, version, and comparison.

## Delivery

For a full fusion, deliver concise analyses, DNA traits, weights, a trait-source table, the blueprint, and the prompt blocks. For brief or prompt-only requests, give weights, source mappings, and Full, Short, and Negative prompts, using a blueprint internally. For analysis, saving, or iteration alone, deliver the relevant part. Check sources, version identity, 100% weight total, explicit overrides, prompt originality and length, and what was actually performed.
