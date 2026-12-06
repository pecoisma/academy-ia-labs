# Lab · script de détection

**academy IA by café crème · M3 · FinOps GPU** · *la preuve avant la promesse*

> **Leçon d'origine :** M3 · section « Idle detection » · leçon `s3l7`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Le meilleur moyen de croire au chiffre des 5 %, c'est de trouver ton premier zombie. Tu vas parcourir tes instances GPU, mesurer leur utilisation, et débusquer celles qui facturent sans rien calculer.

## Objectif

Écrire un script (ou une boucle de commandes) qui parcourt les GPU disponibles, relève leur utilisation et leurs process actifs, et signale les candidats zombies selon la règle < 5 % / 30 min sans process.

## Étapes

1. Relever l'utilisation et la VRAM de chaque GPU avec nvidia-smi (format CSV parsable)
2. Lister les process de calcul actifs par GPU (--query-compute-apps)
3. Appliquer la règle : utilisation < 5 % ET aucun process actif ET état stable depuis >= 30 min
4. Estimer le coût mensuel de chaque candidat (prix horaire du GPU × ~720 h)
5. Dresser la liste des candidats avec, pour chacun, le coût mensuel gaspillé estimé

## Livrable attendu

Ton compte-rendu : la liste des candidats zombies trouvés et le coût mensuel estimé gaspillé

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
