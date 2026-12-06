# Dossier de preuve · Assistant Juridique

> Modèle de README pour ta mission M4. Remplace chaque passage entre crochets, garde la structure.
> Repère pédagogique : cet assistant ne remplace pas un avocat.

## 1. Le montage

- Fine-tuning : [modèle, QLoRA (r, alpha, taux d'apprentissage), données de ton/format, VRAM mesurée]
- RAG : [source Légifrance (PISTE ou open data LEGI/JORF), date de version des textes, chunking, embeddings, index]
- Pourquoi deux leviers : [le ton par le fine-tuning, les articles par le RAG]

## 2. La preuve chiffrée

| Configuration | Faithfulness (RAGAS) | Bon article cité |
|---|---|---|
| Fine-tuné seul | | |
| Fine-tuné + RAG | | |

Protocole : [jeu de questions jamais vues, juge, nombre de passes, écart entre passes, vérification à la main]

## 3. Les limites, assumées

- [Ce qui reste faux, combien, de quel type]
- [Garde-fous : citation affichée, disclaimer, vérification avant usage]

## 4. Licences et versions

[Modèle (Apache 2.0), données (Licence Ouverte), bibliothèques et versions, date]
