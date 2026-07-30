# LAB (guidé) — dimensionner un 3D à la Megatron

**academy IA by café crème · M5 — Advanced Training** · *la preuve avant la promesse*

> **Leçon d'origine :** M5 · section « Model Parallelism » · leçon `s2l7`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.

## Contexte

Personne ne te prête trois mille GPU : ce lab est un exercice d'architecte sur le papier, avec les formules sourcées du cours. Tu dimensionnes le parallélisme 3D d'un run >100B sur un cluster de serveurs 8× H100, et tu justifies chaque choix par l'interconnect et par la bulle.

## Objectif

Produire un plan de parallélisation 3D complet : taille TP justifiée par le nœud, nombre d'étages PP, nombre de micro-batches m calculé pour écraser la bulle (p−1)/m, data parallelism par-dessus — avec les statuts d'outillage mi-2026 correctement cités.

## Étapes

1. Poser la règle de placement sourcée : TP dans le serveur (NVLink ~900 Go/s, NVSwitch any-to-any), PP entre serveurs (IB NDR 400 Gb/s ≈ 50 Go/s par port, conversion ÷ 8 — écart ~18× par lien)
2. Fixer TP = 8 (la taille du nœud) et écrire en une phrase pourquoi TP = 16 sur deux serveurs serait un contresens (all-reduce à chaque couche sur le lien lent)
3. Calculer la bulle (p−1)/m pour p = 8 avec m = 8, 32, 64 (→ ~87,5 %, ~21,9 %, ~10,9 %) et en déduire la règle m ≫ p
4. Ajouter le data parallelism par-dessus la maille TP×PP et noter la référence d'échelle publiée : 1 000 Md params, 3 072 A100, 502 petaFLOP/s, ~52 % du pic par GPU (et Megatron 2019 : 8,3B sur 512 GPU, 76 % de scaling efficiency)
5. Citer les statuts d'outillage mi-2026 : Megatron-LM (Megatron Core 0.15.0) = référence industrielle ; PyTorch natif : TP « experimental », pipelining « alpha » — concepts par les papiers, pratique par Megatron/NeMo

## Livrable attendu

Ton plan 3D : tailles TP/PP/DP choisies, bulle calculée pour chaque m, et ta justification intra/inter-nœud

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo — un lab qui ne se termine pas est un défaut, pas une fatalité.*
