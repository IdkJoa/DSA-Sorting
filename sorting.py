# Ejercicio 1 – Bubble Sort-Ordenar Libros por Título

def ejercicio1_bubble_sort():
    print("=" * 60)
    print("EJERCICIO 1 – BUBBLE SORT: Ordenar Libros por Título")
    print("=" * 60)

    libros = [
        [4, "El Señor de los Anillos", "J.R.R. Tolkien"],
        [1, "Cien Años de Soledad", "Gabriel García Márquez"],
        [6, "Orgullo y Prejuicio", "Jane Austen"],
        [2, "Don Quijote de la Mancha", "Miguel de Cervantes"],
        [5, "Matar a un Ruiseñor", "Harper Lee"],
        [3, "El Principito", "Antoine de Saint-Exupéry"],
        [7, "1984", "George Orwell"],
    ]

    print("\nLista original de libros:")
    print(f"{'ID':<5} {'Título':<35} {'Autor'}")
    print("-" * 65)
    for libro in libros:
        print(f"{libro[0]:<5} {libro[1]:<35} {libro[2]}")

    n = len(libros)
    comparaciones = 0
    intercambios = 0

    print("\n--- Pasadas del Bubble Sort ---")

    for i in range(n - 1):
        print(f"\n  Pasada {i + 1}:")
        hubo_intercambio = False

        for j in range(n - 1 - i):
            titulo_a = libros[j][1]
            titulo_b = libros[j + 1][1]
            comparaciones += 1

            if titulo_a.lower() > titulo_b.lower():
                libros[j], libros[j + 1] = libros[j + 1], libros[j]
                intercambios += 1
                hubo_intercambio = True
                print(f"    Intercambio: '{titulo_a}' <-> '{titulo_b}'")

        titulos_actuales = [libro[1] for libro in libros]
        print(f"    Estado: {titulos_actuales}")

        if not hubo_intercambio:
            print("    (Sin intercambios — lista ya ordenada, deteniendo)")
            break

    print("\n--- Resultado Final (orden alfabético) ---")
    print(f"{'ID':<5} {'Título':<35} {'Autor'}")
    print("-" * 65)
    for libro in libros:
        print(f"{libro[0]:<5} {libro[1]:<35} {libro[2]}")

    print(f"\nEstadísticas:")
    print(f"   Comparaciones realizadas : {comparaciones}")
    print(f"   Intercambios realizados  : {intercambios}")


# EJERCICIO 2 – SELECTION SORT: Ordenar Inventario por Precio

def ejercicio2_selection_sort():
    print("\n" + "=" * 60)
    print("EJERCICIO 2 – SELECTION SORT: Ordenar Inventario por Precio")
    print("=" * 60)

    precios = [250, 120, 75, 300, 100, 180, 90, 220]

    print(f"\nPrecios originales: {precios}")
    print("\n--- Iteraciones del Selection Sort ---")

    n = len(precios)
    comparaciones = 0
    intercambios = 0

    for i in range(n - 1):
        indice_minimo = i 
        
        for j in range(i + 1, n):
            comparaciones += 1
            if precios[j] < precios[indice_minimo]:
                indice_minimo = j

        if indice_minimo != i:
            print(f"\n  Iteración {i + 1}:")
            print(f"    Índice mínimo seleccionado: {indice_minimo} (valor: {precios[indice_minimo]})")
            print(f"    Intercambiando posición {i} ({precios[i]}) con posición {indice_minimo} ({precios[indice_minimo]})")
            precios[i], precios[indice_minimo] = precios[indice_minimo], precios[i]
            intercambios += 1
        else:
            print(f"\n  Iteración {i + 1}:")
            print(f"    Índice mínimo seleccionado: {indice_minimo} (valor: {precios[indice_minimo]}) — ya está en posición correcta")

        print(f"    Estado actual: {precios}")

    print(f"\n--- Resultado Final (orden ascendente de precio) ---")
    print(f"Precios ordenados: {precios}")

    print(f"\nEstadísticas:")
    print(f"   Comparaciones realizadas : {comparaciones}")
    print(f"   Intercambios realizados  : {intercambios}")


# EJERCICIO 3 – INSERTION SORT: Ordenar Tiempos de Llegada

def ejercicio3_insertion_sort():
    print("\n" + "=" * 60)
    print("EJERCICIO 3 – INSERTION SORT: Ordenar Tiempos de Llegada")
    print("=" * 60)

    tiempos = [58, 54, 60, 52, 57, 56, 59]

    print(f"\nOrden de llegada registrado: {tiempos}")
    print("\n--- Inserción en tiempo real (Insertion Sort) ---")

    n = len(tiempos)
    comparaciones = 0
    desplazamientos = 0

    print(f"\n  Lista inicial (1 corredor): [{tiempos[0]}]")

    for i in range(1, n):
        clave = tiempos[i]        
        j = i - 1                 
        
        print(f"\n  Corredor llega con tiempo: {clave}s")
        print(f"  Lista antes de insertar  : {tiempos[:i]}")

        while j >= 0 and tiempos[j] > clave:
            comparaciones += 1
            tiempos[j + 1] = tiempos[j]
            desplazamientos += 1
            print(f"    Desplazando {tiempos[j]}s una posición a la derecha")
            j -= 1

        if j >= 0:
            comparaciones += 1

        tiempos[j + 1] = clave
        print(f"  Insertando {clave}s en posición {j + 1}")
        print(f"  Lista ordenada hasta ahora: {tiempos[:i + 1]}")

    print(f"\n--- Resultado Final (tiempos de menor a mayor) ---")
    print(f"Tiempos ordenados: {tiempos}")
    print("Posición  | Tiempo")
    print("-" * 20)
    for pos, t in enumerate(tiempos, start=1):
        print(f"  {pos}°      | {t}s")

    print(f"\nEstadísticas:")
    print(f"   Comparaciones realizadas   : {comparaciones}")
    print(f"   Desplazamientos realizados : {desplazamientos}")


# Metodo main

if __name__ == "__main__":
    ejercicio1_bubble_sort()
    ejercicio2_selection_sort()
    ejercicio3_insertion_sort()