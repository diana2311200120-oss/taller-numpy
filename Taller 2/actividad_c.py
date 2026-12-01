import numpy as np
from tqdm import tqdm

def main():
    num_matrices = 100
    dimension = 200

    rng = np.random.default_rng(seed=42)
    matrices = [rng.random((dimension, dimension)) for _ in range(num_matrices)]

    total_operaciones = (num_matrices * (num_matrices - 1)) // 2

    resultados = []
    with tqdm(total=total_operaciones, desc="Multiplicando matrices") as barra:
        for i in range(num_matrices):
            for j in range(i + 1, num_matrices):
                producto = np.dot(matrices[i], matrices[j])
                resultados.append(producto)
                barra.update(1)

    print(f"Completadas {len(resultados)} multiplicaciones matriciales con éxito.")

if __name__ == "__main__":
    main()