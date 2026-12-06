"""academy IA by café crème · M3 · kit de mission · Auto-Killer Bot (squelette).

Détecter, alerter, arrêter, sans jamais tuer un job légitime. Le bot sait déjà lister les instances GPU et
journaliser ; à toi d'écrire la décision et l'action, en respectant config.yaml. Les tests (tests/test_bot.py)
disent ce que le bot doit faire : lance-les jusqu'à ce qu'ils passent tous.

Lancement : python bot.py            (dry-run, rien n'est arrêté)
            python bot.py --confirmer (mode réel, seulement si config.yaml dit mode: reel)
"""
import argparse
import datetime as dt
import logging

import boto3
import yaml

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s')
LOG = logging.getLogger('auto-killer')
FAMILLES_GPU = ('g4dn.', 'g5.', 'g6.', 'g6e.', 'p3.', 'p4d.', 'p5.')


def charger_config(chemin='config.yaml'):
    with open(chemin, encoding='utf-8') as f:
        return yaml.safe_load(f)


def lister_instances_gpu(ec2):
    """Les instances GPU en marche, avec leurs tags et leur date de lancement."""
    instances = []
    for page in ec2.get_paginator('describe_instances').paginate(
            Filters=[{'Name': 'instance-state-name', 'Values': ['running']}]):
        for reservation in page['Reservations']:
            for i in reservation['Instances']:
                if i['InstanceType'].startswith(FAMILLES_GPU):
                    instances.append({'id': i['InstanceId'], 'type': i['InstanceType'], 'lancement': i['LaunchTime'],
                                      'tags': {t['Key']: t['Value'] for t in i.get('Tags', [])}})
    return instances


def decider(instance, mesure, config, maintenant):
    """Renvoie (decision, raison), avec decision dans {'garder', 'exclure', 'arreter'}.

    mesure = {'utilisation_pct': float, 'depuis_minutes': float, 'process_actifs': int}
    TODO, dans cet ordre :
      1. les tags d'exclusion de config.yaml           → ('exclure', 'tag …')
      2. l'âge minimal de l'instance                    → ('garder', 'trop récente')
      3. la fenêtre horaire                             → ('garder', 'hors fenêtre')
      4. la règle utilisation / durée / process actifs  → ('arreter', '…') ou ('garder', '…')
    """
    raise NotImplementedError('à écrire : la décision et ses garde-fous')


def alerter(instance, raison, config):
    """TODO : envoyer l'alerte (Slack ou e-mail) avec le délai de grâce, le coût évité et le tag qui annule."""
    LOG.info('[ALERTE] %s : %s (arrêt dans %s min, sauf tag DoNotStop=true)', instance['id'], raison,
             config['grace_minutes'])


def agir(ec2, instance, config, confirme):
    """Arrêter (stop, jamais terminate), en dry-run tant que le mode réel n'est pas confirmé.

    TODO : en dry-run, appeler stop_instances avec DryRun=True (le droit est vérifié, rien n'est coupé),
    attraper l'erreur DryRunOperation et journaliser « AURAIT ARRÊTÉ ». En réel : stop_instances, sans DryRun.
    """
    raise NotImplementedError("à écrire : l'action, prudente")


def tourner(ec2, mesurer, config, confirme=False, maintenant=None):
    """Un passage complet ; mesurer(instance) fournit l'utilisation GPU et les process (nvidia-smi, CloudWatch…)."""
    maintenant = maintenant or dt.datetime.now(dt.timezone.utc)
    decisions = {}
    for instance in lister_instances_gpu(ec2):
        decision, raison = decider(instance, mesurer(instance), config, maintenant)
        decisions[instance['id']] = decision
        LOG.info('[%s] %s (%s) : %s', decision.upper(), instance['id'], instance['type'], raison)
        if decision == 'arreter':
            alerter(instance, raison, config)
            agir(ec2, instance, config, confirme)
    return decisions


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--confirmer', action='store_true')
    args = p.parse_args()
    cfg = charger_config()
    reel = args.confirmer and cfg.get('mode') == 'reel'
    LOG.info('Mode : %s', 'RÉEL' if reel else 'dry-run')
    # TODO : brancher ta vraie mesure (nvidia-smi via SSM, ou une métrique CloudWatch personnalisée)
    tourner(boto3.client('ec2'), mesurer=lambda i: {'utilisation_pct': 100.0, 'depuis_minutes': 0, 'process_actifs': 1},
            config=cfg, confirme=reel)
