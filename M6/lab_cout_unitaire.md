# Lab · ton coût unitaire, de l'appel à la marge

**academy IA by café crème · M6 · AI Product Management** · *la preuve avant la promesse*

> **Leçon d'origine :** M6 · section « AI Economics » · leçon `s1l8`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Sofia a retourné sa marge en une itération. À toi de construire la feuille qui le prouve, celle que ton contrôleur de gestion relira : chaque hypothèse dans sa cellule, chaque coût calculé, rien de recopié.

## Objectif

Construire, dans un tableur, le coût par appel, le COGS IA par utilisateur et par mois et la marge brute d'un assistant B2B, avant puis après trois leviers (routing, cache, batch), avec la sensibilité prix API ±50 %.

## Étapes

1. Poser les hypothèses dans des cellules nommées : tokens par appel, appels par mois, prix par tier (fourchettes datées mi-2026), prix de l'abonnement
2. Calculer le coût par appel et le COGS IA par utilisateur et par mois sur le profil « avant » (tout en frontier, sans cache), formules visibles
3. Appliquer les leviers un par un (routing, puis cache, puis batch) et noter le gain de chacun sur le coût par appel
4. Ajouter la ligne de sensibilité : prix API −50 % et +50 %, et relire la marge brute dans les deux cas
5. Conclure en deux phrases : le levier qui pèse le plus sur ce profil, et le prix d'abonnement minimal pour 60 % de marge brute IA

## Les données du lab

### Le profil de ton assistant

Valeurs d'exercice. Les prix sont des fourchettes constatées mi-2026 : à revérifier sur la page de pricing du jour avant toute décision réelle.

```text
Assistant de support client B2B
profil mesuré sur 30 jours

Entrée par appel : 3 500 tokens
  dont 2 000 répétés à chaque appel
  (system prompt, doc produit)
Sortie par appel : 400 tokens
Appels : 40 par jour ouvré × 22
  = 880 par mois
Abonnement : 25 $ par utilisateur
  et par mois

Prix, par million de tokens
(entrée / sortie)
  frontier : ~10 $ / ~50 $
  milieu : ~2 $ / ~10 $

Leviers disponibles
  routing : 85 % des requêtes
    sont simples (tier milieu),
    15 % dures (frontier)
  cache : les 2 000 tokens répétés
    sont lus à ~×0,1 (surcoût
    de la 1re écriture négligé)
  batch : 30 % des appels sont
    différables, −50 %
```

## Le modèle de tableur

Le fichier [modele_cout_unitaire.xlsx](modele_cout_unitaire.xlsx) contient deux onglets : **Hypothèses** (une cellule nommée par donnée, à remplir depuis le profil ci-dessus) et **Calculs** (les lignes à construire, formules vides). Il s'ouvre dans Excel, LibreOffice ou Google Sheets (Fichier → Importer).

## Les repères de calcul

- Coût par appel = (tokens d'entrée × prix d'entrée + tokens de sortie × prix de sortie) ÷ 10⁶, les prix étant affichés par million de tokens.
- Cache : les tokens répétés sont facturés à ~×0,1, donc entrée effective = tokens non répétés + 0,1 × tokens répétés.
- Routing : coût blendé = part milieu × coût d'un appel milieu + part frontier × coût d'un appel frontier.
- Batch : sur la part différable, le coût est divisé par deux.
- COGS IA par utilisateur et par mois = coût par appel × appels par mois ; marge brute IA = (prix − COGS) ÷ prix.
- Prix minimal pour une marge cible = COGS ÷ (1 − marge cible).

## Pour vérifier ton tableur

Sur le profil « avant » (tout en frontier, sans cache ni batch), tu dois trouver **0,055 $ par appel**, **48,40 $ de COGS IA** par utilisateur et par mois, et une marge brute IA d'environ **−94 %**. Si ce n'est pas le cas, vérifie l'ordre de grandeur : les prix sont par million de tokens. Les résultats après leviers, eux, sont à toi.

## Livrable attendu

Ton tableur : coût par appel avant et après chaque levier, COGS par utilisateur, marge brute, sensibilité ±50 %

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
