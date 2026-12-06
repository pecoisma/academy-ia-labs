"""academy IA by café crème · M4 · kit de mission · fine-tuning QLoRA du ton juridique.

Le fine-tuning porte le TON et le FORMAT ; l'exactitude des articles viendra du RAG (dossier rag/), jamais d'ici.
Stack mi-2026 : transformers v5.x, peft, trl, bitsandbytes (re-vérifie les signatures le jour où tu lances).
Colab, GPU T4 : ça tient (poids NF4 ~3,5 à 5 Go, entraînement ~8 à 13 Go). Les TODO sont à toi.
"""
import torch
from datasets import load_dataset
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer

# ---------------------------------------------------------------- paramètres (datés et justifiés dans le README)
MODELE = 'mistralai/Mistral-7B-v0.3'      # Apache 2.0
DONNEES = 'donnees_ton_juridique.jsonl'    # une ligne = {"text": "### Question\n…\n### Réponse\n…"}
SORTIE = 'mistral-juridique-adapters'
RANG, ALPHA, DROPOUT = 8, 32, 0.05         # alpha = 2 × r, posé explicitement (le défaut de LoraConfig est 8)
TAUX_APPRENTISSAGE = None                  # TODO : l'ordre de grandeur du papier QLoRA pour un 7B, et pourquoi
EPOQUES = 1
GRAINE = 42

# ---------------------------------------------------------------- 1. quantization 4 bits
bnb = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type=None,              # TODO : le type de QLoRA (le défaut de bitsandbytes n'est pas le bon)
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.bfloat16,
)

# ---------------------------------------------------------------- 2. modèle et tokenizer
tok = AutoTokenizer.from_pretrained(MODELE)
if tok.pad_token is None:
    tok.pad_token = tok.eos_token
modele = AutoModelForCausalLM.from_pretrained(MODELE, quantization_config=bnb, device_map='auto')

# ---------------------------------------------------------------- 3. préparer, PUIS ajouter LoRA (l'ordre compte)
# TODO : préparer le modèle quantifié pour l'entraînement, puis l'envelopper avec LoraConfig et get_peft_model
lora = LoraConfig(r=RANG, lora_alpha=ALPHA, lora_dropout=DROPOUT, bias='none', task_type='CAUSAL_LM')
# modele = ...
# modele = ...
# modele.print_trainable_parameters()      # tu dois retrouver ~3,4 millions pour r = 8 sur q_proj et v_proj

# ---------------------------------------------------------------- 4. données : un jeu de test à part, toujours
ds = load_dataset('json', data_files=DONNEES, split='train')
ds = ds.train_test_split(test_size=0.1, seed=GRAINE)

# ---------------------------------------------------------------- 5. entraînement
cfg = SFTConfig(output_dir=SORTIE, num_train_epochs=EPOQUES, learning_rate=TAUX_APPRENTISSAGE,
                per_device_train_batch_size=1, gradient_accumulation_steps=8, logging_steps=10,
                seed=GRAINE)
entraineur = SFTTrainer(model=modele, args=cfg, train_dataset=ds['train'], eval_dataset=ds['test'])
entraineur.train()
print(entraineur.evaluate())                # la perte sur des exemples jamais vus

# ---------------------------------------------------------------- 6. on ne garde que les adaptateurs (quelques Mo)
modele.save_pretrained(SORTIE)
print('VRAM maximale :', round(torch.cuda.max_memory_allocated() / 1e9, 1), 'Go')   # à reporter dans le README
