# Lab · une passe I2V + critique d'artefacts

**academy IA by café crème · M10 · Generative Media Pipelines** · *la preuve avant la promesse*

> **Leçon d'origine :** M10 · section « Production Vidéo IA » · leçon `s2l7`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Cadre du lab : tu travailles sur TES propres visuels (keyframes produites en S1) ou des images libres de droits ; aucune personne réelle non consentante, aucun visage/voix sans autorisation. Le lab illustre l'I2V et la critique, l'open (SVD) tourne sur GPU (Colab, ou local) ; les modèles hosted (Runway/Veo/Sora/Kling) s'appellent en API avec ta propre clé et un plafond de dépense configuré. Bannière obligatoire en tête de ton notebook : « médias de démo, droits vérifiés, mention IA ».

## Objectif

Animer une keyframe validée en image-to-video (SVD en local pour comprendre le régime muet/court ; ou un hosted pour la qualité), produire 2-3 plans COURTS d'un même personnage avec référence réutilisée, puis mener la critique d'artefacts et documenter chaque finding (artefact → décision). Versions datées au 10/07/2026 : SVD-XT (25 img, 576×1024, muet, [OPEN]) ; hosted courants Runway Gen-4.5 / Sora 2 / Veo 3.1 / Kling 2.6 (accès à revérifier).

## Étapes

1. AVANT tout : bannière droits/mention IA, keyframes cohérentes en entrée (identité + style verrouillés en S1), seeds notés, plafond de dépense configuré si API hosted, et noter les versions/générations du jour
2. Passe I2V : animer chaque keyframe en plans COURTS (~2-4 s) ; réutiliser la MÊME image de référence de personnage sur tous les plans ; si présentateur parlant, séparer voix (consentie) et lip-sync (LatentSync/HeyGen) ou modèle audio-vidéo natif
3. Critique d'artefacts : lecture frame par frame des visages/mains/texte/transitions ; tests de cohérence inter-plans, temporel (flicker/drift/morphing), physique, audio-vidéo, NOMMER chaque artefact détecté
4. Décision par plan : garder / re-générer (nouveau seed, meilleure keyframe) / re-cadrer / raccourcir ; consigner le finding (artefact → décision) dans la note de critique
5. Cohérence de série : vérifier côte à côte que le personnage/décor est le MÊME de plan en plan ; sinon, corriger en amont (référence, seed) plutôt que d'accepter la dérive

## Livrable attendu

Tes artefacts : 2-3 plans courts cohérents d'un même personnage + la NOTE DE CRITIQUE (artefacts détectés → décisions), la matière brute du dossier de pipeline de ton capstone

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
