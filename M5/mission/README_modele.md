# Rapport d'architecte · le run 7B sur 2 nœuds × 2 H100

> Modèle de rapport pour ta mission M5. Remplace chaque passage entre crochets, garde la structure.
> Les valeurs du dossier sont une reconstitution pédagogique : dis-le dans ton rapport.

## 1. La carte du run

[World size, ranks et local ranks par nœud, MASTER_ADDR, backend et transport NCCL, chaque fois avec la ligne lue]

## 2. Débit, MFU, scaling

| Mesure | Valeur | Calcul | Ligne d'artefact |
|---|---|---|---|
| Débit agrégé (tokens/s) | | | |
| Débit par GPU | | | |
| MFU | | | |
| Efficacité de scaling | | | |

Étiquette de chaque débit : [précision, framework, longueur de séquence]

## 3. Durée et coût

- Tokens restants et durée restante : [calcul, au débit sain et au débit actuel]
- Coût du run complet : [GPU-heures × prix, fourchette néo-cloud et hyperscaler, « mi-2026, à revérifier »]

## 4. Diagnostic

- L'anomalie : [ce qui cloche, quand ça commence]
- Les lignes qui le montrent : [citations exactes]
- L'hypothèse et sa vérification : [ce que tu ferais pour la confirmer]
- La contre-mesure : [et comment tu prouverais qu'elle marche]

## 5. Reprise

[Taille de l'état (16 octets par paramètre), fréquence de checkpoint, travail perdu à la préemption observée, et ta recommandation]

## 6. Limites

[Ce que ces artefacts ne permettent pas de conclure]
