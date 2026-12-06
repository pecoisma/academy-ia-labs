# Lab archi · concevoir l'API LLM souveraine (sur papier)

**academy IA by café crème · M7 · Sovereign Cloud** · *la preuve avant la promesse*

> **Leçon d'origine :** M7 · section « Architecture Souveraine » · leçon `s1l5`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Le premier livrable du capstone se conçoit sur papier : une architecture d'API LLM souveraine, défendable devant le juridique ET devant l'ANSSI. Pas de déploiement réel qualifié ici (évidemment) : un dossier d'architecture, le même exercice que celui d'un architecte en avant-vente. Repères au 10/07/2026 : vérifie-les le jour où tu t'en sers.

## Objectif

Produire le schéma cible : une offre QUALIFIÉE choisie au catalogue officiel daté (pas une offre « en cours »), un modèle open-weights assumé, et le mapping des exigences 19.2/19.6 vers des réponses d'architecture concrètes.

## Étapes

1. Ouvrir le catalogue officiel des visas sur cyber.gouv.fr, noter sa date de mise à jour, et présélectionner 2 offres IaaS/PaaS QUALIFIÉES (offre nommée + dates de début/fin de visa, attention : au catalogue du 07/07/2026, OVH Hosted Private Cloud expirait le 29/12/2026 et Outscale IaaS le 30/11/2026, vérifie leur renouvellement)
2. Vérifier que ton choix n'est PAS dans la liste « en cours de qualification » (Bleu, NumSpot, Scaleway, OVH SNC Cloud Platform… un jalon J0/J1 n'est pas une qualification)
3. Choisir le modèle open-weights et documenter le troc : écart de qualité vs frontier (renvoi M6), dimensionnement GPU (renvoi M2/M5), coûts (renvoi M3/M6)
4. Mapper chaque exigence sur une réponse d'architecture : 19.2 (stockage, traitement, admin DEPUIS l'UE), 19.6.b (capital de l'opérateur), 19.6.c (aucun tiers hors UE ne PEUT accéder, y compris aux journaux), 19.6.d (autonomie d'exploitation)
5. Poser le flux réseau en une phrase par flèche : les pods applicatifs ne parlent qu'à l'endpoint LLM interne, aucun egress externe (tu l'implémenteras en Section 3)

## Livrable attendu

Ton dossier : l'offre choisie (nom exact + dates de visa + date du catalogue), le modèle retenu, et les 3 exigences 19.x les plus structurantes pour ton design

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
