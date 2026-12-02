---
name: song-analysis-music-dna
description: Analyze one song's genre, mood, instrumentation, rhythm, harmony, vocals, arrangement, and production. Record evidence-backed Music DNA and turn it into original English music prompts. Use for single-track breakdowns, version checks, audio analysis, and reference analysis for Music DNA Studio.
license: MIT
metadata:
  version: "1.1"
---

# Song Analysis & Music DNA

Break down a specific recording into comparable musical traits and use them to design an original track. Default to English for the analysis unless the user requests another language.

## Evidence

Label each finding and cite its source. For audio evidence, include the recording version, method, and relevant time range.

- **Verified** — An official source, score, producer interview, or reliable record explicitly supports the claim for this version. Catalogs and tempo databases are leads, especially when they publish estimates or conflate versions.
- **Audio measurement** — Only for a recording actually processed. Tempo and key estimates remain estimates. Give the method, input, and uncertainty.
- **Listening judgment** — Describe what was actually heard. Explicitly identify any recollection as such. In Studio mode, only current listening qualifies. Attribute text summaries to their sources.
- **Inference** — Explain the evidence behind a plausible interpretation. Mark unsupported details as unknown.

If you have no accessible audio, say what public information or recollection you used and whether you could verify it. Do not invent measurements, listening, production credits, instruments, or song sections.

## Workflow

1. Identify the title, artist, album, and version. Distinguish original release from live, remix, remaster, cover, and other releases.
2. Look for version-specific tempo, key, meter, duration, and credits. Prefer primary sources. If credible sources disagree, show both and consider half/double tempo or relative major/minor.
3. If you can analyze the supplied audio, use a suitable tool, such as Python and librosa, to estimate tempo and key and measure duration and segment energy. Chroma correlation against Krumhansl profiles is one option for key candidates. Record sample rate and method. Note modulation, mode, and polyphonic ambiguity. RMS describes energy and does not establish song form. Report contradictions between measurement and published data.
4. Analyze the following dimensions where evidence permits:
   - **Genre:** primary and secondary genres, arrangement and period traits, with reasons.
   - **Mood:** emotional character and atmosphere, plus changes across evidenced sections.
   - **Instruments:** timbre, function, timestamps, and emotional role. Distinguish acoustic sources from imitations or ambiguous synth tones.
   - **Tempo and rhythm:** BPM, meter, groove, and perceived pace. BPM alone does not establish meter. Approximate descriptive bands: slow 60–80, moderate 80–110, mid 110–125, upbeat 125–140, fast 140+.
   - **Key and harmony:** key candidates, modes, modulations, and chord features supported by evidence. Major and minor do not determine mood by themselves. Give full progressions only when evidenced.
   - **Vocals:** range impression, timbre, delivery, harmonies, doubling, reverb, and delay. Do not infer identity or formal voice classification from timbre alone.
   - **Arrangement and production:** observed sections, build-up, climax, stereo space, compression, and balance. Distinguish audible effects from unverified equipment, plugins, and credits.

## Original music prompts

Describe concrete, independently reusable traits across genre, mood, tempo, key when supported, instruments, vocals, arrangement, production, chorus, and emotional arc. Label newly chosen tempo, harmony, and other design decisions separately from facts about the reference. Create an original direction without copying recognizable melodies, lyrics, signature passages, or a singer's voice. Omit artist, band, and song names from generation prompts. Check current official documentation before claiming platform-specific features or limits.

Provide two copyable English code blocks, each with brief explanatory context: a comma-separated Style prompt targeting 200 characters including punctuation and spaces, and a full prompt. If asked for lyrics structure, provide section labels and original examples without reference lyrics.

## Output

Name the song, artist, and version, then summarize its main traits in two or three evidence-backed sentences. Cover genre and mood, instruments, tempo/meter/key/duration, vocals, arrangement and production, prompts, and five to eight Music DNA keywords. Match depth to the evidence. When called from Studio, return only the reference traits needed for fusion and do not invoke Studio recursively.

For a simple comparison or blend, extract one or two abstract elements per track, map their sources, and explain why they fit together. For weights, per-dimension assignments, database updates, or iteration, use the installed Music DNA Studio skill. Check sources, version, uncertainty, prompt originality, and length before delivery.
