"""academy IA by café crème · M4 · kit de mission · indexer un corpus Légifrance.

Corpus : les bases LEGI/JORF en open data (data.gouv.fr, Licence Ouverte) ou l'API Légifrance sur PISTE
(compte gratuit, jeton OAuth 2.0). Aucun endpoint n'est inventé ici : branche ta source réelle au TODO 1.
"""
import json

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

MODELE_EMBEDDINGS = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'
TAILLE, RECOUVREMENT = 800, 100            # en caractères : à ajuster, et à justifier


def charger_articles():
    """TODO 1 : renvoyer une liste de {'code', 'article', 'texte', 'version', 'url'} depuis ta source.
    La date de version sert à dire, plus tard, si un article a changé depuis l'indexation."""
    raise NotImplementedError


def decouper(texte):
    morceaux, i = [], 0
    while i < len(texte):
        morceaux.append(texte[i:i + TAILLE])
        i += TAILLE - RECOUVREMENT
    return morceaux


if __name__ == '__main__':
    articles = charger_articles()
    chunks, meta = [], []
    for a in articles:
        for m in decouper(a['texte']):
            chunks.append(m)
            meta.append({k: a[k] for k in ('code', 'article', 'version', 'url')} | {'texte': m})
    modele = SentenceTransformer(MODELE_EMBEDDINGS)
    vecteurs = modele.encode(chunks, normalize_embeddings=True, show_progress_bar=True)
    index = faiss.IndexFlatIP(vecteurs.shape[1])      # produit scalaire sur vecteurs normalisés = cosinus
    index.add(np.asarray(vecteurs, dtype='float32'))
    faiss.write_index(index, 'index.faiss')
    with open('meta.jsonl', 'w', encoding='utf-8') as f:
        for x in meta:
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
    print(len(chunks), 'chunks indexés')
