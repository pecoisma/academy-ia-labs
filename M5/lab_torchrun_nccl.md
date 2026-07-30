# CLUSTER LAB (guidé) — lire une sortie torchrun/NCCL

**academy IA by café crème · M5 — Advanced Training** · *la preuve avant la promesse*

> **Leçon d'origine :** M5 · section « Distributed Strategies » · leçon `s1l7`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.

## Contexte

Tu n'as AUCUN cluster à louer : ce lab est guidé. Tu reçois la sortie pré-enregistrée d'un lancement torchrun 2 nœuds × 2 GPU (reconstitution pédagogique : formats vérifiés sur la doc primaire PyTorch/NVIDIA, hostnames et valeurs synthétiques) et tu apprends à la lire comme un HPC Architect — car savoir lire un run précède savoir le lancer.

## Objectif

Cartographier un job distribué à partir de sa seule console : retrouver la topologie (world size, ranks, nœuds), vérifier les variables posées par torchrun, identifier le transport réseau dans les lignes NCCL, et diagnostiquer un fallback qui effondrerait le débit.

## Étapes

1. Relire la commande de lancement : torchrun --nnodes=2 --nproc-per-node=2 --rdzv-backend=c10d --rdzv-endpoint=$HOST_NODE_ADDR train.py → en déduire WORLD_SIZE=4
2. Vérifier les variables posées par torchrun dans l'en-tête de chaque worker : RANK 0–3, LOCAL_RANK 0–1, MASTER_ADDR/MASTER_PORT (le FQDN du nœud qui porte le rank 0)
3. Lire les lignes NCCL INFO (NCCL_DEBUG=INFO ; format hostname:pid:tid [cudaDev] NCCL INFO message) et repérer le réseau initialisé (« Initialized NET plugin IB », « Using network IB »)
4. Repérer la ligne anormale « via NET/Socket » (fallback TCP — ex. NCCL_IB_DISABLE=1 posé par erreur) et expliquer pourquoi elle condamne le débit inter-nœuds
5. Proposer la contre-mesure : vérifier NCCL_SOCKET_IFNAME / NCCL_IB_HCA, puis mesurer le fabric avec nccl-tests (all_reduce_perf -b 8 -e 128M -f 2 -g 8 ; lire algbw et busbw)

## Livrable attendu

Ta lecture du run : topologie (world size, mapping ranks/nœuds), transport détecté, ligne fautive citée et ton diagnostic

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo — un lab qui ne se termine pas est un défaut, pas une fatalité.*
