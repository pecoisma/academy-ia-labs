# Lab · Prometheus/Grafana + alertes

**academy IA by café crème · M2 · MLOps & Deployment** · *la preuve avant la promesse*

> **Leçon d'origine :** M2 · section « Monitoring & Logs » · leçon `s4l4`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Un service sans monitoring est aveugle. Tu vas brancher Prometheus sur un service GPU, visualiser les métriques dans Grafana, et écrire la règle d'alerte qui aurait sauvé la démo de Karim.

## Objectif

Exposer les métriques d'un service GPU (DCGM exporter + métriques applicatives), les scraper avec Prometheus, les visualiser dans Grafana, et déclencher une alerte sur un seuil.

## Étapes

1. Déployer le DCGM exporter (métriques GPU sur le port 9400) et vérifier l'endpoint /metrics
2. Configurer Prometheus pour scraper le service et le DCGM exporter
3. Construire un dashboard Grafana : VRAM utilisée, latence p99, RPS
4. Écrire une règle d'alerte PromQL (ex. VRAM > 90 % pendant 5 min, ou p99 > seuil)
5. Provoquer la condition (charge) et vérifier que l'alerte se déclenche

## Livrable attendu

Ton compte-rendu : ton dashboard (capture), ta règle PromQL, et la preuve que l'alerte s'est déclenchée

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
