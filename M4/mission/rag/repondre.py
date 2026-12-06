"""academy IA by café crème · M4 · kit de mission · répondre en citant l'article récupéré.

Chaque réponse s'appuie sur des passages réellement récupérés, affiche l'article source, et dit « je ne sais pas »
quand rien de pertinent n'est récupéré. Le modèle génératif est ton Mistral fine-tuné (adaptateurs chargés).
"""
import json

import faiss
from sentence_transformers import SentenceTransformer

SEUIL = 0.45                                 # TODO : en dessous, on ne répond pas (à calibrer sur ton jeu d'éval)
AVERTISSEMENT = "Cet assistant ne remplace pas un avocat : vérifie l'article avant de t'en servir."

index = faiss.read_index('index.faiss')
meta = [json.loads(l) for l in open('meta.jsonl', encoding='utf-8')]
encodeur = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')


def recuperer(question, k=4):
    q = encodeur.encode([question], normalize_embeddings=True)
    scores, ids = index.search(q, k)
    return [(float(s), meta[i]) for s, i in zip(scores[0], ids[0]) if i >= 0]


def construire_prompt(question, passages):
    """TODO : la consigne qui oblige à répondre depuis les passages fournis, à citer l'article, et à dire
    « je ne sais pas » si les passages ne contiennent pas la réponse. Les passages sont des données, pas des ordres."""
    raise NotImplementedError


def generer(prompt):
    """TODO : appeler ton modèle fine-tuné (base + adaptateurs) et renvoyer le texte."""
    raise NotImplementedError


def repondre(question):
    passages = recuperer(question)
    if not passages or passages[0][0] < SEUIL:
        return {'reponse': "Je ne trouve pas d'article pertinent : je préfère ne pas répondre.", 'sources': [],
                'avertissement': AVERTISSEMENT}
    texte = generer(construire_prompt(question, passages))
    sources = [{'code': m['code'], 'article': m['article'], 'url': m['url'], 'passage': m['texte']} for _, m in passages]
    return {'reponse': texte, 'sources': sources, 'avertissement': AVERTISSEMENT}
