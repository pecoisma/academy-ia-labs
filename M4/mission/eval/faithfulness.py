"""academy IA by café crème · M4 · kit de mission · la Faithfulness (RAGAS) avant et après RAG.

Même jeu de questions pour les deux mesures. L'API RAGAS bouge : vérifie-la sur docs.ragas.io le jour J.
Le juge est un LLM : configure-le (modèle, consigne) et fais plusieurs passes pour mesurer sa variation.
"""
import json

from ragas import EvaluationDataset, evaluate
from ragas.llms import LangchainLLMWrapper
from ragas.metrics import Faithfulness

JUGE = None    # TODO : LangchainLLMWrapper(<ton LLM juge>), clé à périmètre restreint, plafond de dépense posé
PASSES = 3


def mesurer(lignes):
    """lignes : liste de {'user_input', 'retrieved_contexts', 'response'}."""
    scores = []
    for _ in range(PASSES):
        r = evaluate(dataset=EvaluationDataset.from_list(lignes), metrics=[Faithfulness()], llm=JUGE)
        scores.append(float(r.to_pandas()['faithfulness'].mean()))
    return min(scores), sum(scores) / len(scores), max(scores)


if __name__ == '__main__':
    # TODO : sans_rag.jsonl et avec_rag.jsonl produits par ton assistant, sur le même jeu de questions.
    # Sans RAG, il n'y a pas de passage récupéré : le juge compare alors la réponse au seul contexte fourni
    # (par exemple la question), ce qui mesure ce que le modèle affirme sans appui.
    for nom in ('sans_rag', 'avec_rag'):
        lignes = [json.loads(l) for l in open(f'{nom}.jsonl', encoding='utf-8')]
        bas, moyenne, haut = mesurer(lignes)
        print(f'{nom} : Faithfulness moyenne {moyenne:.2f} (passes de {bas:.2f} à {haut:.2f}, {PASSES} passes)')
