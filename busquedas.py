from arbol import Nodo


def reconstruir_camino(nodo):
    camino = []

    while nodo is not None:
        camino.append(nodo.get_datos())
        nodo = nodo.get_padre()

    camino.reverse()
    return camino


def generar_hijos_puzzle(nodo):
    dato = nodo.get_datos()

    hijo_izquierdo = Nodo([
        dato[1],
        dato[0],
        dato[2],
        dato[3]
    ])

    hijo_central = Nodo([
        dato[0],
        dato[2],
        dato[1],
        dato[3]
    ])

    hijo_derecho = Nodo([
        dato[0],
        dato[1],
        dato[3],
        dato[2]
    ])

    nodo.set_hijos([
        hijo_izquierdo,
        hijo_central,
        hijo_derecho
    ])

    return nodo.get_hijos()


def buscar_solucion_DFS_rec(nodo_inicial, solucion, visitados):
    visitados.append(nodo_inicial.get_datos())

    if nodo_inicial.get_datos() == solucion:
        return nodo_inicial

    for nodo_hijo in generar_hijos_puzzle(nodo_inicial):
        if nodo_hijo.get_datos() not in visitados:
            sol = buscar_solucion_DFS_rec(
                nodo_hijo,
                solucion,
                visitados
            )

            if sol is not None:
                return sol

    return None


def ejecutar_dfs(estado_inicial, solucion):
    visitados = []
    nodo_inicial = Nodo(estado_inicial)

    nodo_solucion = buscar_solucion_DFS_rec(
        nodo_inicial,
        solucion,
        visitados
    )

    if nodo_solucion:
        camino = reconstruir_camino(nodo_solucion)

        return {
            "algoritmo": "Búsqueda en Profundidad Recursiva",
            "encontrado": True,
            "camino": camino,
            "pasos": len(camino) - 1,
            "visitados": len(visitados)
        }

    return {
        "algoritmo": "Búsqueda en Profundidad Recursiva",
        "encontrado": False,
        "camino": [],
        "pasos": 0,
        "visitados": len(visitados)
    }


def ejecutar_bfs(estado_inicial, solucion):
    nodos_visitados = []
    nodos_frontera = []

    nodo_inicial = Nodo(estado_inicial)
    nodos_frontera.append(nodo_inicial)

    while len(nodos_frontera) != 0:
        nodo = nodos_frontera.pop(0)
        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            camino = reconstruir_camino(nodo)

            return {
                "algoritmo": "Búsqueda en Amplitud",
                "encontrado": True,
                "camino": camino,
                "pasos": len(camino) - 1,
                "visitados": len(nodos_visitados)
            }

        for hijo in generar_hijos_puzzle(nodo):
            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                nodos_frontera.append(hijo)

    return {
        "algoritmo": "Búsqueda en Amplitud",
        "encontrado": False,
        "camino": [],
        "pasos": 0,
        "visitados": len(nodos_visitados)
    }


def ejecutar_dfs_iterativo(estado_inicial, solucion):
    nodos_visitados = []
    nodos_frontera = []

    nodo_inicial = Nodo(estado_inicial)
    nodos_frontera.append(nodo_inicial)

    while len(nodos_frontera) != 0:
        nodo = nodos_frontera.pop()
        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            camino = reconstruir_camino(nodo)

            return {
                "algoritmo": "Búsqueda en Profundidad Iterativa",
                "encontrado": True,
                "camino": camino,
                "pasos": len(camino) - 1,
                "visitados": len(nodos_visitados)
            }

        dato_nodo = nodo.get_datos()

        hijo_izquierdo = Nodo([
            dato_nodo[1],
            dato_nodo[0],
            dato_nodo[2],
            dato_nodo[3]
        ])

        hijo_central = Nodo([
            dato_nodo[0],
            dato_nodo[2],
            dato_nodo[1],
            dato_nodo[3]
        ])

        hijo_derecho = Nodo([
            dato_nodo[0],
            dato_nodo[1],
            dato_nodo[3],
            dato_nodo[2]
        ])

        if not hijo_izquierdo.en_lista(nodos_visitados) and not hijo_izquierdo.en_lista(nodos_frontera):
            nodos_frontera.append(hijo_izquierdo)

        if not hijo_central.en_lista(nodos_visitados) and not hijo_central.en_lista(nodos_frontera):
            nodos_frontera.append(hijo_central)

        if not hijo_derecho.en_lista(nodos_visitados) and not hijo_derecho.en_lista(nodos_frontera):
            nodos_frontera.append(hijo_derecho)

        nodo.set_hijos([
            hijo_izquierdo,
            hijo_central,
            hijo_derecho
        ])

    return {
        "algoritmo": "Búsqueda en Profundidad Iterativa",
        "encontrado": False,
        "camino": [],
        "pasos": 0,
        "visitados": len(nodos_visitados)
    }