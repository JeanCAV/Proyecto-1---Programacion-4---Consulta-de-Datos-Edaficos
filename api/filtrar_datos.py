def filtrar(datos, departamento, municipio, cultivo, n):
    """
    Filtra los registros por Departamento, Municipio y Cultivo.
    Limita la cantidad de registros a 'n'.
    Retorna una lista con los registros filtrados.

    """
    filtrados = [
        fila for fila in datos
        if fila.get("Departamento", "").strip().lower() == departamento.strip().lower()
        and fila.get("Municipio", "").strip().lower() == municipio.strip().lower()
        and fila.get("Cultivo", "").strip().lower() == cultivo.strip().lower()
    ]

    # Si hay mas registros de los que pidio el usuario se limitan hasta n
    return filtrados[:n]