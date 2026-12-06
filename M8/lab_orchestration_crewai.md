# Lab · ton premier équipage : 2-3 agents CrewAI (Colab, centimes)

**academy IA by café crème · M8 · Agentic AI Systems** · *la preuve avant la promesse*

> **Leçon d'origine :** M8 · section « Multi-Agent Orchestration » · leçon `s2l5`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Toujours aucun GPU : le CPU Colab gratuit + ta clé API (tier milieu ou éco, plafond de dépense déjà configuré au lab S1, sinon retour à la case console). Tu montes l'équipe miniature du capstone : collecteur → analyste → rédacteur, sur un sujet à sources publiques ou mockées. Coût attendu, méthode M6 affichée : ~100-200 appels sur tier milieu (2/10 $ par Mtok) → ~0,6-1,2 $ le lab ; sur tier éco : quelques centimes.

## Objectif

Un crew séquentiel de 2-3 agents qui produit une mini-note, avec le réflexe qui fait l'Agentic Architect : crew.usage_metrics affiché et noté À CHAQUE run, et une variante hierarchical comparée au même sujet.

## Étapes

1. Définir les 3 Agent(role=…, goal=…, backstory=…), collecteur, analyste, rédacteur, avec max_iter EXPLICITE (le défaut est 20 : écris-le quand même) et max_execution_time posé (attention, défaut None : sans toi, pas de timeout)
2. Définir les Task(description=…, expected_output=…), les deux champs sont obligatoires : un expected_output précis est ton premier guardrail de qualité
3. Assembler Crew(agents=[…], tasks=[…], process=Process.sequential) puis kickoff(inputs={…}), et afficher crew.usage_metrics immédiatement après : tokens et appels du run, noir sur blanc
4. Rejouer le MÊME sujet en Process.hierarchical avec manager_llm : le manager planifie, délègue, valide, comparer usage_metrics des deux runs : la coordination se paie en tokens (l'écho du ×15 d'Anthropic, à ton échelle)
5. Chiffrer le lab avec la méthode M6 (appels × coût/appel estimé), comparer au relevé de la console, et noter l'écart, puis couper la session Colab : un crew qui traîne est un compteur qui tourne

## Livrable attendu

Tes usage_metrics des deux runs (sequential vs hierarchical), l'écart de coût mesuré, et ta phrase : lequel choisirais-tu pour le capstone, selon quel critère ?

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
