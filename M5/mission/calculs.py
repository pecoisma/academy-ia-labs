"""academy IA by café crème · M5 · kit de mission · les calculs du rapport, en squelette.

Chaque fonction se teste à la main avant de l'appliquer aux artefacts. Garde les unités dans les noms.
"""

N_PARAMS = 7e9          # paramètres du modèle (7B)
SEQ = 2048              # longueur de séquence
N_GPU = 4               # 2 nœuds × 2 GPU
PIC_FLOPS = 989e12      # H100, BF16 dense
OBJECTIF_TOKENS = 20e9


def tokens_par_s(samples_par_s, seq=SEQ):
    """Débit en tokens/s à partir d'un débit en séquences/s (RunningAvgSamplesPerSec est global)."""
    raise NotImplementedError


def mfu(tokens_par_s_par_gpu, n_params=N_PARAMS, pic=PIC_FLOPS):
    """Model FLOPs Utilization : FLOPs utiles par seconde (≈ 6 × N par token) rapportés au pic du GPU."""
    raise NotImplementedError


def efficacite_scaling(tokens_par_s_agrege, n_gpu, reference_par_gpu):
    """Débit agrégé rapporté à n_gpu fois le débit de référence étiqueté."""
    raise NotImplementedError


def duree_restante_h(tokens_restants, tokens_par_s_agrege):
    raise NotImplementedError


def cout_usd(gpu_heures, prix_bas, prix_haut):
    """Une fourchette, jamais un chiffre nu : renvoie (bas, haut)."""
    raise NotImplementedError


if __name__ == '__main__':
    # TODO : tes lectures, avec la ligne d'artefact d'où vient chaque nombre
    pass
