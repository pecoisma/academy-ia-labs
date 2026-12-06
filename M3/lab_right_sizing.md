# Lab · dimensionnement

**academy IA by café crème · M3 · FinOps GPU** · *la preuve avant la promesse*

> **Leçon d'origine :** M3 · section « Right-sizing » · leçon `s2l7`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Le sur-dimensionnement ne se devine pas, il se mesure. Un GPU est sur-dimensionné si, sous charge réelle, son utilisation calcul reste basse ET sa VRAM largement sous-remplie. Tu vas mesurer les deux, sur une vraie charge.

## Objectif

Mesurer l'utilisation GPU et la VRAM d'un modèle sous charge réelle avec nvidia-smi (et DCGM si disponible), puis conclure si le GPU est bien dimensionné ou trop gros.

## Étapes

1. Lancer ta charge d'inférence sur le GPU, puis relever utilization.gpu et memory.used/total avec nvidia-smi
2. Observer les deux signaux ENSEMBLE : util calcul faible + VRAM sous-remplie = sur-dimensionné
3. Repérer le piège : util faible + VRAM pleine = modèle résident qui attend des données (pas un GPU occupé)
4. Si DCGM est disponible, croiser avec dcgmi (DCGM_FI_DEV_GPU_UTIL et les métriques de profil SM_ACTIVE / DRAM_ACTIVE)
5. Conclure : ce GPU est-il justifié, ou une carte plus petite (et moins chère) suffirait-elle ?

## Livrable attendu

Ton compte-rendu : util GPU et VRAM used/total relevées sous charge, et ta conclusion (bien dimensionné ou sur-dimensionné ?)

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
