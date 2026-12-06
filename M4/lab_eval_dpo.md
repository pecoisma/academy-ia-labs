# Lab · éval de groundedness + alignement DPO

**academy IA by café crème · M4 · LLM Engineering** · *la preuve avant la promesse*

> **Leçon d'origine :** M4 · section « Evaluation & Alignment » · leçon `s3l6`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

C'est ici que la démo devient preuve. Tu vas mesurer la groundedness de l'assistant avant et après RAG (le chiffre qui prouve la baisse d'hallucination), et goûter à l'alignement DPO sur quelques paires de préférences.

## Objectif

Mesurer la Faithfulness (RAGAS) des réponses de l'assistant avec et sans RAG pour chiffrer la réduction d'hallucination, et réaliser un petit run DPO (dataset prompt/chosen/rejected) pour aligner le ton, le tout sans figer un score comme vérité absolue.

## Étapes

1. Constituer un petit jeu de questions juridiques avec la réponse et l'article attendus
2. Mesurer la Faithfulness (RAGAS) SANS RAG (modèle seul), puis AVEC RAG (réponses ancrées + citées)
3. Consigner l'écart : c'est la preuve chiffrée de la baisse d'hallucination (avant/après RAG)
4. Monter un mini-dataset DPO (prompt / chosen / rejected) et lancer un run DPOTrainer sur le ton juridique
5. Nommer les limites : biais du LLM-juge, non-déterminisme, score jamais absolu, garder citation + vérification humaine

## Livrable attendu

Ton compte-rendu : la Faithfulness avant/après RAG (l'écart mesuré) et le bilan de ton run DPO

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
