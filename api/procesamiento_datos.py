import csv

def cargar_datos(ruta_archivo):
    """
    Carga los datos desde un archivo CSV y los retorna como una lista de diccionarios.
    Cada diccionario representa una fila del CSV, con las claves siendo los nombres de las columnas.
    """
    datos = []
        
    try:
        with open(ruta_archivo, mode='r', encoding='utf-8') as archivo_csv:
            lector_csv = csv.DictReader(archivo_csv)
            for fila in lector_csv:
                fila_limpia = {clave.strip(): valor for clave, valor in fila.items()}
                datos.append(fila_limpia)
        #print(f"Datos cargados desde {ruta_archivo}.")
        return datos
    
    except FileNotFoundError:
        print(f"El archivo en la ruta '{ruta_archivo}' no fue encontrado.")
        return None
    
    except Exception:
        print(f"No se pudo leer el archivo")
        return None