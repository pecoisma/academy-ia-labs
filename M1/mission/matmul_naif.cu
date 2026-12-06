// academy IA by café crème · M1 · kit de mission
// Multiplication de matrices carrées N × N, version naïve : un thread calcule un élément de C.
// Compilation : nvcc -O2 -arch=native matmul_naif.cu -o matmul_naif
// Exécution   : ./matmul_naif N [taille_de_bloc]   (lit A.bin et B.bin, écrit C_naif.bin, affiche les temps)
// bench.py fait tout cela pour toi : ton travail est dans le kernel, aux deux TODO.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cuda_runtime.h>

#define CUDA_CHECK(appel) do { cudaError_t e = (appel); if (e != cudaSuccess) {                 \
    fprintf(stderr, "Erreur CUDA %s:%d : %s\n", __FILE__, __LINE__, cudaGetErrorString(e)); \
    exit(1); } } while (0)

__global__ void matmul_naif(const float *A, const float *B, float *C, int n) {
    // TODO 1 : la ligne et la colonne de l'élément de C calculé par ce thread
    //          (blockIdx, blockDim et threadIdx, en y pour la ligne, en x pour la colonne)
    int ligne = 0;
    int col = 0;
    // TODO 2 : le garde-fou, pour les threads qui tombent hors de la matrice quand N n'est pas
    //          un multiple de la taille de bloc
    float somme = 0.0f;
    for (int k = 0; k < n; ++k) somme += A[ligne * n + k] * B[k * n + col];
    C[ligne * n + col] = somme;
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
    int bloc = argc > 2 ? atoi(argv[2]) : 16;
    size_t nb = (size_t)n * n, octets = nb * sizeof(float);
    std::vector<float> A = lire("A.bin", nb), B = lire("B.bin", nb), C(nb);
    float *dA, *dB, *dC;
    CUDA_CHECK(cudaMalloc(&dA, octets)); CUDA_CHECK(cudaMalloc(&dB, octets)); CUDA_CHECK(cudaMalloc(&dC, octets));
    CUDA_CHECK(cudaMemcpy(dA, A.data(), octets, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(dB, B.data(), octets, cudaMemcpyHostToDevice));
    dim3 threads(bloc, bloc);
    dim3 blocs((n + bloc - 1) / bloc, (n + bloc - 1) / bloc);
    matmul_naif<<<blocs, threads>>>(dA, dB, dC, n);          // échauffement, non mesuré
    CUDA_CHECK(cudaGetLastError()); CUDA_CHECK(cudaDeviceSynchronize());
    cudaEvent_t debut, fin;
    CUDA_CHECK(cudaEventCreate(&debut)); CUDA_CHECK(cudaEventCreate(&fin));
    for (int r = 0; r < 10; ++r) {                            // 10 mesures du kernel seul (transferts exclus)
        CUDA_CHECK(cudaEventRecord(debut));
        matmul_naif<<<blocs, threads>>>(dA, dB, dC, n);
        CUDA_CHECK(cudaEventRecord(fin));
        CUDA_CHECK(cudaEventSynchronize(fin));
        CUDA_CHECK(cudaGetLastError());
        float ms = 0.0f; CUDA_CHECK(cudaEventElapsedTime(&ms, debut, fin));
        printf("temps_ms %.4f\n", ms);
    }
    CUDA_CHECK(cudaMemcpy(C.data(), dC, octets, cudaMemcpyDeviceToHost));
    FILE *f = fopen("C_naif.bin", "wb"); fwrite(C.data(), sizeof(float), nb, f); fclose(f);
    cudaFree(dA); cudaFree(dB); cudaFree(dC);
    return 0;
}
