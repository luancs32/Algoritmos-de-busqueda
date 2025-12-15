def busqueda_binaria(lista, objetivo):
    """
    Implementación de Búsqueda Binaria con impresiones
    para visualizar cómo se reduce el rango.
    La lista DEBE estar ordenada (de menor a mayor) para que funcione.
    """
    izquierda = 0
    derecha = len(lista) - 1
    pasos = 0

    print(f"Buscando el número: {objetivo}")
    print(f"Lista completa: {lista}")
    print("-" * 50)

    while izquierda <= derecha:
        pasos += 1
        
        # 1. Calcular el punto medio
        medio = (izquierda + derecha) // 2
        dato_medio = lista[medio]
        
        print(f"Paso {pasos}:")
        print(f"   Rango actual de índices: [{izquierda} al {derecha}]")
        print(f"   Analizando valor en el medio (índice {medio}): {dato_medio}")

        # 2. Comparar
        if dato_medio == objetivo:
            return medio, pasos # ¡Encontrado!
        
        if dato_medio < objetivo:
            print("   -> El objetivo es MAYOR. Descartamos la mitad izquierda.")
            izquierda = medio + 1
        else:
            print("   -> El objetivo es MENOR. Descartamos la mitad derecha.")
            derecha = medio - 1
        
        print("-" * 20)

    return -1, pasos # No encontrado

# --- EJECUCIÓN DEL PROGRAMA ---

# La lista TIENE que estar ordenada
datos = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
numero_a_buscar = 23

indice, total_pasos = busqueda_binaria(datos, numero_a_buscar)

print("=" * 50)
if indice != -1:
    print(f" Número encontrado en el índice {indice}.")
    print(f"Total de pasos: {total_pasos}")
else:
    print("El número no está en la lista.")