# Lab · calcul de coût

**academy IA by café crème · M3 · FinOps GPU** · *la preuve avant la promesse*

> **Leçon d'origine :** M3 · section « Stratégies de pricing » · leçon `s1l6`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : guidé**, chaque étape est décrite : tu suis, tu observes, tu comprends.

## Contexte

Un modèle de prix ne se choisit pas au feeling : il se chiffre. Tu vas calculer, pour une même charge GPU, le coût mensuel en On-Demand, en Committed et en Spot, et voir de tes yeux l'écart que représente le bon choix.

## Objectif

Estimer et comparer le coût mensuel d'une charge GPU sous les trois modèles de prix (On-Demand, Reserved/Committed, Spot), à partir d'un prix horaire et des ordres de grandeur de rabais, puis recommander le modèle adapté à la nature de la charge.

## Étapes

1. Choisir une charge et un GPU, relever son prix On-Demand horaire (fourchette mi-2026) et poser la base ~720 h/mois
2. Calculer le coût mensuel On-Demand de référence (prix horaire × ~720 h)
3. Appliquer un rabais Committed réaliste (~40 % sur 1 an, jusqu'à ~70 % sur 3 ans) et recalculer
4. Appliquer un rabais Spot réaliste (~70 % sur GPU courant ; seulement ~30 à 60 % sur H100/H200/B200) et recalculer
5. Conclure : quel modèle pour cette charge, et quel montant économisé par rapport à l'On-Demand

## Livrable attendu

Ton compte-rendu : le coût mensuel sous les 3 modèles, et le modèle recommandé pour ta charge (avec l'économie estimée vs On-Demand)

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
