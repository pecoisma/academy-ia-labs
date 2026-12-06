# Le kit de départ · mission « Cluster Challenge 7B Multi-Node »

**academy IA by café crème · M5 · Advanced Training** · *la preuve avant la promesse*

Le dossier du run que ta mission analyse, et le plan de ton rapport. Les formats suivent la documentation officielle (PyTorch, NCCL, DeepSpeed, nvidia-smi) ; les valeurs sont synthétiques, reconstituées pour l'exercice.

## Ce que contient le kit

- `artefacts/` · la sortie torchrun et les logs NCCL des deux nœuds, les timers DeepSpeed, la table nvidia-smi, les courbes de loss et de débit (CSV)
- `reference.md` · le point de comparaison étiqueté (7B, H100, BF16, séquence 2 048)
- `calculs.py` · les fonctions du rapport (débit, MFU, scaling, durée, coût), en squelette à compléter
- `README_modele.md` · le plan du rapport d'architecte, limites comprises

La mission complète (brief, livrables, grille d'évaluation à trois niveaux, exemple commenté) est dans le module, leçon « Mission finale ». Le kit te fait gagner le temps de la structure : le travail qui compte reste le tien.
