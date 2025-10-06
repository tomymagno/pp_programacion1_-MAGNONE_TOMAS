
def validar_opcion_menu(minimo: int, maximo: int) -> int:

    entrada = input(f"\nIngrese su opción [{minimo} - {maximo - 1}]: ")
    
    if not entrada.isdigit():
        print("Error: Debe ingresar un numero valido.")
        return validar_opcion_menu(minimo, maximo)
    
    opcion = int(entrada)
    
    if opcion < minimo or opcion > maximo:
        print(f"Error: Debe ingresar un numero entre {minimo} y {maximo - 1}.")
        return validar_opcion_menu(minimo, maximo)
    
    return opcion

def validar_texto(mensaje: str) -> str:

    texto = input(mensaje).strip()

    if len(texto) == 0:
        print("Error: El texto no puede estar vacio.")
        return validar_texto(mensaje)
    
    elif texto.isdigit():
        print("Error: El texto no puede ser solo un numero.")
        return validar_texto(mensaje)
    
    else:
        return texto


def validar_numero_entero(mensaje: str, minimo: int, maximo: int) -> int:

    entrada = input(mensaje)
    
    if not entrada.isdigit():
        print("Error: Debe ingresar un numero entero válido.")
        return validar_numero_entero(mensaje, minimo, maximo)
    
    numero = int(entrada)
    
    if numero < minimo or numero > maximo:
        print(f"Error: El numero debe estar entre {minimo} y {maximo}.")
        return validar_numero_entero(mensaje, minimo, maximo)
    
    return numero

def validar_matriz_cargada(matriz: list[list]) -> bool:

    if len(matriz) == 0:
        print("\nERROR: Primero debes crear la matriz en la opcion 1.")
        return False
    
    return True
