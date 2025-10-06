import funciones_matriz as func_matriz
import funciones_mostrar as func_mostrar

def calcular_promedio(matriz: list[list], indice_campo: int) -> float:
    """Calcula el promedio de los valores de un campo especifico

    Args:
        matriz (list[list]): Matriz de heroes
        indice_campo (int): Indice del campo a promediar

    Returns:
        float: Retorna el promedio calculado
    """
    suma_total = calcular_suma_campo(matriz, indice_campo)
    cantidad_elementos = len(matriz[indice_campo])
    
    if cantidad_elementos == 0:
        return 0
    
    promedio = suma_total / cantidad_elementos
    return promedio

def calcular_suma_campo(matriz: list[list], indice_campo: int) -> float:
    """Calcula la suma total de los valores de un campo

    Args:
        matriz (list[list]): Matriz de heroes
        indice_campo (int): Indice del campo a sumar

    Returns:
        float: Retorna la suma total del campo
    """
    suma = 0
    
    for valor in matriz[indice_campo]:
        suma += valor
    
    return suma

def encontrar_valor_maximo(matriz: list[list], indice_campo: int) -> float:
    """Encuentra el valor maximo en un campo especifico

    Args:
        matriz (list[list]): Matriz de heroes
        indice_campo (int): Indice del campo a ver

    Returns:
        float: Valor maximo encontrado
    """
    valor_maximo = matriz[indice_campo][0]
    
    for valor in matriz[indice_campo]:
        if valor > valor_maximo:
            valor_maximo = valor
    
    return valor_maximo

def obtener_valores_unicos(matriz: list[list], indice_campo: int) -> list:
    """Obtiene una lista con los valores unicos de un campo

    Args:
        matriz (list[list]): Matriz de heroes
        indice_campo (int): Indice del campo a analizar

    Returns:
        list: Retorna la lista con valores unicos del campo
    """
    valores_unicos = []
    
    for valor in matriz[indice_campo]:
        if not esta_en_lista(valores_unicos, valor):
            valores_unicos.append(valor)
    
    return valores_unicos

def esta_en_lista(lista: list, valor_buscado) -> bool:
    """Verifica si un valor esta presente en una lista

    Args:
        lista (list): Lista donde buscar
        valor_buscado: Valor a buscar en la lista

    Returns:
        bool: Retorna true si el valor esta en la lista y false en caso contrario
    """
    esta_presente = False
    
    for elemento in lista:
        if elemento == valor_buscado:
            esta_presente = True
            break
    
    return esta_presente

def filtrar_por_raza(matriz: list[list], raza_buscada: str) -> list[list]:
    """Filtra los heroes que pertenecen a una raza especifica

    Args:
        matriz (list[list]): Matriz de heroes
        raza_buscada (str): Nombre de la raza a filtrar

    Returns:
        list[list]: Matriz filtrada con heroes de la raza
    """
    indice_raza = func_matriz.mapear_valor("raza")
    lista_indices = func_matriz.obtener_indices_que_cumplen_condicion(
        matriz, 
        indice_raza, 
        raza_buscada,
        busqueda_parcial = True
    )
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz, lista_indices)
    
    return matriz_filtrada

def mostrar_mas_poderoso(matriz: list[list]) -> None:
    """Muestra los heroes con el poder mas alto

    Args:
        matriz (list[list]): Matriz de heroes
    """
    indice_poder = func_matriz.mapear_valor("poder")
    poder_maximo = encontrar_valor_maximo(matriz, indice_poder)
    
    lista_indices = func_matriz.obtener_indices_que_cumplen_condicion(
        matriz, 
        indice_poder, 
        poder_maximo
    )
    
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz, lista_indices)
    
    print(f"Poder maximo: {poder_maximo}\n")
    func_mostrar.mostrar_heroes(matriz_filtrada)

def mostrar_mas_inteligente(matriz: list[list]) -> None:
    """Muestra los heroes con la inteligencia mas alta

    Args:
        matriz (list[list]): Matriz de heroes
    """
    indice_inteligencia = func_matriz.mapear_valor("inteligencia")
    inteligencia_maxima = encontrar_valor_maximo(matriz, indice_inteligencia)
    
    lista_indices = func_matriz.obtener_indices_que_cumplen_condicion(
        matriz, 
        indice_inteligencia, 
        inteligencia_maxima
    )
    
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz, lista_indices)
    
    print(f"Inteligencia maxima: {inteligencia_maxima}\n")
    func_mostrar.mostrar_heroes(matriz_filtrada)

def calcular_promedio_velocidad(matriz: list[list]) -> float:
    """Calcula el promedio de velocidad de los heroes

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        float: Retorna el promedio de velocidad
    """
    indice_velocidad = func_matriz.mapear_valor("velocidad")
    promedio = calcular_promedio(matriz, indice_velocidad)
    
    return promedio

def filtrar_velocidad_menor_promedio(matriz: list[list]) -> list[list]:
    """Filtra los heroes con velocidad menor al promedio

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        list[list]: Retorna la matriz filtrada con heroes de velocidad baja
    """
    indice_velocidad = func_matriz.mapear_valor("velocidad")
    promedio_velocidad = calcular_promedio(matriz, indice_velocidad)
    
    lista_indices = func_matriz.obtener_indices_menores_que(matriz, indice_velocidad, promedio_velocidad)
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz, lista_indices)
    
    return matriz_filtrada

def filtrar_debiles_vs_saiyan(matriz: list[list]) -> list[list]:
    """Filtra los heroes que su poder no supere el promedio de poder Saiyan

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        list[list]: Retorna la matriz filtrada con los heroes debiles
    """
    matriz_saiyan = filtrar_por_raza(matriz, "Saiyan")
    indice_poder = func_matriz.mapear_valor("poder")
    promedio_poder_saiyan = calcular_promedio(matriz_saiyan, indice_poder)
    
    lista_indices = func_matriz.obtener_indices_menores_que(matriz, indice_poder, promedio_poder_saiyan)
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz, lista_indices)
    
    return matriz_filtrada

def filtrar_no_binario_veloces(matriz: list[list]) -> list[list]:
    """Filtra heroes no ninario con la velocidad mas alta

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        list[list]: Matriz filtrada con heroes no binario  mas veloces
    """
    indice_genero = func_matriz.mapear_valor("genero")
    lista_indices_no_binario = func_matriz.obtener_indices_que_cumplen_condicion(matriz,indice_genero,"No-Binario")
    
    matriz_no_binario = func_matriz.crear_matriz_filtrada(matriz, lista_indices_no_binario)
    
    if len(matriz_no_binario[0]) == 0:
        return matriz_no_binario
    
    indice_velocidad = func_matriz.mapear_valor("velocidad")
    velocidad_maxima = encontrar_valor_maximo(matriz_no_binario, indice_velocidad)
    
    lista_indices_veloces = func_matriz.obtener_indices_que_cumplen_condicion(
        matriz_no_binario,
        indice_velocidad,
        velocidad_maxima
    )
    
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz_no_binario, lista_indices_veloces)
    
    return matriz_filtrada

def calcular_promedios_inteligencia_android(matriz: list[list]) -> tuple:
    """Calcula el promedio de inteligencia y poder de heroes android

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        tuple: Retorna una tupla con promedio_inteligencia y promedio_poder
    """
    matriz_android = filtrar_por_raza(matriz, "Android")
    
    if len(matriz_android[0]) == 0:
        return (0, 0)
    
    indice_inteligencia = func_matriz.mapear_valor("inteligencia")
    indice_poder = func_matriz.mapear_valor("poder")
    
    promedio_inteligencia = calcular_promedio(matriz_android, indice_inteligencia)
    promedio_poder = calcular_promedio(matriz_android, indice_poder)
    
    return (promedio_inteligencia, promedio_poder)

def filtrar_no_kryptonian_poder_alto(matriz: list[list]) -> list[list]:
    """Filtra heroes no kryptonian que superen el promedio de poder kryptonian

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        list[list]: Retorna la matriz filtrada
    """
    matriz_kryptonian = filtrar_por_raza(matriz, "Kryptonian")
    indice_poder = func_matriz.mapear_valor("poder")
    promedio_poder_kryptonian = calcular_promedio(matriz_kryptonian, indice_poder)
    
    indice_raza = func_matriz.mapear_valor("raza")
    lista_indices_no_kryptonian = []
    
    for indice_col in range(len(matriz[indice_raza])):
        if "Kryptonian" not in matriz[indice_raza][indice_col]:
            lista_indices_no_kryptonian.append(indice_col)
    
    matriz_no_kryptonian = func_matriz.crear_matriz_filtrada(matriz, lista_indices_no_kryptonian)
    
    lista_indices_poder_alto = func_matriz.obtener_indices_mayores_o_iguales_que(
        matriz_no_kryptonian,
        indice_poder,
        promedio_poder_kryptonian
    )
    
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz_no_kryptonian, lista_indices_poder_alto)
    
    return matriz_filtrada

def filtrar_no_saiyan_bajo_indice(matriz: list[list]) -> list[list]:
    """Filtra los heroes que no son saiyan con stats bajo el indice de ataque saiyan

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        list[list]: Retorna la matriz filtrada
    """
    matriz_saiyan = filtrar_por_raza(matriz, "Saiyan")
    
    indice_poder = func_matriz.mapear_valor("poder")
    indice_inteligencia = func_matriz.mapear_valor("inteligencia")
    indice_velocidad = func_matriz.mapear_valor("velocidad")
    
    promedio_poder = calcular_promedio(matriz_saiyan, indice_poder)
    promedio_inteligencia = calcular_promedio(matriz_saiyan, indice_inteligencia)
    promedio_velocidad = calcular_promedio(matriz_saiyan, indice_velocidad)
    
    indice_ataque_saiyan = (promedio_poder + promedio_inteligencia + promedio_velocidad) / 3
    
    indice_raza = func_matriz.mapear_valor("raza")
    lista_indices_filtrados = []
    
    for indice in range(len(matriz[indice_raza])):
        if "Saiyan" not in matriz[indice_raza][indice]:
            poder = matriz[indice_poder][indice]
            inteligencia = matriz[indice_inteligencia][indice]
            velocidad = matriz[indice_velocidad][indice]
            
            promedio_heroe = (poder + inteligencia + velocidad) / 3
            
            if promedio_heroe < indice_ataque_saiyan:
                lista_indices_filtrados.append(indice)
    
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz, lista_indices_filtrados)
    
    return matriz_filtrada

def filtrar_no_human(matriz: list[list]) -> list[list]:
    """Filtra heroes que no sean de raza humano

    Args:
        matriz (list[list]): Matriz de heroes

    Returns:
        list[list]: Retorna la matriz filtrada sin heroes human
    """
    indice_raza = func_matriz.mapear_valor("raza")
    lista_indices = []
    
    for indice in range(len(matriz[indice_raza])):
        if "Human" not in matriz[indice_raza][indice]:
            lista_indices.append(indice)
    
    matriz_filtrada = func_matriz.crear_matriz_filtrada(matriz, lista_indices)
    
    return matriz_filtrada