# Les points de comparaison, étiquetés

| Repère | Valeur | Étiquette et source |
|---|---|---|
| Débit de référence par GPU | ~10 643 tokens/s (ordre de grandeur ~10 à 11 k) | 7B (MPT-7B), H100, BF16, séquence 2 048, FSDP, LLM Foundry, 8 × H100 |
| Pic du H100 en BF16 dense | ~989 TFLOPS | fiche constructeur, calcul dense (sans sparsité) |
| FLOPs d'entraînement par token | ≈ 6 × N | règle 6ND (Kaplan, arXiv:2001.08361 ; Chinchilla, arXiv:2203.15556) |
| MFU d'un bon run | ~40 à 50 % | PaLM 46,2 % ; Llama 3 38 à 43 % ; LLM Foundry 7B 42 à 46 % |
| Efficacité de scaling publiée | 76 à 93 % selon les points | Megatron 2019 : 76 % ; autres points du module : ~91 %, ~93 %, 89 % |
| Prix d'une heure de H100 | néo-cloud ~1,99 à 3,3 $ ; hyperscaler jusqu'à ~6,98 $ | fourchettes mi-2026, à revérifier le jour de ton devis |

La synthèse « ~85 à 95 % » d'efficacité de scaling est une lecture pédagogique de ces points, pas une constante :
présente-la comme telle.
