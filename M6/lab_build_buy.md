# Lab · build ou buy, chiffré

**academy IA by café crème · M6 · AI Product Management** · *la preuve avant la promesse*

> **Leçon d'origine :** M6 · section « Build vs Buy » · leçon `s2l6`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : autonome**, seuls le résultat attendu et les contraintes sont fixés : comme en mission réelle.

## Contexte

Ton produit grandit, ton fournisseur bouge ses prix, et ton CTO propose d'auto-héberger un modèle open-weights. Avant de trancher, on chiffre, et on écrit à partir de quel seuil on changerait d'avis.

## Objectif

Décider entre API fermée, open-weights auto-hébergé et fine-tune pour ton produit : volume de bascule calculé, six critères notés, scénario de migration forcée, recommandation argumentée en une page.

## Étapes

1. Le volume mensuel de tokens de ton produit et son évolution sur trois ans, hypothèse écrite
2. Le coût du million de tokens auto-hébergé à 20 %, 50 % et 80 % d'utilisation du GPU, face à ton coût blendé à l'API
3. Les six critères de la grille notés pour les trois voies, une phrase de justification chacun
4. Le scénario de migration forcée : ton modèle est déprécié avec trois mois de préavis, ce que ça coûte et comment ton architecture l'absorbe
5. Ta recommandation en une page, avec le seuil (volume ou date) qui te ferait changer d'avis

## Si tu n'as pas encore ton produit

Prends l'assistant du lab de la section 1, avec 2 000 utilisateurs payants : ~880 appels par utilisateur et par mois, ~3 900 tokens par appel (entrée et sortie), soit environ **6,9 milliards de tokens par mois** au lancement. Fixe toi-même sa croissance sur trois ans, et écris pourquoi.

## Les repères de calcul

- Coût du million de tokens auto-hébergé = prix du GPU à l'heure ÷ (débit réel en tokens/s × 3 600 ÷ 10⁶), la formule de la Simulation 2. Repère : un H100 loué 3 $/h qui sert 1 000 tokens/s en soutenu.
- Le débit dépend du modèle, de la précision et du framework : un débit sans étiquette ne vaut rien (écho M5).
- Le self-host ne coûte pas que le GPU : astreinte, mises à jour, supervision, sécurité. Chiffre-les, même grossièrement.
- Un modèle open-weights n'entre dans le calcul qu'après avoir passé **ton** évaluation de qualité.

## La grille des six critères

| Critère | API fermée | Open-weights auto-hébergé | Fine-tune |
|---|---|---|---|
| Structure de coût | | | |
| Qualité frontier | | | |
| Données sensibles | | | |
| Latence et contrôle | | | |
| Différenciation | | | |
| Dépendance | | | |

Note chaque case de 1 à 3, avec une phrase de justification. Une voie « hybride » (frontier à l'API pour les cas durs, open-weights pour le volume) est une réponse légitime, si les chiffres la portent.

## Livrable attendu

Ta note de décision : volume de bascule, grille des six critères, scénario de migration, recommandation

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
