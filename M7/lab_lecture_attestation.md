# Lab guidé — lire un rapport d'attestation (papier)

**academy IA by café crème · M7 — Sovereign Cloud** · *la preuve avant la promesse*

> **Leçon d'origine :** M7 · section « Confidential Computing » · leçon `s2l5`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.

## Contexte

Aucun matériel TEE requis — et aucun lab ici ne prétend exécuter une enclave sur ton laptop : les formats de preuve sont publics, et savoir les LIRE est la compétence facturable. Tu travailles sur deux artefacts fournis en reconstitution pédagogique (valeurs d'exemple, formats réels) : un rapport d'attestation AMD SEV-SNP (structure snpguest, projet VirTEE) et un token EAT/JWT NVIDIA (schéma de claims du service NRAS, RFC 9711, signé ES384, un token par GPU).

## Objectif

Savoir dire, pièces en main : ce que prouve ce rapport, ce que prouve ce token, ce qu'aucun des deux ne prouve — et à quel moment le client d'une API LLM confidentielle doit exiger ces preuves (avant d'envoyer la moindre donnée, nonce frais à l'appui).

## Étapes

1. Dans le rapport SEV-SNP : repérer MEASUREMENT (empreinte de lancement), REPORT_DATA (les 64 octets fournis par le demandeur — le nonce anti-rejeu), POLICY et la signature VCEK
2. Dérouler la chaîne de certificats ARK → ASK → VCEK (récupérée auprès du KDS AMD) et dire ce que chaque maillon certifie — puis les 2 vérifications snpguest : verify certs, verify attestation
3. Répondre par écrit : que prouve le nonce ? que prouve la signature ? que ne prouve PAS ce rapport (ex. la légalité de l'opérateur, le contenu de l'application) ?
4. Dans le token NVIDIA (un JWT par GPU, iss = URL du service NRAS) : lire measres (résultat de comparaison des mesures), eat_nonce, hwmodel/ueid, secboot, dbgstat, et les claims x-nvidia-gpu-driver-version / x-nvidia-gpu-vbios-version comparés aux manifestes RIM
5. Repérer le claim qui trahirait un driver non conforme, et écrire la décision côté client : n'envoyer les données QU'APRÈS validation des deux preuves (VM puis GPU), nonce frais à chaque session

## Livrable attendu

Ton analyse : les 3 champs qui fondent la confiance (et pourquoi), le claim non conforme repéré, et la phrase « ce que cette attestation ne prouve pas »

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo — un lab qui ne se termine pas est un défaut, pas une fatalité.*
