// academy IA by café crème · M1 · kit de mission
// Multiplication de matrices carrées N × N, version tuilée : chaque block charge des tuiles TUILE × TUILE de A et
// de B en mémoire partagée et les réutilise TUILE fois, au lieu de relire la VRAM à chaque multiplication.
// Compilation : nvcc -O2 -arch=native -DTUILE=16 matmul_tuile.cu -o matmul_tuile
// Exécution   : ./matmul_tuile N   (lit A.bin et B.bin, écrit C_tuile.bin, affiche les temps)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cuda_runtime.h>

#ifndef TUILE
#define TUILE 16
#endif

#define CUDA_CHECK(appel) do { cudaError_t e = (appel); if (e != cudaSuccess) {                 \
    fprintf(stderr, "Erreur CUDA %s:%d : %s\n", __FILE__, __LINE__, cudaGetErrorString(e)); \
    exit(1); } } while (0)

__global__ void matmul_tuile(const float *A, const float *B, float *C, int n) {
    __shared__ float As[TUILE][TUILE];
    __shared__ float Bs[TUILE][TUILE];
    int ligne = blockIdx.y * TUILE + threadIdx.y;
    int col = blockIdx.x * TUILE + threadIdx.x;
    float somme = 0.0f;
    for (int t = 0; t < (n + TUILE - 1) / TUILE; ++t) {
        // TODO 1 : charger dans As[threadIdx.y][threadIdx.x] l'élément de A en (ligne, t * TUILE + threadIdx.x),
        //          ou 0 s'il tombe hors de la matrice
        // TODO 2 : charger dans Bs[threadIdx.y][threadIdx.x] l'élément de B en (t * TUILE + threadIdx.y, col),
        //          ou 0 s'il tombe hors de la matrice
        // TODO 3 : attendre que toute la tuile soit chargée avant de calculer
        for (int k = 0; k < TUILE; ++k) somme += As[threadIdx.y][k] * Bs[k][threadIdx.x];
        // TODO 4 : attendre que tout le block ait fini de lire la tuile avant de la remplacer
    }
    if (ligne < n && col < n) C[ligne * n + col] = somme;
}

static std::vector<float> lire(const char *nom, size_t nb) {
    std::vector<float> v(nb);
    FILE *f = fopen(nom, "rb");
    if (!f || fread(v.data(), sizeof(float), nb, f) != nb) { fprintf(stderr, "Lecture impossible : %s\n", nom); exit(1); }
    fclose(f);
    return v;
}

int main(int argc, char **argv) {
    int n = argc > 1 ? atoi(argv[1]) : 1024;
    size_t nb = (size_t)n * n, octets = nb * sizeof(float);
    std::vector<float> A = lire("A.bin", nb), B = lire("B.bin", nb), C(nb);
    float *dA, *dB, *dC;
    CUDA_CHECK(cudaMalloc(&dA, octets)); CUDA_CHECK(cudaMalloc(&dB, octets)); CUDA_CHECK(cudaMalloc(&dC, octets));
    CUDA_CHECK(cudaMemcpy(dA, A.data(), octets, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(dB, B.data(), octets, cudaMemcpyHostToDevice));
    dim3 threads(TUILE, TUILE);
    dim3 blocs((n + TUILE - 1) / TUILE, (n + TUILE - 1) / TUILE);
    matmul_tuile<<<blocs, threads>>>(dA, dB, dC, n);         // échauffement, non mesuré
    CUDA_CHECK(cudaGetLastError()); CUDA_CHECK(cudaDeviceSynchronize());
    cudaEvent_t debut, fin;
    CUDA_CHECK(cudaEventCreate(&debut)); CUDA_CHECK(cudaEventCreate(&fin));
    for (int r = 0; r < 10; ++r) {
        CUDA_CHECK(cudaEventRecord(debut));
        matmul_tuile<<<blocs, threads>>>(dA, dB, dC, n);
        CUDA_CHECK(cudaEventRecord(fin));
        CUDA_CHECK(cudaEventSynchronize(fin));
        CUDA_CHECK(cudaGetLastError());
        float ms = 0.0f; CUDA_CHECK(cudaEventElapsedTime(&ms, debut, fin));
        printf("temps_ms %.4f\n", ms);
    }
    CUDA_CHECK(cudaMemcpy(C.data(), dC, octets, cudaMemcpyDeviceToHost));
    FILE *f = fopen("C_tuile.bin", "wb"); fwrite(C.data(), sizeof(float), nb, f); fclose(f);
    cudaFree(dA); cudaFree(dB); cudaFree(dC);
    return 0;
}
