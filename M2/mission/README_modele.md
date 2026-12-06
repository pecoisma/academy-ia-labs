# Rapport de preuve · une API LLM qui tient sous charge

> Modèle de README pour ta mission M2. Remplace chaque passage entre crochets, garde la structure.

## 1. Dimensionnement

- Modèle : [nom, précision] → poids = [paramètres × octets par paramètre]
- KV cache : [couches × dimension × 2 (K et V) × octets] ≈ [Mo par token]
- GPU : [modèle, VRAM] → [tokens en vol possibles], soit [requêtes simultanées de N tokens]

## 2. Mesures de charge

| Configuration | Débit (req/s) | p95 | Paliers k6 |
|---|---|---|---|
| Sans batching | | | |
| Avec batching | | | |

Réglages de batching : [paramètres, et pourquoi]

## 3. Autoscaling

- Métrique et cible : [nom, valeur, tirée du dimensionnement]
- Montée en charge : [1 → N réplicas], nouveau réplica prêt en [durée, chargement du modèle compris]

## 4. Monitoring

- Tableau de bord : [capture : VRAM, p95, RPS, réplicas]
- Alertes : [règles, seuils, et ce qu'on fait quand elles sonnent]

## 5. Limites et versions

- [Ce que tes mesures ne couvrent pas]
- Versions : [image, serveur, Kubernetes, date]
