# Definimos el mismo grafo del ejemplo anterior para ver la diferencia
grafo = {
    'A': ['B', 'C'],       # A conecta con B y C
    'B': ['D', 'E'],       # B conecta con D y E
    'C': ['F'],            # C conecta con F
    'D': [],
    'E': ['F'],
    'F': []
}

def busqueda_anchura(grafo, inicio):
    visitados = []
    cola = [inicio]  # Empezamos poniendo el nodo inicial en la fila

    print(f"Iniciando BFS desde: {inicio}")

    while cola: # Mientras haya alguien en la fila
        # Saca el PRIMER elemento de la fila (índice 0)
        # ESTA ES LA DIFERENCIA CLAVE CON DFS:
        nodo_actual = cola.pop(0) 

        if nodo_actual not in visitados:
            print(f"--> Visitando: {nodo_actual}")
            visitados.append(nodo_actual)

            # Agregamos los vecinos a la cola para visitarlos después
            vecinos = grafo[nodo_actual]
            for vecino in vecinos:
                if vecino not in visitados and vecino not in cola:
                    cola.append(vecino)

    return visitados

# --- EJECUCIÓN ---
resultado = busqueda_anchura(grafo, 'C')
print(f"\nOrden final de visita: {resultado}")