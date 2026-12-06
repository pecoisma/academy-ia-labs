# Lab · le cluster souverain sous kind (0 €)

**academy IA by café crème · M7 · Sovereign Cloud** · *la preuve avant la promesse*

> **Leçon d'origine :** M7 · section « Déploiement Sécurisé » · leçon `s3l3`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Tout le hardening se pratique en local, kind ou minikube, zéro euro, aucun matériel TEE requis. Tu rejoues la rédemption de Karim sur ton laptop : couper l'egress, durcir les pods, prouver par les journaux. Avec un moment pédagogique volontaire : constater qu'une NetworkPolicy « appliquée » ne bloque RIEN tant qu'aucun CNI ne l'implémente.

## Objectif

Un cluster kind durci de bout en bout : default-deny egress effectif (testé), namespace en PSS restricted (rejet constaté puis corrigé), audit apiserver actif, et la preuve « qui a lu le Secret » retrouvée dans le log.

## Étapes

1. Créer le cluster kind avec networking.disableDefaultCNI: true, appliquer le default-deny egress, puis CONSTATER qu'un curl vers l'extérieur passe encore, la policy est là, le CNI qui l'implémente n'y est pas
2. Installer Calico ou Cilium, re-tester : l'egress externe échoue, puis appliquer l'autorisation vers le seul endpoint LLM interne et vérifier que LUI répond
3. Labéliser le namespace pod-security.kubernetes.io/enforce: restricted, déployer un pod non conforme, lire le message de rejet, corriger le manifeste (runAsNonRoot, allowPrivilegeEscalation: false, drop ALL, seccompProfile)
4. Créer le Role/RoleBinding minimal du service account, puis vérifier avec kubectl auth can-i que la lecture des Secrets est bien refusée
5. Activer l'audit : patcher le control plane kind pour lancer l'apiserver avec --audit-policy-file (policy minimale « tout en Metadata »), lire un Secret, puis RETROUVER dans le log qui l'a lu, quand, la preuve exigée par le juridique

## Livrable attendu

Ton compte-rendu : le test egress avant/après CNI, le message de rejet PSS corrigé, et la ligne d'audit « qui a lu le Secret » recopiée

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
