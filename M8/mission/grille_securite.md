# La grille sécurité de ton équipe

> Aucun agent ne doit cumuler les trois capacités de la « trifecta létale » (Simon Willison, 16/06/2025) :
> données privées, contenu non fiable, communication sortante.

## La trifecta, agent par agent

| Agent | Données privées | Contenu non fiable | Communication sortante | Si trois « oui » : ta parade |
|---|---|---|---|---|
| collecteur | | | | |
| analyste | | | | |
| rédacteur | | | | |

## Le moindre privilège, outil par outil

| Outil | Agent | Lecture ou écriture | Périmètre | Compte ou clé dédiés |
|---|---|---|---|---|
| lire_cours | collecteur | lecture | données simulées ou publiques | |
| envoyer_note_mock | publication (derrière interrupt) | écriture, mock | fichier local | |

## La clé et le plafond

- Clé API : [périmètre restreint à ce projet, date de création]
- Plafond de dépense et alerte fournisseur : [montant, capture datée, posés AVANT le premier run]
