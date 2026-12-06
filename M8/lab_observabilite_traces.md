# Lab · observabilité : lis la trace, prouve le budget

**academy IA by café crème · M8 · Agentic AI Systems** · *la preuve avant la promesse*

> **Leçon d'origine :** M8 · section « Scaling & Production » · leçon `s3l5`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Le lab-signature du module : la War Story en éprouvette. Tu rejoues la boucle folle d'Idris, outil en échec silencieux, retry sans fin, mais PLAFONNÉE à 5 itérations par TON recursion_limit : coût réel < 0,05 $ (tier milieu/éco, plafond de dépense déjà en place). Côté observabilité : Langfuse (open source cœur MIT, self-host Docker Compose ou cloud free tier, édité depuis janvier 2026 au sein de ClickHouse, Inc.) ou LangSmith (free tier) ; les deux tracent LangGraph, CrewAI et l'Agents SDK.

## Objectif

Savoir LIRE une trace d'agent, coût par run et par étape, tokens, itérations, latence, extrapoler l'incident évité avec la formule de la boucle folle, puis corriger et produire LA preuve : un run terminé proprement SOUS le budget, visible dans la trace.

## Étapes

1. Brancher Langfuse (ou LangSmith) sur l'agent LangGraph du codealong, lancer un run sain, et retrouver dans l'interface : coût du run, tokens in/out par étape, latence LLM vs outil
2. Casser l'outil (retour vide, comme la nuit d'Idris), plafonner : graph.invoke(entrees, config={"recursion_limit": 5}), attraper GraphRecursionError, puis LIRE la trace de la boucle : 5 itérations quasi identiques, contexte qui enfle à chaque tour
3. Identifier l'étape GLOUTONNE dans la trace (celle qui relit tout l'historique) et noter son coût unitaire, c'est le carburant n°2 de la facture (réflexe M6 : cache sur le préfixe stable, résumé du reste)
4. Extrapoler TA nuit avec la formule s3l2 : ton coût mesuré par itération × 1 000-2 400 itérations (cycle 15-35 s × 10 h), hypothèses affichées : tu viens de chiffrer l'incident que tu ne paieras pas
5. Corriger (erreur d'outil structurée + budget dans l'état + interrupt() avant l'action finale), relancer, et capturer LA trace de preuve : run terminé proprement sous le budget, approbation HITL visible, c'est la pièce maîtresse de ton capstone
6. Instrumenter les 7 métriques de production (coût/run, tokens/run, itérations/run, succès PAR ÉVAL, latence, taux d'interruption HITL, erreurs d'outils), un run qui finit À la limite est un échec silencieux : vérifie le tien

## Livrable attendu

Ta trace annotée : le coût mesuré des 5 itérations, l'étape gloutonne, l'extrapolation de la nuit évitée (hypothèses affichées), et la capture du run corrigé sous budget

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
