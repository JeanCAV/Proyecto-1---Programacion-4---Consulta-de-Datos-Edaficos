from tabulate import tabulate

def mostrar_tabla(registros, medianas):
    """
    Muestra una tabla con Departamento, Municipio, Topología, pH, Fósforo y Potasio.
    Incluye al final una fila con las medianas de pH, P y K.
    """
    if not registros:
        print("\nNo se encontraron registros con los criterios indicados.")
        return


    headers = ["Departamento", "Municipio", "Topografia", "pH", "Fosforo", "Potasio"]


    tabla = []
    for fila in registros:
        tabla.append([
            fila.get("Departamento", ""),
            fila.get("Municipio", ""),
            fila.get("Topografia", ""),
            fila.get("pH agua:suelo 2,5:1,0", ""),
            fila.get("Fósforo (P) Bray II mg/kg", ""),
            fila.get("Potasio (K) intercambiable cmol(+)/kg", "")
        ])


    fila_mediana = [
        "MEDIANA",
        "",
        "",
        medianas.get("Mediana pH", ""),
        medianas.get("Mediana P", ""),
        medianas.get("Mediana K", "")
    ]
    tabla.append(fila_mediana)


    print("\nResultado de la Consulta")
    print(tabulate(tabla, headers=headers, tablefmt="fancy_grid"))
