# Lab · ta bibliothèque de prompts

**academy IA by café crème · M4 · LLM Engineering** · *la preuve avant la promesse*

> **Leçon d'origine :** M4 · section « Prompt Engineering Avancé » · leçon `s1l8`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Un bon prompt ne s'improvise pas : il se teste et se garde. Tu vas construire une petite bibliothèque de prompts pour l'assistant juridique, un patron par besoin, et vérifier de tes yeux quel levier change quoi.

## Objectif

Rédiger et comparer, sur une même question juridique, quatre patrons de prompt (zero-shot CoT, few-shot, system/user avec consigne de citation, sortie structurée en JSON Schema) et documenter l'effet de chacun sur la forme et sur l'ancrage de la réponse.

## Étapes

1. Écrire un prompt zero-shot CoT (« Let's think step by step ») et observer l'apparition d'un raisonnement
2. Écrire un prompt few-shot qui impose le format « réponse + article cité »
3. Poser un system prompt qui fixe le rôle juridique ET la consigne « si le contexte ne contient pas la réponse, dis-le »
4. Imposer une sortie structurée (JSON Schema : article, code, date) et distinguer Structured Outputs (schéma garanti) vs JSON mode
5. Conclure : lesquels changent la FORME de la réponse, et pourquoi aucun ne suffit à garantir l'EXACTITUDE (il manque le RAG)

## Livrable attendu

Ton compte-rendu : tes quatre patrons de prompt et, pour chacun, ce qu'il change (forme vs ancrage)

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
