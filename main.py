import os
from api import (cargar_datos, filtrar, calcular_mediana, resultado)
from ui import (capturar_datos_usuario, mostrar_tabla)

"""
consultar datos edáficos desde un CSV.
Permite filtrar por Departamento, Municipio, Cultivo y N registros,
y muestra una tabla con la información filtrada y las medianas de pH, P y K.

"""

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def main():
    # Ruta al CSV de datos
    ruta_archivo = os.path.join(BASE_DIR, "data", "resultado_laboratorio_suelo.csv")
    datos = cargar_datos(ruta_archivo)

    criterios = capturar_datos_usuario()
    
    registros = filtrar(
        datos,
        criterios["Departamento"],
        criterios["Municipio"],
        criterios["Cultivo"],
        criterios["N"]
    )

    medianas = calcular_mediana(registros)

    resultados = resultado(registros, medianas)

    mostrar_tabla(registros, resultados)


if __name__ == "__main__":
    main()
