# academy IA · Labs

Les supports des labs pratiques d'**academy IA by café crème** : 2 notebooks Google Colab (M1) et 21 fiches d'instructions (M2 à M10). Chaque lab se fait avec sa leçon ouverte à côté : la leçon porte le contexte, le support porte l'exécution.

> Notebooks Colab : `Exécution` → `Modifier le type d'exécution` → **T4 GPU**. Le GPU gratuit de Colab n'est pas garanti : s'il n'est pas disponible, réessaie plus tard. Les deux notebooks ont été exécutés de bout en bout sur une Tesla T4 de Colab le 5 décembre 2026.
>
> Fiches : elles reprennent le texte de la leçon (contexte, objectif, étapes, livrable) et, quand le lab en a, le matériel à analyser.

## M1 · GPU Fundamentals

| Lab | Support | Ouvrir |
|---|---|---|
| Lab · Addition de vecteurs sur Colab | notebook Colab, GPU T4 gratuit (non garanti) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/pecoisma/academy-ia-labs/blob/main/M1/lab_addition_vecteurs.ipynb) |
| Lab · Optimise le transfert | notebook Colab, GPU T4 gratuit (non garanti) | [![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/pecoisma/academy-ia-labs/blob/main/M1/lab_optimise_transfert.ipynb) |

## M2 · MLOps & Deployment

| Lab | Support | Ouvrir |
|---|---|---|
| Lab · Dockerfile GPU + nvidia-smi | fiche d'instructions | [lab_dockerfile_gpu.md](M2/lab_dockerfile_gpu.md) |
| Lab · Déploiement + autoscaling | fiche d'instructions | [lab_k8s_autoscaling.md](M2/lab_k8s_autoscaling.md) |
| Lab · Triton + batching dynamique | fiche d'instructions | [lab_triton_batching.md](M2/lab_triton_batching.md) |
| Lab · Prometheus/Grafana + alertes | fiche d'instructions | [lab_prometheus_grafana.md](M2/lab_prometheus_grafana.md) |

## M3 · FinOps GPU

| Lab | Support | Ouvrir |
|---|---|---|
| Lab · calcul de coût | fiche d'instructions | [lab_cost_calc.md](M3/lab_cost_calc.md) |
| Lab · dimensionnement | fiche d'instructions | [lab_right_sizing.md](M3/lab_right_sizing.md) |
| Lab · script de détection | fiche d'instructions | [lab_zombie_hunt.md](M3/lab_zombie_hunt.md) |

## M4 · LLM Engineering

| Lab | Support | Ouvrir |
|---|---|---|
| Lab · ta bibliothèque de prompts | fiche d'instructions | [lab_prompt_library.md](M4/lab_prompt_library.md) |
| GPU LAB · fine-tuner un 7B en QLoRA | fiche d'instructions | [lab_qlora_7b.md](M4/lab_qlora_7b.md) |
| Lab · éval de groundedness + alignement DPO | fiche d'instructions | [lab_eval_dpo.md](M4/lab_eval_dpo.md) |

## M5 · Advanced Training

| Lab | Support | Ouvrir |
|---|---|---|
| CLUSTER LAB (guidé) · lire une sortie torchrun/NCCL | fiche d'instructions | [lab_torchrun_nccl.md](M5/lab_torchrun_nccl.md) |
| LAB (guidé) · dimensionner un 3D à la Megatron | fiche d'instructions | [lab_3d_parallelism.md](M5/lab_3d_parallelism.md) |
| LAB (guidé) · gradient checkpointing en pratique | fiche d'instructions | [lab_gradient_checkpointing.md](M5/lab_gradient_checkpointing.md) |

## M7 · Sovereign Cloud

| Lab | Support | Ouvrir |
|---|---|---|
| Lab archi · concevoir l'API LLM souveraine (sur papier) | fiche d'instructions | [lab_archi_souveraine.md](M7/lab_archi_souveraine.md) |
| Lab guidé · lire un rapport d'attestation (papier) | fiche d'instructions | [lab_lecture_attestation.md](M7/lab_lecture_attestation.md) |
| Lab · le cluster souverain sous kind (0 €) | fiche d'instructions | [lab_hardening_kind.md](M7/lab_hardening_kind.md) |

## M8 · Agentic AI Systems

| Lab | Support | Ouvrir |
|---|---|---|
| Lab · ton premier agent ReAct (Colab, BYO key, quelques centimes) | fiche d'instructions | [lab_premier_agent_react.md](M8/lab_premier_agent_react.md) |
| Lab · ton premier équipage : 2-3 agents CrewAI (Colab, centimes) | fiche d'instructions | [lab_orchestration_crewai.md](M8/lab_orchestration_crewai.md) |
| Lab · observabilité : lis la trace, prouve le budget | fiche d'instructions | [lab_observabilite_traces.md](M8/lab_observabilite_traces.md) |

## M9 · AI Security & Red Teaming

| Lab | Support | Ouvrir |
|---|---|---|
| Lab · passe garak + PyRIT contre ton RAG (Colab, BYO key) | fiche d'instructions | [lab_redteam_garak_pyrit.md](M9/lab_redteam_garak_pyrit.md) |

## M10 · Generative Media Pipelines

| Lab | Support | Ouvrir |
|---|---|---|
| Lab · une passe I2V + critique d'artefacts | fiche d'instructions | [lab_i2v_critique.md](M10/lab_i2v_critique.md) |

> La preuve avant la promesse · [cafe-creme-academy.fr](https://cafe-creme-academy.fr)
