def resultado(registros, medianas):
    """
    Retorna un diccionario con los resultados de la consulta.
    Usa el primer registro como referencia para los campos de
    Departamento, Municipio, Cultivo, Topologia
    y agrega las medianas calculadas de pH, P y K.

    """
    if not registros:
        return None  

    ref = registros[0]

    resultado = {
        "Departamento": ref.get("Departamento", ""),
        "Municipio": ref.get("Municipio", ""),
        "Cultivo": ref.get("Cultivo", ""),
        "Topografia": ref.get("Topografia", ""),
        "Mediana pH": medianas.get("Mediana pH"),
        "Mediana P": medianas.get("Mediana P"),
        "Mediana K": medianas.get("Mediana K"),
    }
    return resultado
