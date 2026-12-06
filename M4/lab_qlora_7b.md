# GPU LAB · fine-tuner un 7B en QLoRA

**academy IA by café crème · M4 · LLM Engineering** · *la preuve avant la promesse*

> **Leçon d'origine :** M4 · section « Efficient Fine-Tuning » · leçon `s2l8`.
> Garde la leçon ouverte à côté : elle porte le contexte pédagogique complet, ce document est ton support d'exécution.
>
> **Niveau : semi-guidé**, le but et les repères sont donnés : le chemin, c'est à toi de le trouver.

## Contexte

Le fine-tuning efficient ne se comprend qu'en le faisant. Tu vas lancer un vrai run QLoRA sur Mistral 7B, mesurer la VRAM consommée, et chiffrer le coût, la stratégie « apporte ton cloud », du T4 gratuit à l'A100 à la demande.

## Objectif

Fine-tuner mistralai/Mistral-7B-v0.3 en QLoRA (BitsAndBytesConfig NF4 → prepare_model_for_kbit_training → LoraConfig/get_peft_model → SFTTrainer) sur un petit dataset de ton juridique, en relevant la VRAM réelle, la durée et le coût du run.

## Étapes

1. Choisir l'environnement : Colab (T4 16 Go, gratuit) pour un petit run, ou une A100 louée en BYO cloud (RunPod ~1,39 à 1,49 $/h ; Vast dès ~0,5 $/h)
2. Charger Mistral-7B-v0.3 en 4-bit NF4 (bnb_4bit_quant_type='nf4', double quant), puis prepare_model_for_kbit_training
3. Envelopper en LoRA (get_peft_model + LoraConfig) et lancer SFTTrainer sur un dataset de ton/format juridique
4. Surveiller la VRAM : un QLoRA de 7B doit tenir dans ~8 à 13 Go (poids 4-bit ~5 Go), vérifier que ça colle
5. Chiffrer : ~2 à 5 h sur A100 → souvent < 5 $, ~15 à 20 $ grand max si essais multiples (prix mi-2026, à revérifier avant tout engagement)

## Livrable attendu

Ton compte-rendu : l'environnement choisi, la VRAM observée, la durée et le coût estimé du run

---

*Un souci avec ce lab (lien mort, étape ambiguë, résultat impossible à reproduire) ? Ouvre une issue sur ce repo : un lab qui ne se termine pas est un défaut, pas une fatalité.*
