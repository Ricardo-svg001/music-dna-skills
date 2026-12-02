---
name: song-analysis-music-dna
description: Analyser un titre par genre, ambiance, instrumentation, rythme, harmonie, voix, arrangement et production. Documenter son Music DNA avec des sources et en tirer des prompts originaux en anglais. Convient à l’analyse audio, à la vérification d’une version et aux références de Music DNA Studio.
license: MIT
metadata:
  version: "1.1"
---

# Analyse d’un titre et Music DNA

Décomposer un enregistrement précis en traits musicaux comparables pour concevoir un morceau original. Présenter l’analyse en français, sauf demande contraire.

## Niveau de preuve

Associer chaque constat à une catégorie et à une source. Pour une preuve audio, indiquer la version, la méthode et le repère temporel.

- **Vérifié** — Une source officielle, une partition, un entretien avec l’équipe de production ou une autre source fiable confirme l’information pour cette version. Les bases musicales servent de pistes et peuvent mêler des versions ou publier des estimations.
- **Mesure audio** — Calcul effectué sur un fichier réellement traité. Indiquer la méthode, l’entrée et l’incertitude des estimations de tempo ou de tonalité.
- **Appréciation à l’écoute** — Observation tirée d’une écoute réelle. Signaler explicitement tout souvenir. Dans Studio, ne retenir que l’écoute effectuée pour la tâche. Attribuer les résumés documentaires à leur source.
- **Inférence** — Expliquer les indices qui motivent l’hypothèse. Indiquer « inconnu » si les éléments manquent.

Si le fichier n’est pas accessible, indiquer les sources publiques ou les souvenirs utilisés et ce qui a pu être vérifié. N’inventer ni mesure, ni écoute, ni crédit, ni instrument, ni section.

## Déroulement

1. Identifier le titre, l’artiste, l’album et la version. Distinguer la sortie originale du concert, du remix, du remaster et de la reprise.
2. Chercher tempo, tonalité, mesure, durée et crédits pour cette version. Privilégier les sources primaires. En cas de divergence, présenter les résultats côte à côte et examiner les possibilités de tempo doublé ou divisé par deux, ou de tonalités relatives.
3. Si le fichier peut être traité, utiliser par exemple Python et librosa pour estimer le tempo et la tonalité, mesurer la durée et l’énergie par segment. La corrélation des chromas aux profils de Krumhansl peut fournir des tonalités candidates. Noter la fréquence d’échantillonnage et la méthode. Tenir compte des modulations, des modes et de l’ambiguïté polyphonique. L’énergie RMS ne suffit pas à identifier une structure. Signaler tout écart avec les sources publiées.
4. Analyser les dimensions suivantes selon les preuves disponibles :
   - **Genre** : genres principal et secondaires, style de l’arrangement et marqueurs d’époque.
   - **Ambiance** : caractère émotionnel, atmosphère et évolution dans les sections confirmées.
   - **Instruments** : timbre, rôle, repères et effet émotionnel. Distinguer instrument acoustique, imitation et son synthétique indéterminé.
   - **Tempo et rythme** : BPM, métrique, groove et vitesse perçue. Le BPM ne suffit pas à établir la mesure. Repères descriptifs : lent 60–80, modéré 80–110, moyen 110–125, entraînant 125–140, rapide 140+.
   - **Tonalité et harmonie** : tonalités candidates, modes, modulations et particularités d’accords étayées. Le mode majeur ou mineur ne détermine pas à lui seul l’ambiance. Donner une progression complète uniquement si elle est étayée.
   - **Voix** : impression de tessiture, timbre, interprétation, harmonies, doublage, réverbération et délai. Ne pas déduire l’identité ou une catégorie vocale formelle du seul timbre.
   - **Arrangement et production** : sections observées, montée, point culminant, espace stéréo, compression et équilibre. Distinguer le rendu audible des équipements, plugins ou crédits non confirmés.

## Prompts pour une création originale

Décrire des traits concrets et réutilisables : genre, ambiance, tempo, tonalité si elle est étayée, instruments, voix, arrangement, production, refrain et progression émotionnelle. Séparer les choix nouveaux des faits sur la référence. Ne pas reprendre de mélodie reconnaissable, de paroles, de passage emblématique ou de voix d’un artiste. Exclure les noms d’artistes, de groupes et de titres des prompts de génération. Vérifier la documentation officielle avant d’affirmer une fonction ou une limite propre à un outil.

Fournir deux blocs de code en anglais, accompagnés d’une brève explication : une version Style à virgules visant 200 caractères, espaces et ponctuation compris, et une version complète. Si une structure de paroles est demandée, proposer des balises de section et des exemples originaux, sans citation des paroles de référence.

## Livrable

Présenter titre, artiste et version, puis deux ou trois phrases étayées. Couvrir genre et ambiance, instruments, BPM, mesure, tonalité, durée, voix, arrangement, production et prompts. Conclure par cinq à huit mots-clés Music DNA. Adapter la profondeur aux preuves. Depuis Studio, renvoyer uniquement les éléments nécessaires à la fusion, sans relancer Studio.

Pour une comparaison ou une fusion simple, relever un ou deux traits abstraits par titre, indiquer leur provenance et expliquer leur compatibilité. Pour les poids, l’attribution par dimension, la base de données ou l’itération, utiliser Music DNA Studio s’il est installé. Vérifier les sources, la version, les incertitudes, l’originalité et la longueur des prompts.
