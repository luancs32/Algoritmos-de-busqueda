def busqueda_lineal_completa(lista, objetivo):
    """
    Opción 1: Búsqueda Lineal de "Todas las Coincidencias"
    Recorre TODA la lista y guarda las posiciones de
    todas las veces que encuentra el objetivo.
    """
    indices_encontrados = []
    comparaciones = 0
    
    for i in range(len(lista)):
        comparaciones += 1
        if lista[i] == objetivo:
            indices_encontrados.append(i)
            # NOTA: No usamos 'break' ni 'return' aquí porque 
            # queremos seguir buscando hasta el final.
            
    return indices_encontrados, comparaciones

# --- PRUEBA DEL CÓDIGO ---
# Lista con nombres repetidos
nombres = ["Carlos", "Ana", "Beto", "Ana", "Daniel", "Ana", "Elena"]
nombre_a_buscar = "Ana"

print(f"Lista de clase: {nombres}")
print(f"Buscando a: {nombre_a_buscar}")

resultados, pasos = busqueda_lineal_completa(nombres, nombre_a_buscar)

if len(resultados) > 0:
    print(f"¡Éxito! '{nombre_a_buscar}' aparece {len(resultados)} veces.")
    print(f"Se encuentra en las posiciones (índices): {resultados}")
else:
    print("El nombre no está en la lista.")

print(f"Total de comparaciones realizadas: {pasos}")