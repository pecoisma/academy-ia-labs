# academy IA · Labs

Les supports des labs pratiques d'**academy IA by café crème** : 30 labs (6 notebooks Google Colab et 24 fiches d'instructions), et les kits de départ des 10 missions finales. Chaque lab se fait avec sa leçon ouverte à côté : la leçon porte le contexte, le support porte l'exécution.

> Notebooks Colab : `Exécution` → `Modifier le type d'exécution` → **T4 GPU**. Le GPU gratuit de Colab n'est pas garanti : s'il n'est pas disponible, réessaie plus tard. Testés sur un GPU T4 de Colab (version gratuite) : notebooks du M1 le 5 décembre 2026, du M9 et du M10 le 6 décembre 2026 ; banc du kit de mission M1 le 6 décembre 2026.
>
> Niveaux : **guidé**, chaque étape est décrite ; **semi-guidé**, le but et les repères sont donnés ; **autonome**, seuls le résultat attendu et les contraintes sont fixés. L'autonomie monte le long des modules.

## M1 · GPU Fundamentals

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab · Addition de vecteurs sur Colab | guidé | notebook Colab, GPU T4 gratuit (non garanti) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/pecoisma/academy-ia-labs/blob/main/M1/lab_addition_vecteurs.ipynb) |
| Lab · Optimise le transfert | guidé | notebook Colab, GPU T4 gratuit (non garanti) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/pecoisma/academy-ia-labs/blob/main/M1/lab_optimise_transfert.ipynb) |

## M2 · MLOps & Deployment

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab · Dockerfile GPU + nvidia-smi | guidé | fiche d'instructions | [lab_dockerfile_gpu.md](M2/lab_dockerfile_gpu.md) |
| Lab · Déploiement + autoscaling | guidé | fiche d'instructions | [lab_k8s_autoscaling.md](M2/lab_k8s_autoscaling.md) |
| Lab · Triton + batching dynamique | semi-guidé | fiche d'instructions | [lab_triton_batching.md](M2/lab_triton_batching.md) |
| Lab · Prometheus/Grafana + alertes | semi-guidé | fiche d'instructions | [lab_prometheus_grafana.md](M2/lab_prometheus_grafana.md) |

## M3 · FinOps GPU

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab · calcul de coût | guidé | fiche d'instructions | [lab_cost_calc.md](M3/lab_cost_calc.md) |
| Lab · dimensionnement | semi-guidé | fiche d'instructions | [lab_right_sizing.md](M3/lab_right_sizing.md) |
| Lab · script de détection | semi-guidé | fiche d'instructions | [lab_zombie_hunt.md](M3/lab_zombie_hunt.md) |

## M4 · LLM Engineering

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab · ta bibliothèque de prompts | semi-guidé | fiche d'instructions | [lab_prompt_library.md](M4/lab_prompt_library.md) |
| GPU LAB · fine-tuner un 7B en QLoRA | semi-guidé | fiche d'instructions | [lab_qlora_7b.md](M4/lab_qlora_7b.md) |
| Lab · éval de groundedness + alignement DPO | semi-guidé | fiche d'instructions | [lab_eval_dpo.md](M4/lab_eval_dpo.md) |

## M5 · Advanced Training

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Cluster lab · lire une sortie torchrun/NCCL | guidé | fiche d'instructions | [lab_torchrun_nccl.md](M5/lab_torchrun_nccl.md) |
| Lab · dimensionner un 3D à la Megatron | semi-guidé | fiche d'instructions | [lab_3d_parallelism.md](M5/lab_3d_parallelism.md) |
| Lab · gradient checkpointing en pratique | semi-guidé | fiche d'instructions | [lab_gradient_checkpointing.md](M5/lab_gradient_checkpointing.md) |

## M6 · AI Product Management

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab · ton coût unitaire, de l'appel à la marge | semi-guidé | fiche d'instructions | [lab_cout_unitaire.md](M6/lab_cout_unitaire.md) |
| Lab · build ou buy, chiffré | autonome | fiche d'instructions | [lab_build_buy.md](M6/lab_build_buy.md) |
| Lab · la case conformité de ton produit | semi-guidé | fiche d'instructions | [lab_conformite.md](M6/lab_conformite.md) |

## M7 · Sovereign Cloud

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab archi · concevoir l'API LLM souveraine (sur papier) | semi-guidé | fiche d'instructions | [lab_archi_souveraine.md](M7/lab_archi_souveraine.md) |
| Lab · lire un rapport d'attestation (sur papier) | guidé | fiche d'instructions | [lab_lecture_attestation.md](M7/lab_lecture_attestation.md) |
| Lab · le cluster souverain sous kind (0 €) | semi-guidé | fiche d'instructions | [lab_hardening_kind.md](M7/lab_hardening_kind.md) |

## M8 · Agentic AI Systems

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab · ton premier agent ReAct (Colab, BYO key, quelques centimes) | guidé | fiche d'instructions | [lab_premier_agent_react.md](M8/lab_premier_agent_react.md) |
| Lab · ton premier équipage : 2-3 agents CrewAI (Colab, centimes) | semi-guidé | fiche d'instructions | [lab_orchestration_crewai.md](M8/lab_orchestration_crewai.md) |
| Lab · observabilité : lis la trace, prouve le budget | semi-guidé | fiche d'instructions | [lab_observabilite_traces.md](M8/lab_observabilite_traces.md) |

## M9 · AI Security & Red Teaming

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab · rejoue l'attaque du RAG, sur un modèle ouvert | guidé | notebook Colab, GPU T4 gratuit (non garanti) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/pecoisma/academy-ia-labs/blob/main/M9/lab_injection_rag_ouvert.ipynb) |
| Lab · mesure ta défense, couche par couche | semi-guidé | notebook Colab, GPU T4 gratuit (non garanti) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/pecoisma/academy-ia-labs/blob/main/M9/lab_defense_mesuree.ipynb) |
| Lab · passe garak + PyRIT contre ton RAG (Colab, BYO key) | semi-guidé | fiche d'instructions | [lab_redteam_garak_pyrit.md](M9/lab_redteam_garak_pyrit.md) |

## M10 · Generative Media Pipelines

| Lab | Niveau | Support | Ouvrir |
|---|---|---|---|
| Lab · trois keyframes, un seul personnage | guidé | notebook Colab, GPU T4 gratuit (non garanti) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/pecoisma/academy-ia-labs/blob/main/M10/lab_keyframes_coherentes.ipynb) |
| Lab · une passe I2V + critique d'artefacts | semi-guidé | fiche d'instructions | [lab_i2v_critique.md](M10/lab_i2v_critique.md) |
| Lab · mesure la cohérence de ta série | semi-guidé | notebook Colab, GPU T4 gratuit (non garanti) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/pecoisma/academy-ia-labs/blob/main/M10/lab_controle_qualite.ipynb) |

## Les kits de mission

| Module | Mission | Kit |
|---|---|---|
| M1 · GPU Fundamentals | Optimiseur de Matrice | [M1/mission](M1/mission) |
| M2 · MLOps & Deployment | API Scalable Haute Dispo | [M2/mission](M2/mission) |
| M3 · FinOps GPU | Auto-Killer Bot | [M3/mission](M3/mission) |
| M4 · LLM Engineering | Assistant Juridique | [M4/mission](M4/mission) |
| M5 · Advanced Training | Cluster Challenge 7B Multi-Node | [M5/mission](M5/mission) |
| M6 · AI Product Management | Business Case SaaS GenAI | [M6/mission](M6/mission) |
| M7 · Sovereign Cloud | API LLM SecNumCloud-ready + attestation | [M7/mission](M7/mission) |
| M8 · Agentic AI Systems | Analyste Financier Auto | [M8/mission](M8/mission) |
| M9 · AI Security & Red Teaming | Red team d'une application RAG | [M9/mission](M9/mission) |
| M10 · Generative Media Pipelines | Un spot de 30 s, 100 % IA, de bout en bout | [M10/mission](M10/mission) |

> La preuve avant la promesse · [cafe-creme-academy.fr](https://cafe-creme-academy.fr)
