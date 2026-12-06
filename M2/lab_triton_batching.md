# Lab · Triton + batching dynamique

**academy IA by café crème · M2 · MLOps & Deployment** · *la preuve avant la promesse*

> **Leçon d'origine :** M2 · section « Model Serving » · leçon `s3l4`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Le batching dynamique n'est pas une théorie : c'est une mesure. Tu vas servir un modèle avec Triton, envoyer des requêtes concurrentes sans batching puis avec, et lire l'écart de débit et de latence toi-même, la preuve avant la promesse.

## Objectif

Servir un modèle avec NVIDIA Triton, activer le dynamic batching dans la config, et comparer débit et latence sous charge concurrente, sans puis avec batching.

## Étapes

1. Préparer un model repository Triton (un modèle simple + son config.pbtxt)
2. Lancer Triton, envoyer des requêtes concurrentes SANS batching, noter débit et latence
3. Ajouter le bloc dynamic_batching { } avec preferred_batch_size et max_queue_delay
4. Relancer la même charge AVEC batching, noter le nouveau débit et la nouvelle latence
5. Calculer le gain de débit et l'effet sur la latence, et relier au réglage de max_queue_delay

## Livrable attendu

Ton compte-rendu : débit et latence sans/avec batching, le gain mesuré, et ton réglage de max_queue_delay

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
