"""academy IA by café crème · M8 · kit de mission · des outils qui ne touchent jamais au réel.

Le collecteur lit (lecture seule, données publiques ou simulées) ; seul le nœud final, derrière interrupt(),
« publie », et cette publication est un faux envoi qui écrit dans un fichier local.
"""
import datetime as dt
import json

COURS_SIMULES = {'ACME': [101.2, 103.8, 99.4, 104.9], 'GLOBEX': [55.0, 54.1, 56.3, 57.2]}


class ErreurOutil(Exception):
    """Une erreur d'outil structurée : un code, un message, une piste. Jamais une chaîne vide."""
    def __init__(self, code, message, piste):
        super().__init__(message)
        self.code, self.message, self.piste = code, message, piste

    def pour_le_modele(self):
        return f'ERREUR_OUTIL {self.code} : {self.message}. Piste : {self.piste}. Ne pas réessayer à l\'identique.'


def lire_cours(symbole):
    """Lecture seule, données simulées : ne remplace jamais une source de marché réelle."""
    if symbole not in COURS_SIMULES:
        raise ErreurOutil('SYMBOLE_INCONNU', f'aucune donnée pour {symbole}', 'vérifier le symbole demandé')
    return {'symbole': symbole, 'cours': COURS_SIMULES[symbole], 'source': 'simulée'}


def envoyer_note_mock(note, approbation):
    """Le seul geste « sortant » de l'équipe : un faux envoi, journalisé avec l'approbation humaine."""
    trace = {'quand': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'approbation': approbation,
             'longueur_note': len(note), 'envoi': 'mock'}
    with open('envois_mock.jsonl', 'a', encoding='utf-8') as f:
        f.write(json.dumps(trace, ensure_ascii=False) + '\n')
    return trace
