# Le dossier du run · reconstitution pédagogique

Un run d'adaptation d'un modèle de 7 milliards de paramètres sur **2 nœuds × 2 H100 80 Go**, lancé le 23/11/2026 :
DeepSpeed ZeRO-3, BF16, séquence de 2 048 tokens, objectif **20 milliards de tokens**. Le dossier s'arrête à
l'étape 30 000.

**Reconstitution pédagogique** : les formats suivent les sorties réelles de torchrun, NCCL, DeepSpeed et nvidia-smi
(lignes parfois simplifiées) ; les noms de machines, les PID et toutes les valeurs sont synthétiques. Aucun cluster
réel n'est mesuré ici.

| Fichier | Ce qu'il contient |
|---|---|
| `torchrun_node-01.log`, `torchrun_node-02.log` | la commande de lancement, les variables posées par torchrun, les lignes NCCL INFO et la configuration des données de chaque rank, au lancement puis à la reprise |
| `deepspeed_rank0.log` | la configuration DeepSpeed, puis un relevé du ThroughputTimer toutes les 500 étapes, les checkpoints, l'arrêt et la reprise |
| `nvidia-smi.txt` | un relevé des deux nœuds pendant la seconde partie du run |
| `courbes.csv` | toutes les 100 étapes : horodatage, étape, tokens vus, loss, débit agrégé, événements |

Deux repères de lecture :

- `RunningAvgSamplesPerSec` est le débit **global** du job (tous les GPU), en séquences par seconde, moyenné depuis le
  démarrage du processus : il repart de zéro après une reprise. `CurrSamplesPerSec` est le débit de la dernière étape.
- `tokens_par_s_agrege` (courbes.csv) inclut le temps des checkpoints : les creux réguliers, c'est l'écriture de l'état.
