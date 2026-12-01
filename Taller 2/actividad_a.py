import time
import numpy as np
from PIL import Image
import os

def main():
    inicio = time.perf_counter()

    # 1. Cargar la imagen y convertirla a un array de NumPy
    ruta_imagen = "data/cria-leopardo-nieves.png"
    img = Image.open(ruta_imagen).convert("RGB")
    arr = np.array(img)

    # Aplanar la imagen a una lista de píxeles (N_pixeles, 3)
    pixeles = arr.reshape(-1, 3)

    # Obtener colores únicos y sus frecuencias usando solo NumPy
    colores_unicos, conteos = np.unique(pixeles, axis=0, return_counts=True)

    # Ordenar de mayor a menor frecuencia
    indices_ordenados = np.argsort(-conteos)
    top_10_colores = colores_unicos[indices_ordenados[:10]]
    top_10_conteos = conteos[indices_ordenados[:10]]

    # 1. Color RGB más frecuente
    color_mas_frecuente = top_10_colores[0]
    print(f"Color RGB más frecuente: {tuple(int(c) for c in color_mas_frecuente)} "
          f"(aparece {top_10_conteos[0]} veces)")

    # 2. Reemplazar el Top 10 de colores más frecuentes por azul (0, 0, 255)
    mascara_top10 = np.any(np.all(pixeles[:, None, :] == top_10_colores[None, :, :], axis=2), axis=1)

    pixeles_modificados = pixeles.copy()
    pixeles_modificados[mascara_top10] = [0, 0, 255]

    # Reconstruir la imagen y guardarla
    arr_modificado = pixeles_modificados.reshape(arr.shape)
    os.makedirs("output", exist_ok=True)
    Image.fromarray(arr_modificado).save("output/leopardo_modificado.png")

    fin = time.perf_counter()
    print(f"Tiempo total de ejecución: {fin - inicio:.4f} segundos")

if __name__ == "__main__":
    main()