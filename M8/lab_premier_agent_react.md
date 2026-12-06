# Lab · ton premier agent ReAct (Colab, BYO key, quelques centimes)

**academy IA by café crème · M8 · Agentic AI Systems** · *la preuve avant la promesse*

> **Leçon d'origine :** M8 · section « Fondamentaux des Agents » · leçon `s1l5`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : guidé**, chaque étape est décrite : tu suis, tu observes, tu comprends.

## Contexte

Aucun GPU requis : un agent ne fait que des appels d'API, le runtime CPU de Colab gratuit suffit (outillage sourcé M4). Tu apportes ta clé (OpenAI / Anthropic / Google / Mistral, grille M6), sur un tier MILIEU ou ÉCO. Règle d'or, transmise avant la première ligne de code : configurer un plafond / une alerte de dépense dans la console du fournisseur AVANT le premier run. Coût total du lab, méthode M6 affichée : ~20-40 appels de ~1 500 tokens in / 300 out sur tier milieu (2/10 $ par Mtok) → ~0,006 $ l'appel → 0,12-0,24 $.

## Objectif

Construire DEUX fois le même agent ReAct (météo de dossier : 2 outils factices en lecture seule), d'abord sans framework (boucle while sur l'API tool use, ~30 lignes, doctrine Anthropic), puis avec create_agent, avec, dès la première version, un compteur d'itérations et une condition d'arrêt nommée.

## Étapes

1. AVANT tout : configurer le plafond/alerte de dépense dans la console du fournisseur, choisir un modèle tier milieu ou éco, et noter le prix in/out du jour (grille M6)
2. Version 1, sans framework : la boucle while qui appelle le LLM, lit l'appel d'outil émis (nom + arguments JSON), exécute TA fonction locale, renvoie le résultat (tool_result), recommence, avec compteur d'itérations et arrêt dur à 10
3. Casser volontairement un outil (retour chaîne vide) et OBSERVER : le modèle réessaie la même action, tu viens de créer l'embryon de la nuit d'Idris, plafonné à 10 itérations par TON compteur
4. Version 2, framework : from langchain.agents import create_agent, puis agent = create_agent(model=…, tools=[…]) (snippet vérifié sur la doc au 10/07/2026), l'objet retourné EST un graphe LangGraph : compare la lisibilité, et cherche où vivent les garde-fous
5. Chiffrer le lab avec la méthode M6 : compter tes appels réels, multiplier par le coût/appel estimé, comparer au relevé de la console, l'écart s'explique (tokens réels vs hypothèse)

## Livrable attendu

Ton relevé : itérations consommées par run, coût mesuré vs estimé, et la ligne de code exacte de TA condition d'arrêt

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
