# Lab · Déploiement + autoscaling

**academy IA by café crème · M2 · MLOps & Deployment** · *la preuve avant la promesse*

> **Leçon d'origine :** M2 · section « Orchestration Kubernetes » · leçon `s2l4`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : guidé**, chaque étape est décrite : tu suis, tu observes, tu comprends.

## Contexte

Un modèle en production n'est pas un conteneur qu'on lance à la main : c'est un Deployment Kubernetes qui réclame un GPU, exposé par un Service, et qui scale sous la charge. Tu vas déployer, puis regarder l'autoscaling réagir à une montée de trafic.

## Objectif

Déployer un service GPU sur Kubernetes (Deployment réclamant nvidia.com/gpu + Service), configurer un HPA, et observer le nombre de réplicas monter sous la charge.

## Étapes

1. Écrire le Deployment : image GPU, resources.limits nvidia.com/gpu: 1, readiness probe
2. Exposer avec un Service, vérifier que le pod passe en Running (pas Pending)
3. Configurer un HPA (autoscaling/v2) sur une métrique de charge
4. Générer du trafic et observer kubectl get hpa / get pods : les réplicas augmentent
5. Noter le délai entre la montée de charge et l'arrivée d'un nouveau pod prêt (le coût du scale-up)

## Livrable attendu

Ton compte-rendu : réplicas avant/après la charge, et le délai de scale-up observé

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
