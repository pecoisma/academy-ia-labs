# Rapport de preuve · trois multiplications de matrices

> Modèle de README pour ta mission M1. Remplace chaque passage entre crochets, garde la structure.

## 1. Configuration et méthode

- GPU : [nom, mémoire, driver, relevés par bench.py]
- Versions : [CUDA, NumPy]
- Méthode : 1 exécution d'échauffement écartée, médiane de 10 exécutions ; temps GPU du kernel seul entre deux événements CUDA, transferts mesurés à part si tu les ajoutes
- Exactitude : écart relatif maximal face à une référence float64, tolérance [valeur], parce que [justification]

## 2. Résultats

| N | Version | Médiane | Min | Max | Écart relatif |
|---|---|---|---|---|---|
| 256 | CPU NumPy | | | | |
| … | … | | | | |

## 3. Analyse

- Pourquoi le tuilé gagne : [la mémoire partagée, la réutilisation de chaque donnée lue en VRAM]
- Chaque version est-elle memory-bound ou compute-bound ? [ton raisonnement, chiffré]
- L'écart entre le gain mesuré et le gain théorique : [cache L2, synchronisations, occupation]

## 4. Limites et suite

- Ce que ces mesures ne disent pas : [une seule carte, des matrices carrées, float32]
- L'optimisation suivante : [par exemple des tuiles de 32 × 32, à mesurer]

## 5. Reproduire

```bash
python bench.py 256 1024 4096
```
