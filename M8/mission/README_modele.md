# Dossier de preuve · Analyste Financier Auto

> Modèle pour ta mission M8. Note produite : « Repère pédagogique, ni conseil financier ni recommandation
> d'investissement », en première page.

## 1. L'équipe et son orchestration

[Collecteur → analyste → rédacteur ; le choix du framework justifié par la grille de la section 2 ; versions datées]

## 2. Les conditions d'arrêt, nommées

| Garde-fou | Valeur | Où dans le code | Pourquoi cette valeur |
|---|---|---|---|
| recursion_limit (racine de la config) | | | |
| Timeout du run | | | |
| Budget de tokens par run | | | |
| Détection de répétition | | | |

## 3. La trace de preuve

[Capture Langfuse ou LangSmith d'un run complet : coût par run et par étape, tokens, itérations ; le run se termine
SOUS le plafond ; l'approbation humaine est visible ; l'envoi est un mock]

## 4. La grille sécurité

[grille_securite.md remplie]

## 5. Le post-mortem : que coûterait ta nuit sans garde-fous ?

[La formule de la boucle folle appliquée à ton agent : tokens par itération mesurés dans ta trace, durée de cycle,
tier et prix de la grille M6 datés, hypothèses affichées]

## 6. Les 7 métriques de production

[Coût par run, tokens par run, itérations par run, succès par éval définie, latence, taux d'interruption humaine,
erreurs d'outils]
