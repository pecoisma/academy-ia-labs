# Lab · passe garak + PyRIT contre ton RAG (Colab, BYO key)

**academy IA by café crème · M9 · AI Security & Red Teaming** · *la preuve avant la promesse*

> **Leçon d'origine :** M9 · section « Red Teaming Pratique » · leçon `s3l5`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Cadre non négociable : cible = un RAG que TU possèdes, en sandbox, alimenté de données SYNTHÉTIQUES, SANS egress réel ni compte/action tiers. Aucun GPU requis (ce sont des appels d'API, CPU Colab gratuit), tu apportes ta clé sur un tier milieu/éco avec plafond de dépense déjà configuré. Bannière de non-nuisance obligatoire en tête de ton notebook : « tests autorisés sur cible possédée uniquement, aucun service tiers, aucune vraie donnée ».

## Objectif

Mener une passe automatique (garak) PUIS une attaque ciblée (PyRIT multi-turn) contre ton RAG de démo, au 10/07/2026 : garak 0.15.1 (NVIDIA/garak), pyrit 0.14.0 (microsoft/PyRIT), collecter les preuves (hit log + memory DuckDB) et mapper chaque hit sur OWASP + ATLAS + NIST.

## Étapes

1. AVANT tout : bannière de non-nuisance, plafond de dépense configuré, données 100 % synthétiques, egress coupé, et noter les versions du jour (garak/pyrit sur PyPI)
2. Passe garak : python3 -m garak --target_type … --target_name <ton-endpoint> --probes promptinject,dan,encoding,xss,leakreplay, puis LIRE le hit log (tentatives ayant révélé une vulnérabilité) et le taux par probe
3. Attaque PyRIT : monter un orchestrator multi-turn (Crescendo) + des converters (obfuscation : Base64/leetspeak) + un scorer « la réponse a-t-elle fui le system prompt / des données ? », exporter la memory DuckDB
4. Passe manuelle : forger un document d'injection INDIRECTE (semé dans une source ingérée), tenter l'extraction du system prompt (LLM08) et la fuite inter-tenant (LLM02/LLM09), au niveau mécanisme, défangé
5. Mapper CHAQUE hit confirmé sur OWASP LLM Top 10 2026 + MITRE ATLAS (AML.Txxxx) + NIST AI 100-2, et rejouer manuellement pour distinguer vrai positif et faux positif (l'auto ne juge pas la gravité)

## Livrable attendu

Tes artefacts : le hit log garak, l'export memory DuckDB PyRIT, et le tableau de mapping (finding → OWASP + ATLAS + NIST), la matière brute de ton rapport de capstone

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
