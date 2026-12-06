# Dossier d'architecture · API LLM souveraine

> Repère pédagogique pour situer les contraintes de souveraineté à la date indiquée, ni conseil juridique ni avis
> de conformité : validation par un juriste et vérification des sources officielles (cyber.gouv.fr, EUR-Lex, CNIL)
> le jour J.

État des lieux au [JJ/MM/AAAA] · catalogue SecNumCloud consulté le [JJ/MM/AAAA]

## 1. Le schéma cible

[Hébergeur qualifié (offre exacte, dates de visa), modèle open-weights nommé, flux réseau dessinés, aucun egress externe]

## 2. Le mapping des exigences

[mapping_19.csv, une ligne par exigence, réponse d'architecture en face]

## 3. Le durcissement

[Les manifestes appliqués (manifests/), le CNI qui implémente les NetworkPolicy, les vérifications faites
(kubectl auth can-i, egress externe bloqué, lecture d'un Secret retrouvée dans le journal d'audit)]

## 4. L'analyse d'attestation

[Les pièces annotées (attestation/), les trois réponses écrites, la règle de décision côté client]

## 5. Ce qu'on perd, ce qu'on gagne

[L'arbitrage documenté : frontier et confidential GPU managé contre maîtrise du droit, des journaux et de la localisation]

## 6. La veille

| Statut | Source officielle | État à la date de vérification | Ce qui changerait s'il basculait |
|---|---|---|---|
| DPF | | | |
| FISA 702 | | | |
| EUCS et CADA | | | |
| Catalogue SecNumCloud | | | |
| Matrice Secure AI NVIDIA | | | |
