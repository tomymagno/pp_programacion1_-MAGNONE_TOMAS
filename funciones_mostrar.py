
def truncar_texto(texto: str, longitud_maxima: int) -> str:
    """Trunca un texto si se pasa la longitud máxima

    Args:
        texto (str): Texto a truncar
        longitud_maxima (int): Longitud máxima permitida

    Returns:
        str: Retorna texto truncado con puntos suspensivos si es necesario
    """
    if len(texto) > longitud_maxima:
        texto_truncado = texto[:longitud_maxima - 3] + "..."
    else:
        texto_truncado = texto
    
    return texto_truncado

def mostrar_heroes(matriz: list[list]) -> None:
    """Muestra todos los heroes de la matriz en formato tabla

    Args:
        matriz (list[list]): Matriz de heroes a mostrar
    """
    if len(matriz[0]) == 0:
        print("No hay heroes para mostrar.")
        return
    
    mostrar_linea_heroes(matriz)

def mostrar_linea_heroes(matriz: list[list]) -> None:
    """Muestra cada linea de heroes en formato tabla

    Args:
        matriz (list[list]): Matriz de heroes
    """
    cantidad_heroes = len(matriz[0])
    
    for indice in range(cantidad_heroes):
        nombre = matriz[0][indice]
        alias = matriz[1][indice]
        raza = matriz[2][indice]
        genero = matriz[3][indice]
        poder = matriz[4][indice]
        inteligencia = matriz[5][indice]
        velocidad = matriz[6][indice]
        
        nombre_truncado = truncar_texto(nombre, 15)
        alias_truncado = truncar_texto(alias, 15)
        raza_truncada = truncar_texto(raza, 15)
        genero_truncado = truncar_texto(genero, 12)
        
        print(f"{nombre_truncado:<15} {alias_truncado:<15} {raza_truncada:<15} {genero_truncado:<15} {poder:>15} {inteligencia:>15} {velocidad:>15}")
    

def mostrar_heroes_truncado(matriz: list[list]) -> None:
    """Muestra todos los heroes truncando strings a 15 caracteres

    Args:
        matriz (list[list]): Matriz de heroes a mostrar
    """
    if len(matriz[0]) == 0:
        print("No hay heroes para mostrar.")
        return
    
    mostrar_heroes_formato_csv(matriz, 15)

def mostrar_heroes_formato_csv(matriz: list[list], longitud_truncado: int = None) -> None:
    """Muestra heroes con formato csv

    Args:
        matriz (list[list]): Matriz de heroes a mostrar
        longitud_truncado (int, optional): Longitud máxima para truncar strings. Si es None, no trunca.
    """
    if len(matriz[0]) == 0:
        print("No hay heroes para mostrar.")
        return
    
    cantidad_heroes = len(matriz[0])
    
    for indice in range(cantidad_heroes):
        nombre = matriz[0][indice]
        alias = matriz[1][indice]
        raza = matriz[2][indice]
        genero = matriz[3][indice]
        inteligencia = matriz[5][indice]
        poder = matriz[4][indice]
        velocidad = matriz[6][indice]
        
        if longitud_truncado is not None:
            nombre = truncar_texto(nombre, longitud_truncado)
            alias = truncar_texto(alias, longitud_truncado)
            raza = truncar_texto(raza, longitud_truncado)
            genero = truncar_texto(genero, longitud_truncado)
        
        print(f"{nombre},{alias},{raza},{genero},{inteligencia},{poder},{velocidad}")

def mostrar_heroes_con_cantidad(matriz: list[list], titulo: str) -> None:
    """Muestra la cantidad de heroes y sus datos

    Args:
        matriz (list[list]): Matriz de heroes a mostrar
        titulo (str): Título descriptivo de qué heroes se están mostrando
    """
    cantidad = len(matriz[0])
    print(f"\n {titulo}: {cantidad}")
    
    if cantidad > 0:
        print("\nDatos de los personajes:")
        mostrar_heroes_formato_csv(matriz)