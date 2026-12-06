# academy IA by café crème · M2 · kit de mission
# Image GPU multi-stage : on installe dans la première étape, on n'emporte que le nécessaire dans la seconde.
# Base « runtime », pas « devel » : aucun compilateur en production. Tag exact à vérifier le jour J
# sur hub.docker.com/r/nvidia/cuda, puis à épingler (jamais latest).
ARG BASE=nvidia/cuda:13.0.0-runtime-ubuntu24.04

FROM ${BASE} AS construction
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-venv \
 && rm -rf /var/lib/apt/lists/*
RUN python3 -m venv /opt/venv
ENV PATH=/opt/venv/bin:$PATH
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

FROM ${BASE}
RUN apt-get update && apt-get install -y --no-install-recommends python3 \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --create-home --uid 10001 service
COPY --from=construction /opt/venv /opt/venv
COPY app/ /app/
ENV PATH=/opt/venv/bin:$PATH PYTHONUNBUFFERED=1
USER service
WORKDIR /app
EXPOSE 8000
# Les poids du modèle ne sont pas dans l'image : ils se montent en volume ou se téléchargent au démarrage.
# TODO : la commande de ton serveur (Triton, vLLM…), qui écoute sur 0.0.0.0:8000 et expose /health et /metrics
CMD ["python3", "serveur.py"]
