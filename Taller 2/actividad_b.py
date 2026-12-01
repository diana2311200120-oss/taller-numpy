import numpy as np

def main():
    ruta_entrada = "data/cierres.csv"
    ruta_salida = "data/cierre_aceptable.csv"

    try:
        datos = np.loadtxt(ruta_entrada, delimiter=",")
    except ValueError:
        datos = np.loadtxt(ruta_entrada, delimiter=",", skiprows=1)

    datos_recortados = np.clip(datos, 95.0, 105.0)
    datos_redondeados = np.rint(datos_recortados * 100) / 100.0

    np.savetxt(ruta_salida, datos_redondeados, delimiter=",", fmt="%.2f")
    print(f"Fichero generado correctamente en: {ruta_salida}")

if __name__ == "__main__":
    main()