"""
Módulo principal de la aplicación.
Contiene el menú principal y la lógica de navegación.
"""

import os
import funciones_matriz as func_matriz
import funciones_calculos as func_calulos
import funciones_validacion as func_validacion
import funciones_mostrar as func_mostrar

def aplicacion(lista_nombres: list, lista_alias: list, lista_razas: list, lista_generos: list, lista_poderes: list, lista_inteligencias: list, lista_velocidades: list) -> None:
    """Muestra el menu principal

    Args:
        lista_nombres (list): Lista con los nombres de los heroes
        lista_alias (list): Lista con los alias de los heroes
        lista_razas (list): Lista con las razas de los heroes
        lista_generos (list): Lista con los generos de los heroes
        lista_poderes (list): Lista con los poderes de los heroes
        lista_inteligencias (list): Lista con las inteligencias de los heroes
        lista_velocidades (list): Lista con las velocidades de los heroes
    """
    
    matriz_heroes = []
    ejecutando = True
    
    while ejecutando:
        mostrar_menu()
        
        opcion = func_validacion.validar_opcion_menu(1, 23)
        
        match opcion:
            case 1:
                matriz_heroes = func_matriz.crear_matriz_heroes(
                    lista_nombres,
                    lista_alias,
                    lista_razas,
                    lista_generos,
                    lista_poderes,
                    lista_inteligencias,
                    lista_velocidades
                )
                print("\nMatriz creada exitosamente!")
                
            case 2:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    func_matriz.agregar_heroe(matriz_heroes)
                    
            case 3:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    cantidad = func_matriz.obtener_cantidad_heroes(matriz_heroes)
                    
                    print(f"\nCantidad total de heroes: {cantidad}")
                    
            case 4:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    matriz_filtrada = func_calulos.filtrar_por_raza(matriz_heroes, "Human")
                    func_mostrar.mostrar_heroes_con_cantidad(matriz_filtrada, "Cantidad de heroes Human")
                    
            case 5:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    matriz_filtrada = func_calulos.filtrar_no_human(matriz_heroes)
                    func_mostrar.mostrar_heroes_con_cantidad(matriz_filtrada, "Cantidad de heroes no Human")
                    
            case 6:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== DETALLE DE HEROES (TRUNCADO A 15 CARACTERES) ===")
                    func_mostrar.mostrar_heroes_truncado(matriz_heroes)
                    
            case 7:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n===HEROES SAIYAN ===")
                    matriz_filtrada = func_calulos.filtrar_por_raza(matriz_heroes, "Saiyan")
                    func_mostrar.mostrar_heroes_formato_csv(matriz_filtrada)
                    
            case 8:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== HEROE MAS PODEROSO ===")
                    func_calulos.mostrar_mas_poderoso(matriz_heroes)
                    
            case 9:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== HEROE MAS INTELIGENTE ===")
                    func_calulos.mostrar_mas_inteligente(matriz_heroes)
                    
            case 10:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== HEROES CON VELOCIDAD MENOR AL PROMEDIO ===")
                    matriz_filtrada = func_calulos.filtrar_velocidad_menor_promedio(matriz_heroes)
                    promedio = func_calulos.calcular_promedio_velocidad(matriz_heroes)
                    print(f"Promedio de velocidad: {promedio:.2f}\n")
                    func_mostrar.mostrar_heroes(matriz_filtrada)
                    
            case 11:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== HEROES DEBILES (PODER MENOR A PROMEDIO SAIYAN) ===")
                    matriz_filtrada = func_calulos.filtrar_debiles_vs_saiyan(matriz_heroes)
                    func_mostrar.mostrar_heroes(matriz_filtrada)
                    
            case 12:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== HEROES NO-BINARIO MAS VELOCES ===")
                    matriz_filtrada = func_calulos.filtrar_no_binario_veloces(matriz_heroes)
                    func_mostrar.mostrar_heroes(matriz_filtrada)
                    
            case 13:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== PROMEDIOS DE HEROES ANDROID ===")
                    promedio_int, promedio_pod = func_calulos.calcular_promedios_inteligencia_android(matriz_heroes)
                    print(f"Promedio de inteligencia: {promedio_int:.2f}")
                    print(f"Promedio de poder: {promedio_pod:.2f}")
                    
            case 14:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== HEROES NO KRYPTONIAN CON PODER ALTO ===")
                    matriz_filtrada = func_calulos.filtrar_no_kryptonian_poder_alto(matriz_heroes)
                    func_mostrar.mostrar_heroes(matriz_filtrada)
                    
            case 15:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    print("\n=== HEROES NO SAIYAN BAJO INDICE DE ATAQUE ===")
                    matriz_filtrada = func_calulos.filtrar_no_saiyan_bajo_indice(matriz_heroes)
                    func_mostrar.mostrar_heroes(matriz_filtrada)
                    
            case 16:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    func_matriz.ordenar_por_campo(matriz_heroes, "inteligencia", "DES")
                    print("\n Heroes ordenados por inteligencia (mayor a menor)")
                    func_mostrar.mostrar_heroes(matriz_heroes)
                    
            case 17:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    matriz_no_human = func_calulos.filtrar_no_human(matriz_heroes)
                    func_matriz.ordenar_por_campo(matriz_no_human, "inteligencia", "ASC")
                    print("\nHeroes NO Human ordenados por inteligencia (menor a mayor)")
                    func_mostrar.mostrar_heroes(matriz_no_human)
                    
            case 18:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    matriz_no_human = func_calulos.filtrar_no_human(matriz_heroes)
                    func_matriz.ordenar_por_campo(matriz_no_human, "poder", "DES")
                    print("\nHeroes NO Human ordenados por poder (mayor a menor)")
                    func_mostrar.mostrar_heroes(matriz_no_human)
                    
            case 19:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    func_matriz.ordenar_por_campo(matriz_heroes, "velocidad", "ASC")
                    print("\n Heroes ordenados por velocidad (menor a mayor)")
                    func_mostrar.mostrar_heroes(matriz_heroes)
                    
            case 20:
                if func_validacion.validar_matriz_cargada(matriz_heroes):
                    matriz_ordenada = func_matriz.ordenar_personalizado(matriz_heroes)
                    print("\nHeroes ordenados de forma personalizada")
                    print("(Agrupados por raza alfabeticamente, ordenados por poder DES)")
                    func_mostrar.mostrar_heroes(matriz_ordenada)
                    
            case 21:
                print("F EN EL CHAT")
                    
            case 22:
                print("\nGracias por usar el sistema!")
                ejecutando = False
        
        if ejecutando:
            os.system("pause")
            os.system("cls")

def mostrar_menu() -> None:

    print("\n" + "="*70)
    print("         SISTEMA DE GESTION DE HEROES - MENU PRINCIPAL")
    print("="*70)
    print("""
            1.  Crear matriz de heroes
            2.  Agregar personaje
            3.  Existencias
            4.  Existencias personajes Human
            5.  Existencias personajes que no sean Human
            6.  Mostrar Detalle
            7.  Mostrar Saiyan
            8.  Mostrar mas poderoso
            9.  Mostrar mas inteligente
            10. Filtrar Menor velocidad
            11. Filtrar Debiles
            12. Filtrar No-Binario Veloces
            13. Promedios Inteligencia
            14. Filtrar Kryptonian
            15. Filtrar Saiyan Power
            16. Ordenar por Mas Inteligente
            17. Ordenar por Menos Inteligente [not Human]
            18. Ordenar por Mas Poder [not Human]
            19. Ordenar por Mas Velocidad
            20. Ordenar personalizado
            21. Trasponer Datos
            22. Salir
        """
    )
    print("="*70)