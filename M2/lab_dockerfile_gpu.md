# Lab · Dockerfile GPU + nvidia-smi

**academy IA by café crème · M2 · MLOps & Deployment** · *la preuve avant la promesse*

> **Leçon d'origine :** M2 · section « Containerisation GPU » · leçon `s1l5`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : guidé**, chaque étape est décrite : tu suis, tu observes, tu comprends.

## Contexte

Le test canonique d'une image GPU tient en une commande : lancer nvidia-smi dans le conteneur doit lister le GPU, la version du driver et celle de CUDA. Si ça s'affiche, le GPU est bien exposé ; sinon, tu débogues avant d'aller plus loin. Tu vas le faire toi-même.

## Objectif

Écrire un Dockerfile GPU minimal, construire l'image, et prouver que le GPU est visible depuis le conteneur avec nvidia-smi, le réflexe qui aurait épargné à Karim sa démo.

## Étapes

1. Vérifier que le NVIDIA Container Toolkit est installé (runtime nvidia disponible pour Docker)
2. Lancer le test express : docker run --rm --gpus all nvidia/cuda:13.0-runtime-ubuntu24.04 nvidia-smi
3. Écrire un Dockerfile qui part de nvidia/cuda runtime et installe torch
4. Construire l'image (docker build) et la lancer avec --gpus all
5. Depuis le conteneur, vérifier torch.cuda.is_available() == True et noter la version du driver vue

## Livrable attendu

Ton compte-rendu : la sortie de nvidia-smi dans le conteneur (GPU + driver + CUDA), et torch.cuda.is_available()

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
