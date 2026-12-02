---
name: music-dna-studio
description: Extraire et combiner les éléments musicaux de 2 à 5 titres de référence. Constituer des fiches Music DNA, un plan de création original et des prompts en anglais, puis évaluer et affiner les résultats générés.
license: MIT
metadata:
  version: "2.0"
---

# Music DNA Studio

Analyser, concevoir, générer, évaluer puis affiner. Présenter l’analyse en français sauf demande contraire. Sans outil de génération, livrer des prompts utilisables et évaluer le résultat quand l’utilisateur le fournit. Ne déclarer que les écoutes et générations réellement effectuées.

## Références et fiches

Utiliser le skill installé `song-analysis-music-dna` ou lire le [skill d’analyse d’un titre](../song-analysis-music-dna/SKILL.md) au même niveau. S’il manque, organiser les éléments, poids et contraintes fournis selon les règles ci-dessous. Demander le skill associé si une analyse complète des références est nécessaire.

Employer les mêmes termes pour genre, ambiance, instruments, tempo et rythme, tonalité et harmonie, voix, arrangement et production. Limiter l’analyse à ce qui sert la fusion. Étiqueter les constats **Vérifié**, **Mesure audio**, **Appréciation à l’écoute** ou **Inférence** et indiquer leur source, ou la version, la méthode et le repère audio. Réserver l’écoute aux fichiers réellement écoutés. Examiner les ambiguïtés de tempo, de modulation et de mode. Laisser les données sans preuve inconnues.

Utiliser les champs suivants pour chaque enregistrement :

```text
song_title, artist, release_year, version, primary_genre, secondary_genres, mood, atmosphere, bpm, time_signature, musical_key, chord_progression, instruments, vocal_type, vocal_timbre, vocal_delivery, arrangement, production_style, emotional_progression, confidence_level, sources
```

Uniformiser les champs à plusieurs valeurs. Associer chaque champ à sa source et à son niveau de preuve. Baser la confiance globale sur la donnée objective importante la moins étayée : high pour les faits corroborés, medium pour les mesures crédibles mais ambiguës, low si les preuves manquent ou divergent nettement. Une ambiance évidente ne valide pas le BPM ou la tonalité.

Si l’utilisateur demande l’enregistrement, chercher la base Music DNA existante à l’emplacement indiqué ou accessible. Privilégier un tableur, ou `music_dna.csv` à défaut. Garder une ligne par combinaison titre, artiste et version. Distinguer concert, remix, remaster et montage. Clarifier la version si le dédoublonnage en dépend. Conserver tout champ ou source que les nouvelles preuves ne remplacent pas.

## Fusion

- Utiliser de 2 à 5 références. Avec un seul titre, proposer une analyse ou un plan individuel. Au-delà de cinq, aider à réduire la sélection.
- Extraire deux à quatre traits distinctifs et réutilisables par référence. Éviter toute reprise de mélodie, paroles ou passage caractéristique.
- Ramener les poids non négatifs à 100 %. Clarifier un total nul ou des demandes contradictoires. En l’absence de poids, répartir à parts égales et le signaler. Si une égalité exige une seule référence par défaut, prendre la première citée en le précisant.
- Les poids décrivent l’influence créative. Ils ne représentent pas un niveau de mixage ni une réaction garantie du générateur. Placer les traits les plus pondérés en tête avec des descriptions concrètes. Utiliser les poids numériques seulement si l’outil les accepte explicitement.
- Attribuer séparément une source au genre, à l’ambiance, aux instruments, au tempo, à la tonalité, à la voix, aux traits mélodiques, à l’arrangement, à la production et au refrain. Les consignes explicites priment. Choisir par défaut la référence la plus pondérée et l’indiquer. Distinguer les faits inconnus des nouveaux choix créatifs.
- En cas de tension, expliquer le conflit et proposer un compromis. Examiner le groove, l’énergie, le ressenti à mi-temps ou en double temps, ou une répartition par section.

## Plan créatif et prompts

Définir le positionnement, le public, le thème émotionnel, le genre principal, la voix, les instruments, le tempo, l’harmonie, l’évolution de l’arrangement, le refrain et la production. Séparer les résultats de l’analyse des choix nouveaux.

Fournir des blocs de code séparés en anglais et une brève explication. Les noms de titres, d’artistes et de groupes sont admis dans le tableau des sources, mais pas dans les prompts de génération, y compris les consignes de paroles.

1. **Full Prompt** — genre, ambiance, tempo, instruments, voix, arrangement, production et progression émotionnelle.
2. **Short Prompt** — balises Style séparées par des virgules, en commençant par les traits dominants. Viser 200 caractères, espaces et ponctuation compris, sauf limite vérifiée différente.
3. **Negative Prompt** — exclusions pertinentes seulement. Employer le champ prévu, ou envisager une brève formule « no … » en fin de Style selon les limites de l’outil.
4. **Lyrics Direction** — thème, point de vue, évolution, langue, couplet, refrain et pont. Aucune parole de référence. Sans objet pour l’instrumental.

Si l’outil n’est pas indiqué, rester générique. Vérifier la documentation officielle si les champs, la syntaxe ou les limites sont déterminants.

## Évaluation et itération

Comparer l’audio obtenu et le plan. Si le fichier et les outils sont disponibles, estimer BPM et tonalité et mesurer l’énergie par segment. Expliquer les ambiguïtés. Le RMS ne suffit pas à établir la structure. Indiquer si l’évaluation repose uniquement sur la description de l’utilisateur ou si une mesure est impossible.

Évaluer de 1 à 5, avec justification, genre, ambiance, instruments, voix, arrangement, refrain et cohérence d’ensemble. Indiquer « non évaluable » si les preuves manquent. Relever les un à trois écarts principaux. Considérer formulation, conflit et ordre des balises comme des pistes à vérifier. Modifier seulement les parties concernées du prompt et noter la version, la raison et la comparaison.

## Livrable

Livrer les analyses synthétiques, les traits Music DNA, les poids, le tableau des sources par élément, le plan et les prompts. Pour une demande de réponse courte ou limitée aux prompts, utiliser le plan en interne et livrer poids, sources, Full, Short et Negative. Pour une analyse, un enregistrement ou une itération seuls, livrer la partie pertinente. Vérifier sources, versions, total de 100 %, choix explicites, originalité, longueur et opérations réellement effectuées.
