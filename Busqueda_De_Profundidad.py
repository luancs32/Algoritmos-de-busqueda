# 1. Representamos el mapa/grafo usando un diccionario
# Las letras son los nodos (lugares) y las listas son las conexiones.
grafo = {
    'A': ['B', 'C'],       # Desde A puedes ir a B o C
    'B': ['D', 'E'],       # Desde B puedes ir a D o E
    'C': ['F'],            # Desde C puedes ir a F
    'D': [],               # D es un camino sin salida
    'E': ['F'],            # Desde E vas a F
    'F': []                # F es el final
}

visitados = set() # Usamos un conjunto para no repetir lugares

def busqueda_profundidad(visitados, grafo, nodo_actual):
    """
    Algoritmo DFS recursivo.
    Imprime el camino a medida que profundiza.
    """
    # Si el nodo no ha sido visitado...
    if nodo_actual not in visitados:
        print(f"--> Visitando: {nodo_actual}")
        visitados.add(nodo_actual)
        
        # RECURSIVIDAD: Para cada vecino, llamamos a la función de nuevo
        # Esto es lo que hace que vaya "al fondo" antes de pasar al siguiente vecino de arriba
        for vecino in grafo[nodo_actual]:
            busqueda_profundidad(visitados, grafo, vecino)

# --- EJECUCIÓN ---
print("Iniciando recorrido DFS desde el nodo :")
busqueda_profundidad(visitados, grafo, 'B')