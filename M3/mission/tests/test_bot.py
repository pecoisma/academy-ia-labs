"""academy IA by café crème · M3 · kit de mission · les tests disent ce que le bot doit faire.

De fausses instances EC2 (moto), sans compte cloud ni frais : pip install "moto[ec2]" pytest pyyaml boto3
Lancement depuis le dossier mission : python -m pytest -q
"""
import datetime as dt
import os
import sys

import boto3
import pytest
from moto import mock_aws

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bot  # noqa: E402

CONFIG = bot.charger_config(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'config.yaml'))
NUIT = dt.datetime(2026, 12, 7, 22, 0, tzinfo=dt.timezone.utc)   # un lundi soir, dans la fenêtre d'action
INACTIVE = {'utilisation_pct': 0.0, 'depuis_minutes': 47, 'process_actifs': 0}
LENTE = {'utilisation_pct': 3.0, 'depuis_minutes': 120, 'process_actifs': 1}


def instance(tags=None, age_heures=10):
    return {'id': 'i-test', 'type': 'g5.xlarge', 'lancement': NUIT - dt.timedelta(hours=age_heures), 'tags': tags or {}}


def test_tag_donotstop_exclut():
    assert bot.decider(instance({'DoNotStop': 'true'}), INACTIVE, CONFIG, NUIT)[0] == 'exclure'


def test_tag_shutdown_no_exclut():
    assert bot.decider(instance({'ShutdownEligibility': 'no'}), INACTIVE, CONFIG, NUIT)[0] == 'exclure'


def test_zombie_arrete():
    assert bot.decider(instance(), INACTIVE, CONFIG, NUIT)[0] == 'arreter'


def test_job_lent_garde():
    assert bot.decider(instance(), LENTE, CONFIG, NUIT)[0] == 'garder'


def test_instance_recente_gardee():
    assert bot.decider(instance(age_heures=1), INACTIVE, CONFIG, NUIT)[0] == 'garder'


def test_hors_fenetre_garde():
    midi = dt.datetime(2026, 12, 7, 12, 0, tzinfo=dt.timezone.utc)
    assert bot.decider(instance(), INACTIVE, CONFIG, midi)[0] == 'garder'


@mock_aws
def test_dry_run_ne_coupe_rien_et_jamais_terminate(monkeypatch):
    ec2 = boto3.client('ec2', region_name='eu-west-3')
    ami = ec2.describe_images()['Images'][0]['ImageId']
    ec2.run_instances(ImageId=ami, InstanceType='g5.xlarge', MinCount=1, MaxCount=1)
    appels = []
    monkeypatch.setattr(ec2, 'terminate_instances', lambda **k: appels.append('terminate'))
    # un soir de semaine, dans la fenêtre d'action, au moins deux heures après le lancement
    soir = dt.datetime.now(dt.timezone.utc).replace(hour=22, minute=0, second=0, microsecond=0) + dt.timedelta(days=1)
    while soir.weekday() > 4:
        soir += dt.timedelta(days=1)
    decisions = bot.tourner(ec2, mesurer=lambda i: INACTIVE, config=CONFIG, confirme=False, maintenant=soir)
    etats = [i['State']['Name'] for r in ec2.describe_instances()['Reservations'] for i in r['Instances']]
    assert list(decisions.values()) == ['arreter'], 'cette instance est un zombie : le bot doit décider de l’arrêter'
    assert etats == ['running'], 'en dry-run, aucune instance ne doit être réellement arrêtée'
    assert 'terminate' not in appels, 'jamais terminate'
