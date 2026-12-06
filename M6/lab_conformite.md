# Lab · la case conformité de ton produit

**academy IA by café crème · M6 · AI Product Management** · *la preuve avant la promesse*

> **Leçon d'origine :** M6 · section « Legal & Ethics » · leçon `s3l7`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Dans ton deck, une slide dit si ton produit peut sortir. Ce lab la construit avec les repères du module, sans jouer à l'avocat : un PM sait classer, lister les questions et savoir quand appeler un juriste.

## Objectif

Classer ton produit dans la pyramide de l'AI Act, lister les obligations qui en découlent avec leur date d'application, passer la check-list RGPD et propriété intellectuelle, et rédiger la case conformité de ton deck, avertissement compris.

## Étapes

1. Décrire ton produit en trois lignes : qui l'utilise, quelles données y entrent, quelles décisions il influence
2. Le classer dans la pyramide (interdit, haut risque, transparence, minimal) en justifiant par le cas d'usage, pas par la technologie
3. Lister ses obligations et leur date d'application (pour la plupart des SaaS GenAI : la transparence de l'article 50), calendrier post-omnibus sourcé
4. Passer la check-list RGPD et IP : base légale, analyse d'impact si les critères se cumulent, sous-traitants et transferts hors UE, propriété des outputs selon les CGU datées
5. Rédiger la case conformité en cinq lignes au plus, avec l'avertissement « repère pédagogique, ni conseil juridique ni avis de conformité »

## La grille de classement

- **Interdit (article 5)** : notation sociale, manipulation, exploitation de vulnérabilités, reconnaissance des émotions au travail… Si ton produit en relève, il ne sort pas.
- **Haut risque (annexe III)** : emploi et RH, crédit, éducation, accès à des services essentiels… Obligations lourdes (gestion des risques, documentation, supervision humaine), application reportée au **02/12/2027** par l'omnibus.
- **Transparence (article 50)** : un humain échange avec ton IA, ou ton IA génère du contenu. Divulgation (article 50(1), en application depuis le 02/08/2026) et marquage des contenus générés (article 50(2), au 02/12/2026 pour les systèmes déjà sur le marché avant le 02/08/2026).
- **Minimal** : rien de ce qui précède.

On classe un **usage**, pas une technologie : le même modèle peut servir un chatbot (transparence) ou un tri de CV (haut risque).

## La check-list RGPD et propriété intellectuelle

1. Base légale : souvent l'intérêt légitime, à ses trois conditions cumulatives (intérêt licite, nécessité, pondération avec les attentes raisonnables des personnes).
2. Analyse d'impact (AIPD) : nécessaire dès que les critères se cumulent (données sensibles, grande échelle, personnes vulnérables, technologie innovante…). Un LLM en coche vite deux.
3. Sous-traitants : contrat de sous-traitance (article 28 du RGPD) avec le fournisseur du modèle, localisation de l'hébergement, transferts hors UE.
4. Données d'entraînement ou de fine-tuning : d'où viennent-elles, et l'opt-out des titulaires (exception TDM) est-il respecté ?
5. Propriété des outputs : ce que disent les CGU du fournisseur, à la date où tu les lis (« if any »).

## Le gabarit de la case conformité

```text
AI Act : [catégorie], [obligations], [dates d'application]
  (Règlement (UE) 2024/1689, modifié par le Règlement (UE) 2026/1744)
RGPD : [base légale] ; AIPD [oui ou non, pourquoi] ;
  [sous-traitants, localisation]
IP : [données d'entraînement] ; [outputs, CGU lues le JJ/MM/AAAA]
Pour notre juriste : [les questions ouvertes]
Repère pédagogique, ni conseil juridique ni avis de conformité.
```

## Livrable attendu

Ta case conformité : catégorie, obligations datées, points RGPD et IP, questions pour un juriste, avertissement

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
