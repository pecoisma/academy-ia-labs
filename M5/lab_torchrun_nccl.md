# Cluster lab · lire une sortie torchrun/NCCL

**academy IA by café crème · M5 · Advanced Training** · *la preuve avant la promesse*

> **Leçon d'origine :** M5 · section « Distributed Strategies » · leçon `s1l7`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : guidé**, chaque étape est décrite : tu suis, tu observes, tu comprends.

## Contexte

Tu n'as AUCUN cluster à louer : ce lab est guidé. Tu reçois, ci-dessous, les sorties pré-enregistrées de deux lancements torchrun 2 nœuds × 2 GPU : le run de référence du lundi et sa relance du mardi, nettement plus lente (reconstitution pédagogique : formats vérifiés sur la doc primaire PyTorch/NVIDIA et dans le code source de NCCL, hostnames et valeurs synthétiques). Tu apprends à les lire comme un HPC Architect, car savoir lire un run précède savoir le lancer.

## Objectif

Cartographier un job distribué à partir de sa seule console : retrouver la topologie (world size, ranks, nœuds), vérifier les variables posées par torchrun, identifier le transport réseau dans les lignes NCCL, et diagnostiquer un fallback qui effondrerait le débit.

## Étapes

1. Relire la commande de lancement : torchrun --nnodes=2 --nproc-per-node=2 --rdzv-backend=c10d --rdzv-endpoint=$HOST_NODE_ADDR train.py → en déduire WORLD_SIZE=4
2. Vérifier les variables posées par torchrun dans l'en-tête de chaque worker : RANK 0 à 3, LOCAL_RANK 0 à 1, MASTER_ADDR/MASTER_PORT (le FQDN du nœud qui porte le rank 0)
3. Lire les lignes NCCL INFO (NCCL_DEBUG=INFO ; format hostname:pid:tid [cudaDev] NCCL INFO message) et repérer le réseau initialisé (« Initialized NET plugin IB », « Using network IB »)
4. Dans le run du mardi, repérer la ligne anormale « via NET/Socket » (repli sur TCP) et la ligne qui l'explique (NCCL_IB_DISABLE posé par la nouvelle image), puis expliquer pourquoi ce repli condamne le débit inter-nœuds
5. Proposer la contre-mesure : retirer NCCL_IB_DISABLE de l'image, vérifier NCCL_IB_HCA / NCCL_SOCKET_IFNAME, puis mesurer le fabric avec nccl-tests (exemple officiel : all_reduce_perf -b 8 -e 128M -f 2 -g 8, à adapter à ton nombre de GPU ; lire algbw et busbw)

## Les deux sorties à lire

### Run A · lundi, le run de référence

La même commande est lancée sur les deux nœuds, journal NCCL en mode INFO. Extrait des deux consoles : seules les lignes utiles au lab sont gardées. Les lignes [train.py] sont imprimées par le script d'entraînement, les autres par NCCL (format vérifié dans la doc NVIDIA et le code source de NCCL). Hostnames, PID et débits sont synthétiques : ils ne mesurent aucun cluster réel.

```text
$ export HOST_NODE_ADDR=node-01.cluster.example:29400
$ NCCL_DEBUG=INFO torchrun --nnodes=2 --nproc-per-node=2 \
    --rdzv-backend=c10d --rdzv-endpoint=$HOST_NODE_ADDR train.py

# ---- console de node-01 ----
[train.py] RANK=0 LOCAL_RANK=0 WORLD_SIZE=4 MASTER_ADDR=node-01.cluster.example MASTER_PORT=41873
[train.py] RANK=1 LOCAL_RANK=1 WORLD_SIZE=4 MASTER_ADDR=node-01.cluster.example MASTER_PORT=41873
node-01:51207:51207 [0] NCCL INFO NCCL version 2.30.3+cuda13.0
node-01:51207:51207 [0] NCCL INFO Initialized NET plugin IB
node-01:51208:51208 [1] NCCL INFO NCCL version 2.30.3+cuda13.0
node-01:51208:51208 [1] NCCL INFO Initialized NET plugin IB
node-01:51207:51207 [0] NCCL INFO Using network IB
node-01:51208:51208 [1] NCCL INFO Using network IB
node-01:51208:51245 [1] NCCL INFO Channel 00/0 : 1[1] -> 2[0] [send] via NET/IB/0/GDRDMA
[train.py] step 200 | 38100 tokens/s (agrégé, 4 GPU)

# ---- console de node-02 ----
[train.py] RANK=2 LOCAL_RANK=0 WORLD_SIZE=4 MASTER_ADDR=node-01.cluster.example MASTER_PORT=41873
[train.py] RANK=3 LOCAL_RANK=1 WORLD_SIZE=4 MASTER_ADDR=node-01.cluster.example MASTER_PORT=41873
node-02:33410:33410 [0] NCCL INFO NCCL version 2.30.3+cuda13.0
node-02:33410:33410 [0] NCCL INFO Initialized NET plugin IB
node-02:33411:33411 [1] NCCL INFO NCCL version 2.30.3+cuda13.0
node-02:33411:33411 [1] NCCL INFO Initialized NET plugin IB
node-02:33410:33410 [0] NCCL INFO Using network IB
node-02:33411:33411 [1] NCCL INFO Using network IB
node-02:33411:33453 [1] NCCL INFO Channel 00/0 : 3[1] -> 0[0] [send] via NET/IB/0/GDRDMA
```

### Run B · mardi, même code, nouvelle image conteneur

Rien n'a changé dans train.py ni dans la commande : seule l'image conteneur a été mise à jour lundi soir. Extrait de la console de node-01 ; node-02 affiche les mêmes lignes réseau pour les ranks 2 et 3.

```text
$ NCCL_DEBUG=INFO torchrun --nnodes=2 --nproc-per-node=2 \
    --rdzv-backend=c10d --rdzv-endpoint=$HOST_NODE_ADDR train.py

# ---- console de node-01 ----
[train.py] RANK=0 LOCAL_RANK=0 WORLD_SIZE=4 MASTER_ADDR=node-01.cluster.example MASTER_PORT=38211
[train.py] RANK=1 LOCAL_RANK=1 WORLD_SIZE=4 MASTER_ADDR=node-01.cluster.example MASTER_PORT=38211
node-01:60114:60114 [0] NCCL INFO NCCL version 2.30.3+cuda13.0
node-01:60114:60114 [0] NCCL INFO NCCL_IB_DISABLE set by environment to 1.
node-01:60114:60114 [0] NCCL INFO Initialized NET plugin Socket
node-01:60115:60115 [1] NCCL INFO NCCL version 2.30.3+cuda13.0
node-01:60115:60115 [1] NCCL INFO NCCL_IB_DISABLE set by environment to 1.
node-01:60115:60115 [1] NCCL INFO Initialized NET plugin Socket
node-01:60114:60114 [0] NCCL INFO Using network Socket
node-01:60115:60115 [1] NCCL INFO Using network Socket
node-01:60115:60151 [1] NCCL INFO Channel 00/0 : 1[1] -> 2[0] [send] via NET/Socket/0
[train.py] step 200 | 11900 tokens/s (agrégé, 4 GPU)
```

## Livrable attendu

Ta lecture des deux runs : topologie (world size, mapping ranks/nœuds), transport détecté dans chaque run, ligne fautive citée et ton diagnostic chiffré (débit du mardi contre celui du lundi)

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
