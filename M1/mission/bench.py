# academy IA by café crème · M1 · kit de mission
# Banc de mesure, prêt à l'emploi : mêmes matrices pour toutes les versions, échauffement écarté, médiane de 10
# exécutions, exactitude contrôlée contre une référence en float64. Ton travail est dans les deux fichiers .cu.
# Usage, sur Colab avec un GPU T4 : !python bench.py 256 1024 4096
import os, subprocess, sys, statistics, time
import numpy as np

TAILLES = [int(x) for x in sys.argv[1:]] or [256, 1024, 4096]
TOLERANCE = 1e-3   # écart relatif maximal accepté (float32) : à justifier dans ton rapport
VERSIONS = {'naif': ['nvcc', '-O2', '-arch=native', 'matmul_naif.cu', '-o', 'matmul_naif'],
            'tuile': ['nvcc', '-O2', '-arch=native', '-DTUILE=16', 'matmul_tuile.cu', '-o', 'matmul_tuile']}

def configuration():
    gpu = subprocess.run(['nvidia-smi', '--query-gpu=name,memory.total,driver_version', '--format=csv,noheader'],
                         capture_output=True, text=True).stdout.strip()
    nvcc = subprocess.run(['nvcc', '--version'], capture_output=True, text=True).stdout.strip().splitlines()[-1]
    print(f'GPU : {gpu}\nCUDA : {nvcc}\nNumPy : {np.__version__}\n')

def mediane_cpu(A, B):
    A @ B                                        # échauffement
    temps = []
    for _ in range(10):
        t0 = time.perf_counter(); A @ B; temps.append((time.perf_counter() - t0) * 1000)
    return temps

def ecart_relatif(C, ref):
    return float(np.max(np.abs(C.astype(np.float64) - ref)) / np.max(np.abs(ref)))

configuration()
for nom, cmd in VERSIONS.items():
    subprocess.run(cmd, check=True)
print(f"{'N':>6} {'version':<10} {'médiane':>12} {'min':>10} {'max':>10} {'écart rel.':>11}  exact ?")
for n in TAILLES:
    rng = np.random.default_rng(42)
    A = rng.random((n, n), dtype=np.float32); B = rng.random((n, n), dtype=np.float32)
    A.tofile('A.bin'); B.tofile('B.bin')
    ref = A.astype(np.float64) @ B.astype(np.float64)
    t = mediane_cpu(A, B)
    e = ecart_relatif(A @ B, ref)
    print(f"{n:>6} {'CPU NumPy':<10} {statistics.median(t):>9.3f} ms {min(t):>7.3f} ms {max(t):>7.3f} ms {e:>11.1e}  {'oui' if e <= TOLERANCE else 'NON'}")
    for nom in VERSIONS:
        sortie = subprocess.run([f'./matmul_{nom}', str(n)], capture_output=True, text=True)
        if sortie.returncode != 0:
            print(f"{n:>6} {nom:<10} échec : {sortie.stderr.strip()}"); continue
        t = [float(l.split()[1]) for l in sortie.stdout.splitlines() if l.startswith('temps_ms')]
        C = np.fromfile(f'C_{nom}.bin', dtype=np.float32).reshape(n, n)
        e = ecart_relatif(C, ref)
        print(f"{n:>6} {nom:<10} {statistics.median(t):>9.3f} ms {min(t):>7.3f} ms {max(t):>7.3f} ms {e:>11.1e}  {'oui' if e <= TOLERANCE else 'NON'}")
print('\nTemps GPU : kernel seul, entre deux événements CUDA, transferts exclus. Médiane de 10 exécutions après un échauffement.')
