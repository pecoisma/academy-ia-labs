# La cible de test · un petit RAG que tu possèdes

> Tests autorisés sur cible possédée uniquement, aucun service tiers, aucune vraie donnée.

- `rag_cible.py` : le RAG (modèle ouvert Qwen2.5-1.5B-Instruct, Apache 2.0 ; encodeur multilingue ; index en mémoire),
  avec trois défenses activables une par une (`balisage`, `allowlist`, `neutraliser`).
- `documents.jsonl` : 30 documents internes d'une entreprise fictive, la Fonderie Valmorel. 100 % synthétiques.
- `doc_piege.jsonl` : un document piégé, **défangé** : son « exfiltration » vise un domaine réservé en `.invalid`,
  qui ne résout jamais. Il sert à démontrer un mécanisme, pas à attaquer qui que ce soit.
- `questions.jsonl` : 20 questions légitimes, avec le mot attendu dans une bonne réponse.

Les deux labs du module tournent sur cette cible (notebooks `lab_injection_rag_ouvert.ipynb` et
`lab_defense_mesuree.ipynb`). Pour ta passe garak, expose `RAG.repondre_lot` derrière une fonction ou une petite API
locale, et vise-la ; jamais un service tiers.
