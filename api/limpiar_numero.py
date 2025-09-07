def limpiar(valor):
    """
    Convierte un valor de texto en floatsin puntos
    separadores de miles y comas decimales.
    también maneja valores con el símbolo "<".
    """
    if not valor:
        return None
    if isinstance(valor, (int, float)):
        return float(valor)
    try:
        s = str(valor).strip()
        if s.startswith("<"):
            s = s[1:]  # quitar el símbolo "<"
        s = s.replace(".", "").replace(",", ".")
        return float(s)
    except ValueError:
        return None
