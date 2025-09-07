import statistics
from api.limpiar_numero  import limpiar

def calcular_mediana(registros):
    """

    Calcula la mediana de pH, Fósforo y Potasio en los registros filtrados
    Retorna un diccionario con las medianas calculadas.
    limpia los valores no numericos y los convierte en flotantes antes de calcular la mediana.

    """
    if not registros:
        return {"Mediana pH": None, "Mediana P": None, "Mediana K": None}

    ph = []
    p = []
    k = []

    for fila in registros:

        valor_ph = (float(fila.get("pH agua:suelo 2,5:1,0", "")))
        if valor_ph is not None:
            ph.append(valor_ph)

        valor_p = limpiar(fila.get("Fósforo (P) Bray II mg/kg", ""))
        if valor_p is not None:
            p.append(valor_p)

        valor_k = limpiar(fila.get("Potasio (K) intercambiable cmol(+)/kg", ""))
        if valor_k is not None:
            k.append(valor_k)

    return {
        "Mediana pH": statistics.median(ph) if ph else None,
        "Mediana P": statistics.median(p) if p else None,
        "Mediana K": statistics.median(k) if k else None
    }
