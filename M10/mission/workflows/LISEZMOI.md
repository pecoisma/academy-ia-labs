# Les graphes de départ · format API de ComfyUI

- `keyframe_base_api.json` : le graphe canonique d'une image (modèle, prompts, latent, KSampler, décodage, sauvegarde),
  seed notée dans le KSampler.
- `keyframe_controlnet_api.json` : le même, avec un ControlNet (nœuds natifs `ControlNetLoader` et
  `ControlNetApplyAdvanced`) qui impose la structure d'une carte de profondeur ou de pose.

À adapter le jour J : noms exacts de tes fichiers de modèles (`ckpt_name`, `control_net_name`) et de ta carte
(`LoadImage`). Les graphes s'envoient à un ComfyUI local par son API (`POST /prompt`) ou se reconstruisent dans
l'interface.

**La référence de personnage (IP-Adapter)** s'ajoute avec le paquet de nœuds communautaire ComfyUI_IPAdapter_plus :
un chargeur d'IP-Adapter branché sur le modèle, puis le nœud IP-Adapter qui reçoit ton image de référence et son
poids, avant le KSampler. Vérifie les noms et les entrées des nœuds dans la version que tu installes, et note-la.

Chaque image que tu gardes : enregistre son PNG (le graphe est dans ses métadonnées) et le JSON du graphe, avec la seed.
