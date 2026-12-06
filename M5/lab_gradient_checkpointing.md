# Lab · gradient checkpointing en pratique

**academy IA by café crème · M5 · Advanced Training** · *la preuve avant la promesse*

> **Leçon d'origine :** M5 · section « Optimization & Speed » · leçon `s3l6`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Le levier le plus rentable quand les activations débordent, et le plus mal configuré. Ce lab te fait activer le checkpointing sur un bloc transformer, prédire l'effet AVANT de mesurer, puis vérifier. Faisable sur n'importe quel GPU (même modeste) : c'est le geste qui compte, pas la taille du modèle.

## Objectif

Activer torch.utils.checkpoint (use_reentrant=False, passé explicitement) sur les blocs d'un modèle, prédire l'effet théorique (mémoire d'activations en O(√n), surcoût ≈ un forward), mesurer VRAM et temps avant/après, et combiner avec l'accumulation de gradient pour retrouver le batch global cible.

## Étapes

1. Établir la référence : un forward/backward SANS checkpointing, en relevant torch.cuda.max_memory_allocated() et le temps par pas
2. Envelopper les blocs : torch.utils.checkpoint.checkpoint(block, x, use_reentrant=False), le paramètre use_reentrant se passe EXPLICITEMENT (recommandation officielle)
3. Poser l'attendu théorique AVANT de mesurer (Chen et al. 2016) : mémoire d'activations en O(√n), surcoût ≈ un forward supplémentaire (~1/3 du coût fwd+bwd), sans promettre un pourcentage universel
4. Mesurer après : VRAM max et temps par pas, consigner l'écart observé sur TON setup (c'est lui qui fait foi, pas une constante de cours)
5. Combiner avec l'accumulation : choisir gradient_accumulation_steps pour retrouver le batch global cible (batch global = micro-batch × accumulation × world size)

## Livrable attendu

Ton relevé : VRAM avant/après, surcoût temps observé, et ta config d'accumulation pour le batch global cible

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
