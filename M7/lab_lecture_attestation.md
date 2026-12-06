# Lab · lire un rapport d'attestation (sur papier)

**academy IA by café crème · M7 · Sovereign Cloud** · *la preuve avant la promesse*

> **Leçon d'origine :** M7 · section « Confidential Computing » · leçon `s2l5`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : guidé**, chaque étape est décrite : tu suis, tu observes, tu comprends.

## Contexte

Aucun matériel TEE requis, et aucun lab ici ne prétend exécuter une enclave sur ton laptop : les formats de preuve sont publics, et savoir les LIRE est la compétence facturable. Les pièces sont ci-dessous, en reconstitution pédagogique (valeurs d'exemple, formats réels) : le rapport d'attestation AMD SEV-SNP d'une VM (sortie de snpguest, projet VirTEE), sa vérification côté client, et les jetons EAT/JWT NVIDIA de deux sessions (schéma de claims du service NRAS, RFC 9711, signés ES384, un jeton par GPU).

## Objectif

Savoir dire, pièces en main : ce que prouve ce rapport, ce que prouve ce token, ce qu'aucun des deux ne prouve, et à quel moment le client d'une API LLM confidentielle doit exiger ces preuves (avant d'envoyer la moindre donnée, nonce frais à l'appui).

## Étapes

1. Dans le rapport SEV-SNP : repérer MEASUREMENT (empreinte de lancement), REPORT_DATA (les 64 octets fournis par le demandeur, le nonce anti-rejeu), POLICY et la signature VCEK
2. Dérouler la chaîne de certificats ARK → ASK → VCEK (récupérée auprès du KDS AMD) et dire ce que chaque maillon certifie, puis les 2 vérifications snpguest : verify certs, verify attestation
3. Répondre par écrit : que prouve le nonce ? que prouve la signature ? que ne prouve PAS ce rapport (ex. la légalité de l'opérateur, le contenu de l'application) ?
4. Dans les jetons NVIDIA du lundi (un jeton détaché par GPU, iss = URL du service NRAS) : lire measres (résultat de comparaison des mesures), eat_nonce, hwmodel/ueid, secboot, dbgstat, et les claims x-nvidia-gpu-driver-version / x-nvidia-gpu-vbios-version comparés aux manifestes RIM
5. Dans la session du mercredi, repérer le claim qui trahit un driver non conforme alors que son numéro de version n'a pas changé, et écrire la décision côté client : n'envoyer les données QU'APRÈS validation des deux preuves (VM puis GPU), nonce frais à chaque session

## Les pièces à analyser

### Pièce 1 · le rapport SEV-SNP de la VM

Le client a tiré un nonce frais de 64 octets et l'a envoyé à la VM, qui demande son rapport au processeur. Format exact de la sortie de la version actuelle de snpguest ; valeurs d'exemple ; les champs inutiles au lab sont remplacés par […].

```text
# Côté VM (opérateur) : le nonce de 64 octets envoyé par le client devient REPORT_DATA
$ snpguest report attestation-report.bin request-file.bin

# Côté client : lecture du rapport reçu
$ snpguest display report attestation-report.bin
Attestation Report:

Version:                      3

Guest SVN:                    0

Guest Policy (0x30000):
  ABI Major:     0
  ABI Minor:     0
  SMT Allowed:   true
  Migrate MA:    false
  Debug Allowed: false
  Single Socket: false
  CXL Allowed:   false
  AEX 256 XTS:   false
  RAPL Allowed:  false
  Ciphertext hiding: false
  Page Swap Disable: false

[…]

VMPL:                         1

Signature Algorithm:          1

[…]

Report Data:
03 B9 68 9F 05 04 A2 D2 64 71 EA 91 2F 1B 86 FB
D2 8E A7 AE 13 EC A0 F2 AF 42 24 8D 06 66 6F 64
E6 6A 55 CA 3A 57 18 0B FB 30 D4 47 BD 53 86 D9
E0 92 30 EA A8 83 AC 61 F6 17 7B 6E 17 99 90 02

Measurement:
80 BF 53 D7 C2 AC 9A 86 9C AB C3 82 74 3E 11 0C
5A 7D 68 0E 32 22 1D 84 C1 CB E6 18 DC B3 97 5F
34 30 6F 9C 9A 45 D4 72 39 E5 DA 3C B0 77 E5 22

Host Data:
ED 89 78 30 19 92 CA BF A2 D7 28 38 F7 55 68 34
9E 03 D1 00 AC AB 47 51 51 49 15 08 A9 C8 82 F4

[…]

Reported TCB:

TCB Version:
  Microcode:   213
  SNP:         22
  TEE:         0
  Boot Loader: 4
  FMC:         None

[…]

Chip ID:
16 C6 D3 3A 9F 87 84 F7 29 B8 2A 6A 66 4E B4 CC
BB 3F 3D 6D B7 BF 85 76 02 09 9A 18 FB 2B 37 D9
77 49 ED A7 29 45 D3 3E 60 6B 4D CE C2 E4 B1 50
DE 16 A7 DB FC 48 D3 A7 3D 6D 64 24 00 08 3B E1

[…]

Signature:
  R:
D3 F7 10 C6 8A 9E F0 1D 7E 18 EF A2 D6 7D 76 5D
19 94 DD 3D CC 74 07 55 57 EC 70 16 46 0B 52 B7
BA B1 56 EB B1 C8 F9 33 08 25 BA E0 23 9A 8B D6
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00
  S:
04 7B CA 83 8B 79 DE 63 CD 94 3B EE 73 F4 98 8D
64 C3 EC 03 A1 4D CC 01 6F B3 39 6D 9E 1C 83 CE
7C F6 6E FC 6E 23 49 AE 88 7B AE 7A A2 1B 09 0E
00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
00 00 00 00 00 00 00 00
```

### Pièce 2 · la vérification, côté client

Le client récupère la chaîne de certificats AMD, vérifie la chaîne puis le rapport, et compare la mesure attendue et son propre nonce. Messages exacts de snpguest quand tout est conforme.

```text
# Côté client : la chaîne AMD vient du KDS (Key Distribution Service)
$ snpguest fetch ca pem ./certs-kds -r attestation-report.bin -e vcek
$ snpguest fetch vcek pem ./certs-kds attestation-report.bin
$ snpguest verify certs ./certs-kds
The AMD ARK was self-signed!
The AMD ASK was signed by the AMD ARK!
The VCEK was signed by the AMD ASK!

# Mesure attendue (publiée par l'opérateur) et nonce du client, comparés au rapport
$ snpguest verify attestation \
    --measurement 0x80bf53d7c2ac9a869cabc382743e110c5a7d680e32221d84c1cbe618dcb3975f34306f9c9a45d47239e5da3cb077e522 \
    --report-data 0x03b9689f0504a2d26471ea912f1b86fbd28ea7ae13eca0f2af42248d06666f64e66a55ca3a57180bfb30d447bd5386d9e09230eaa883ac61f6177b6e17999002 \
    ./certs-kds attestation-report.bin
Reported TCB Boot Loader from certificate matches the attestation report.
Reported TCB TEE from certificate matches the attestation report.
Reported TCB SNP from certificate matches the attestation report.
Reported TCB Microcode from certificate matches the attestation report.
Chip ID from certificate matches the attestation report.
VEK signed the Attestation Report!
Measurement verified successfully.
Report Data verified successfully.
```

### Pièce 3 · les jetons NVIDIA du lundi, un par GPU

Même VM, deux GPU H100 : le client demande leur attestation au service NRAS avec un nonce frais de 32 octets. Le service rend un jeton global et un jeton détaché par GPU, signés ES384. Charges utiles décodées : noms et structure des claims du format NVIDIA (version 3.0), valeurs d'exemple.

```text
# Nonce GPU envoyé par le client (32 octets) :
# 88cf1f07c74b558f9772d3302b206e9ac4f782a29dfbf4446daf42c879763cd3

# Jeton global (en-tête : "alg": "ES384"), charge utile décodée
{
  "sub": "NVIDIA-PLATFORM-ATTESTATION",
  "x-nvidia-ver": "3.0",
  "nbf": 1796029080,
  "iss": "https://nras.attestation.nvidia.com",
  "x-nvidia-overall-att-result": true,
  "submods": {
    "GPU-0": ["DIGEST", ["SHA-256", "a699870795d0523c0d5ea5dec750eed22fb37f9ab23e557bd8d05e1ab07a28fa"]],
    "GPU-1": ["DIGEST", ["SHA-256", "580a480a464851d2e2a1b9c0101bc26a99f61c7d16ed0369e7b3fab9fcd382a9"]]
  },
  "eat_nonce": "88cf1f07c74b558f9772d3302b206e9ac4f782a29dfbf4446daf42c879763cd3",
  "iat": 1796029200,
  "jti": "a1fd47cb-11df-47da-bea1-2237c696a22a",
  "exp": 1796032800
}

# Jeton détaché GPU-0 (en-tête : "alg": "ES384"), charge utile décodée
{
  "measres": "success",
  "x-nvidia-gpu-arch-check": true,
  "x-nvidia-gpu-driver-version": "570.172.08",
  "x-nvidia-gpu-vbios-version": "96.00.9F.00.01",
  "x-nvidia-gpu-attestation-report-cert-chain": {
    "x-nvidia-cert-expiration-date": "9999-12-31T23:59:59",
    "x-nvidia-cert-status": "valid",
    "x-nvidia-cert-ocsp-status": "good",
    "x-nvidia-cert-revocation-reason": null
  },
  "x-nvidia-gpu-attestation-report-cert-chain-fwid-match": true,
  "x-nvidia-gpu-attestation-report-parsed": true,
  "x-nvidia-gpu-attestation-report-nonce-match": true,
  "x-nvidia-gpu-attestation-report-signature-verified": true,
  "x-nvidia-gpu-driver-rim-fetched": true,
  "x-nvidia-gpu-driver-rim-schema-validated": true,
  "x-nvidia-gpu-driver-rim-cert-chain": {
    "x-nvidia-cert-expiration-date": "2027-08-19T03:10:39",
    "x-nvidia-cert-status": "valid",
    "x-nvidia-cert-ocsp-status": "good",
    "x-nvidia-cert-revocation-reason": null
  },
  "x-nvidia-gpu-driver-rim-signature-verified": true,
  "x-nvidia-gpu-driver-rim-version-match": true,
  "x-nvidia-gpu-driver-rim-measurements-available": true,
  "x-nvidia-gpu-vbios-rim-fetched": true,
  "x-nvidia-gpu-vbios-rim-schema-validated": true,
  "x-nvidia-gpu-vbios-rim-cert-chain": {
    "x-nvidia-cert-expiration-date": "2027-05-22T23:17:58",
    "x-nvidia-cert-status": "valid",
    "x-nvidia-cert-ocsp-status": "good",
    "x-nvidia-cert-revocation-reason": null
  },
  "x-nvidia-gpu-vbios-rim-version-match": true,
  "x-nvidia-gpu-vbios-rim-signature-verified": true,
  "x-nvidia-gpu-vbios-rim-measurements-available": true,
  "x-nvidia-gpu-vbios-index-no-conflict": true,
  "eat_nonce": "88cf1f07c74b558f9772d3302b206e9ac4f782a29dfbf4446daf42c879763cd3",
  "hwmodel": "GH100 A01 GSP BROM",
  "ueid": "348502628271964374759690239214722646073193558500",
  "oemid": "5703",
  "iss": "https://nras.attestation.nvidia.com",
  "nbf": 1796029080,
  "exp": 1796032800,
  "iat": 1796029200,
  "jti": "6d89c38c-9109-4c26-ac2d-29deeb7e20cd",
  "secboot": true,
  "dbgstat": "disabled"
}

# Jeton détaché GPU-1 : identique au GPU-0, sauf ueid et jti (un jeton par GPU)
```

### Pièce 4 · les jetons NVIDIA du mercredi, après une maintenance de l'opérateur

Nouvelle session, nouveau nonce. Le rapport SEV-SNP du mercredi est conforme (non reproduit). Extraits : seuls les claims utiles au lab sont montrés.

```text
# Nonce GPU envoyé par le client (32 octets) :
# d8a5c1bc67a79bd9315016886deaa484c7fe800a0be279eaddc2676c29a3051b

# Jeton global, extrait
{
  "x-nvidia-ver": "3.0",
  "iss": "https://nras.attestation.nvidia.com",
  "x-nvidia-overall-att-result": false,
  "eat_nonce": "d8a5c1bc67a79bd9315016886deaa484c7fe800a0be279eaddc2676c29a3051b",
  "iat": 1796202000
}

# Jeton détaché GPU-0, extrait (le GPU-1 donne le même résultat)
{
  "measres": "fail",
  "x-nvidia-gpu-arch-check": true,
  "x-nvidia-gpu-driver-version": "570.172.08",
  "x-nvidia-gpu-vbios-version": "96.00.9F.00.01",
  "x-nvidia-gpu-attestation-report-nonce-match": true,
  "x-nvidia-gpu-attestation-report-signature-verified": true,
  "x-nvidia-gpu-driver-rim-fetched": true,
  "x-nvidia-gpu-driver-rim-signature-verified": true,
  "x-nvidia-gpu-driver-rim-version-match": true,
  "x-nvidia-gpu-driver-rim-measurements-available": true,
  "x-nvidia-gpu-vbios-rim-version-match": true,
  "eat_nonce": "d8a5c1bc67a79bd9315016886deaa484c7fe800a0be279eaddc2676c29a3051b",
  "hwmodel": "GH100 A01 GSP BROM",
  "iss": "https://nras.attestation.nvidia.com",
  "iat": 1796202000
}
```

## Livrable attendu

Ton analyse : les 3 champs qui fondent la confiance (et pourquoi), le claim non conforme repéré, et la phrase « ce que cette attestation ne prouve pas »

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
