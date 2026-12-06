# Les pièces de l'analyse d'attestation

Les quatre pièces du lab de la section 2 (reconstitution pédagogique : valeurs d'exemple, formats réels), à annoter
dans ton dossier : ce que prouve le nonce, ce que prouve la signature, ce que vérifie la comparaison aux manifestes
RIM, et ce que l'attestation **ne prouve pas** (la légalité de l'opérateur, la conformité SecNumCloud).

Règle de décision côté client à écrire : aucune donnée n'est envoyée avant la validation des deux preuves
(la VM, puis chaque GPU), avec un nonce frais à chaque session.
