"""academy IA by café crème · M8 · kit de mission · l'équipe collecteur → analyste → rédacteur, sous garde-fous.

Le squelette tourne tel quel avec un LLM factice (aucune clé, aucun coût) pour éprouver la mécanique : budget dans
l'état, recursion_limit à la racine de la config, interrupt() avant la publication, reprise par Command.
Tes TODO : brancher ton vrai LLM (clé à périmètre restreint, plafond de dépense posé AVANT), écrire les nœuds,
ajouter la détection de répétition et le timeout. Versions datées dans ton README.
Lancement : python equipe/graphe.py
"""
import os
import sys
from typing import Annotated, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.errors import GraphRecursionError
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.types import Command, interrupt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from outils_mock import ErreurOutil, envoyer_note_mock, lire_cours  # noqa: E402

BUDGET_TOKENS_RUN = 40_000        # fixé, daté, justifié dans le README (tier et prix de la grille M6)
LIMITE_SUPER_ETAPES = 12          # recursion_limit : à la RACINE de la config, jamais dans configurable


class Etat(TypedDict):
    messages: Annotated[list, add_messages]
    symbole: str
    donnees: dict
    analyse: str
    note: str
    tokens_utilises: int
    statut: str


def appeler_llm(consigne):
    """TODO : ton vrai LLM. Renvoie (texte, tokens_entree, tokens_sortie) lus dans le champ usage de la réponse.
    Le LLM factice ci-dessous permet de tester la mécanique sans clé ni coût."""
    return f'[réponse factice à : {consigne[:60]}…]', 1_200, 300


def collecteur(etat: Etat):
    try:
        donnees = lire_cours(etat['symbole'])
    except ErreurOutil as e:                                  # bruyant, structuré : jamais une chaîne vide
        return {'messages': [('assistant', e.pour_le_modele())], 'statut': 'erreur_outil'}
    return {'donnees': donnees, 'statut': 'collecte'}


def analyste(etat: Etat):
    texte, t_in, t_out = appeler_llm(f"Analyse ces cours simulés : {etat['donnees']}")
    return {'analyse': texte, 'tokens_utilises': etat['tokens_utilises'] + t_in + t_out}   # on ACCUMULE


def redacteur(etat: Etat):
    texte, t_in, t_out = appeler_llm(f"Rédige une note à partir de : {etat['analyse']}")
    avertissement = 'Repère pédagogique, ni conseil financier ni recommandation d\'investissement.'
    return {'note': avertissement + '\n\n' + texte, 'tokens_utilises': etat['tokens_utilises'] + t_in + t_out}


def publication(etat: Etat):
    decision = interrupt({'note': etat['note'], 'question': 'Approuver la publication ? (approuve / refuse)'})
    if decision != 'approuve':
        return {'statut': f'refusée : {decision}'}               # TODO : renvoyer la note à l'analyste avec le motif
    envoyer_note_mock(etat['note'], approbation=decision)
    return {'statut': 'publiée (mock)'}


def cloture(etat: Etat):
    return {'statut': f"clôturé : budget atteint ({etat['tokens_utilises']} tokens)"}


def apres_collecte(etat: Etat):
    return 'cloture' if etat['statut'] == 'erreur_outil' else 'analyste'


def garde_budget(etat: Etat):
    """Comparé à chaque super-étape : on termine PROPREMENT avant la borne dure."""
    return 'cloture' if etat['tokens_utilises'] >= BUDGET_TOKENS_RUN else 'suite'


constructeur = StateGraph(Etat)
for nom, fn in (('collecteur', collecteur), ('analyste', analyste), ('redacteur', redacteur),
                ('publication', publication), ('cloture', cloture)):
    constructeur.add_node(nom, fn)
constructeur.add_edge(START, 'collecteur')
constructeur.add_conditional_edges('collecteur', apres_collecte, {'analyste': 'analyste', 'cloture': 'cloture'})
constructeur.add_conditional_edges('analyste', garde_budget, {'suite': 'redacteur', 'cloture': 'cloture'})
constructeur.add_conditional_edges('redacteur', garde_budget, {'suite': 'publication', 'cloture': 'cloture'})
constructeur.add_edge('publication', END)
constructeur.add_edge('cloture', END)
graphe = constructeur.compile(checkpointer=InMemorySaver())

if __name__ == '__main__':
    config = {'recursion_limit': LIMITE_SUPER_ETAPES, 'configurable': {'thread_id': 'run-001'}}
    depart = {'messages': [], 'symbole': 'ACME', 'donnees': {}, 'analyse': '', 'note': '', 'tokens_utilises': 0,
              'statut': ''}
    try:
        r = graphe.invoke(depart, config)
        if '__interrupt__' in r:
            print('En attente d\'approbation humaine :', r['__interrupt__'][0].value['question'])
            r = graphe.invoke(Command(resume='approuve'), config)   # dans ta démo : la vraie réponse de l'humain
        print('Statut :', r['statut'], '· tokens utilisés :', r['tokens_utilises'], '/', BUDGET_TOKENS_RUN)
    except GraphRecursionError:
        print('Limite de super-étapes atteinte : run clôturé, à investiguer')
