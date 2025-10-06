import funciones_validacion as func_validacion
import funciones_calculos as func_calulos

def crear_matriz_heroes(lista_nombres: list, lista_alias: list, 
                        lista_razas: list, lista_generos: list, 
                        lista_poderes: list, lista_inteligencias: list, 
                        lista_velocidades: list) -> list[list]:
    
    """Crea matriz de heroes en listas individuales

    Args:
        lista_nombres (list): Lista con los nombres de los heroes
        lista_alias (list): Lista con los alias de los heroes
        lista_razas (list): Lista con las razas de los heroes
        lista_generos (list): Lista con los generos de los heroes
        lista_poderes (list): Lista con los poderes de los heroes
        lista_inteligencias (list): Lista con las inteligencias de los heroes
        lista_velocidades (list): Lista con las velocidades de los heroes

    Returns:
        list[list]: Retorna la matriz con todos los datos organizados
    """
    matriz = [
        lista_nombres,
        lista_alias,
        lista_razas,
        lista_generos,
        lista_poderes,
        lista_inteligencias,
        lista_velocidades
    ]
    
    return matriz

def obtener_cantidad_heroes(matriz: list[list]) -> int:
    """Obtiene la cantidad total de heroes en la matriz

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        int: Retorna la cantidad de heroes
    """
    return len(matriz[0])

def mapear_valor(dato: str) -> int:
    """Guarda el nombre de un dato a su indice en la matriz

    Args:
        dato (str): Nombre del dato (nombre, alias, raza, genero, poder, inteligencia, velocidad)

    Returns:
        int: Retorna el indice correspondiente al dato en la matriz
    """
    indice = None
    
    match dato:
        case "nombre":
            indice = 0
        case "alias":
            indice = 1
        case "raza":
            indice = 2
        case "genero":
            indice = 3
        case "poder":
            indice = 4
        case "inteligencia":
            indice = 5
        case "velocidad":
            indice = 6
            
    return indice

def obtener_indices_que_cumplen_condicion(matriz: list[list], indice_campo: int, valor_buscado, busqueda_parcial: bool = True) -> list:
    """Obtiene los indices que tienen un valor específico

    Args:
        matriz (list[list]): Matriz de heroes
        indice_campo (int): Indice del campo a buscar
        valor_buscado: El valor que se busca en el campo
        busqueda_parcial (bool): Si es True busca si el valor esta contenido, si es false busca igualdad exacta

    Returns:
        list: Retorna la ñista con los indices que cumplen la condicion
    """
    lista_indices_cumplen = []
    
    for indice_col in range(len(matriz[indice_campo])):
        if busqueda_parcial:
            if str(valor_buscado) in str(matriz[indice_campo][indice_col]):
                lista_indices_cumplen.append(indice_col)
        else:
            if matriz[indice_campo][indice_col] == valor_buscado:
                lista_indices_cumplen.append(indice_col)
            
    return lista_indices_cumplen


def obtener_indices_menores_que(matriz: list[list], indice_campo: int, valor_referencia) -> list:
    """Obtiene los indices de heroes con valores menores al de referencia

    Args:
        matriz (list[list]): Matriz de heroes
        indice_campo (int): Indice del campo a comparar
        valor_referencia: Valor de referencia para la comparación

    Returns:
        list: Retorna la lista con los indices que cumplan la condicion
    """
    lista_indices = []
    
    for indice in range(len(matriz[indice_campo])):
        if matriz[indice_campo][indice] < valor_referencia:
            lista_indices.append(indice)
            
    return lista_indices

def obtener_indices_mayores_o_iguales_que(matriz: list[list], indice_campo: int, valor_referencia) -> list:
    """Obtiene los indices de heroes con valores mayores o iguales

    Args:
        matriz (list[list]): Matriz de heroes
        indice_campo (int): Indice del campo a comparar
        valor_referencia: Valor de referencia para la comparacion

    Returns:
        list: Retorna la lista con los indices que cumplen la condicion
    """
    lista_indices = []
    
    for indice in range(len(matriz[indice_campo])):
        if matriz[indice_campo][indice] >= valor_referencia:
            lista_indices.append(indice)
            
    return lista_indices

def crear_matriz_filtrada(matriz: list[list], lista_indices: list) -> list[list]:
    """Crea una nueva matriz solo con los heroes de los indices indicados

    Args:
        matriz (list[list]): Matriz de heroes original
        lista_indices (list): Lista de indices a incluir en la nueva matriz

    Returns:
        list[list]: Retorna la nueva matriz filtrada
    """
    matriz_filtrada = [
        [], 
        [], 
        [], 
        [], 
        [], 
        [], 
        []
    ]
    
    for indice_columna in lista_indices:
        agregar_columna_a_matriz(matriz, matriz_filtrada, indice_columna)
    
    return matriz_filtrada

def agregar_columna_a_matriz(matriz_origen: list[list], matriz_destino: list[list], indice_columna: int) -> None:
    """Agrega una columna de la matriz origen a la matriz destino

    Args:
        matriz_origen (list[list]): Matriz de donde se obtiene la columna
        matriz_destino (list[list]): Matriz donde se agrega la columna
        indice_columna (int): Indice de la columna a copiar
    """
    for indice_fila in range(len(matriz_origen)):
        dato = matriz_origen[indice_fila][indice_columna]
        matriz_destino[indice_fila].append(dato)

def ordenar_por_campo(matriz: list[list], campo: str, tipo_orden: str) -> None:
    """Ordena la matriz segun un campo especifico

    Args:
        matriz (list[list]): Matriz de heroes a ordenar
        campo (str): Nombre del campo a ordenar
        tipo_orden (str): Tipo de orden (ASC o DES)
    """
    indice_campo = mapear_valor(campo)
    ordenar_selection_sort(matriz, indice_campo, tipo_orden)

def ordenar_selection_sort(matriz: list[list], indice_ordenar: int, tipo_orden: str) -> None:
    """Ordena la matriz

    Args:
        matriz (list[list]): Matriz de heroes a ordenar
        indice_ordenar (int): Indice del campo a ordenar
        tipo_orden (str): Tipo de orden (ASC o DES)
    """
    cantidad_elementos = len(matriz[indice_ordenar])
    
    for indice_actual in range(cantidad_elementos - 1):
        indice_seleccionado = indice_actual
        
        indice_seleccionado = buscar_indice_para_ordenar(
            matriz, 
            indice_ordenar, 
            indice_actual, 
            tipo_orden
        )
        
        if indice_seleccionado != indice_actual:
            intercambiar_columnas(matriz, indice_actual, indice_seleccionado)

def buscar_indice_para_ordenar(matriz: list[list], indice_ordenar: int, indice_inicio: int, tipo_orden: str) -> int:
    """Busca el indice del elemento a intercambiar en el ordenamiento

    Args:
        matriz (list[list]): Matriz de heroes
        indice_ordenar (int): Indice del campo por el cual ordenar
        indice_inicio (int): Indice desde donde comenzar la búsqueda
        tipo_orden (str): Tipo de orden (ASC o DES)

    Returns:
        int: Retorna el indice del elemento seleccionado para intercambiar
    """
    indice_seleccionado = indice_inicio
    
    for indice_siguiente in range(indice_inicio + 1, len(matriz[indice_ordenar])):
        valor_seleccionado = matriz[indice_ordenar][indice_seleccionado]
        valor_siguiente = matriz[indice_ordenar][indice_siguiente]
        
        if (tipo_orden == "ASC" and valor_siguiente < valor_seleccionado) or\
           (tipo_orden == "DES" and valor_siguiente > valor_seleccionado):
            indice_seleccionado = indice_siguiente
    
    return indice_seleccionado

def intercambiar_columnas(matriz: list[list], indice_a: int, indice_b: int) -> None:
    """Intercambia las columnas de la matriz

    Args:
        matriz (list[list]): Matriz de heroes
        indice_a (int): Indice de la primera columna
        indice_b (int): Indice de la segunda columna
    """
    for indice_fila in range(len(matriz)):

        auxiliar = matriz[indice_fila][indice_a]
        matriz[indice_fila][indice_a] = matriz[indice_fila][indice_b]
        matriz[indice_fila][indice_b] = auxiliar

def agregar_heroe(matriz: list[list]) -> None:
    """agrega un heroe a la matriz

    Args:
        matriz (list[list]): Matriz de heroes donde agrega el nuevo heroe
    """
    
    print("\n=== AGREGAR NUEVO HEROE ===")
    
    nombre = func_validacion.validar_texto("Ingrese el nombre del heroe: ")
    alias = func_validacion.validar_texto("Ingrese el alias del heroe: ")
    raza = func_validacion.validar_texto("Ingrese la raza del heroe: ")
    genero = func_validacion.validar_texto("Ingrese el genero del heroe: ")
    poder = func_validacion.validar_numero_entero("Ingrese el poder del heroe (0-100): ", 0, 100)
    inteligencia = func_validacion.validar_numero_entero("Ingrese la inteligencia del heroe (0-100): ", 0, 100)
    velocidad = func_validacion.validar_numero_entero("Ingrese la velocidad del heroe (0-100): ", 0, 100)
    
    matriz[0].append(nombre)
    matriz[1].append(alias)
    matriz[2].append(raza)
    matriz[3].append(genero)
    matriz[4].append(poder)
    matriz[5].append(inteligencia)
    matriz[6].append(velocidad)
    
    print(f"\nNuevo heroe agregado: {nombre}, {alias}, {raza}, {genero}, {poder}, {inteligencia}, {velocidad}")

def ordenar_personalizado(matriz: list[list]) -> list[list]:
    """Ordena la matriz agrupada por raza alfabeticamente y por poder DES

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        list[list]: Retorna la matriz ordenada personalizada
    """
    
    indice_raza = mapear_valor("raza")
    razas_unicas = func_calulos.obtener_valores_unicos(matriz, indice_raza)
    
    razas_ordenadas = ordenar_lista_alfabeticamente(razas_unicas)
    
    matriz_resultado = [
        [], 
        [], 
        [], 
        [], 
        [], 
        [], 
        []
    ]
    
    for raza in razas_ordenadas:
        matriz_raza = func_calulos.filtrar_por_raza(matriz, raza)
        ordenar_por_campo(matriz_raza, "poder", "DES")
        
        for indice_columna in range(len(matriz_raza[0])):
            agregar_columna_a_matriz(matriz_raza, matriz_resultado, indice_columna)
    
    return matriz_resultado

def ordenar_lista_alfabeticamente(lista: list) -> list:
    """Ordena una lista alfabeticamente

    Args:
        lista (list): Lista a ordenar

    Returns:
        list: Retorna la lista ordenada
    """
    lista_ordenada = []
    
    for elemento in lista:
        lista_ordenada.append(elemento)
    
    for indice_actual in range(len(lista_ordenada) - 1):
        for indice_siguiente in range(indice_actual + 1, len(lista_ordenada)):

            if lista_ordenada[indice_actual] > lista_ordenada[indice_siguiente]:
                auxiliar = lista_ordenada[indice_actual]
                lista_ordenada[indice_actual] = lista_ordenada[indice_siguiente]
                lista_ordenada[indice_siguiente] = auxiliar
    
    return lista_ordenada
