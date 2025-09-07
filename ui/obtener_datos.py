from tabulate import tabulate

def capturar_datos_usuario():

    """
    Solicita al usuario que ingrese Departamento, Municipio, Cultivo y número de registros.
    devolviendo un diccionario con los datos capturados.
    
    """
    
    print("\n=== Consulta de Datos Edaficos ===")
    departamento = input("Ingrese el Departamento: ").strip()
    municipio = input("Ingrese el Municipio: ").strip()
    cultivo = input("Ingrese el Cultivo: ").strip()
    
    while True:
        try:
            n_registros = int(input("Ingrese el numero de registros a consultar: "))
            if n_registros > 0:
                break
            else:
                print("El numero debe ser mayor que 0.")
        except ValueError:
            print("Debe ingresar un numero entero.")

    return {
        "Departamento": departamento,
        "Municipio": municipio,
        "Cultivo": cultivo,
        "N": n_registros
    }

