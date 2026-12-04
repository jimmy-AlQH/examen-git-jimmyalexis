#Pregunta 1. Nodos, aristas y lista de adyacencia#
from collections import deque

grafo = {
    "Urubamba": ["Yucay", "Maras"],
    "Yucay": ["Urubamba", "Calca"],
    "Maras": ["Urubamba", "Chinchero"],
    "Calca": ["Yucay", "Chinchero"],
    "Chinchero": ["Maras", "Calca"]
}

# Mostrar cada pueblo con sus vecinos
for pueblo in grafo:
    print(pueblo, ":", grafo[pueblo])

# Comprobar si existe carretera directa
if "Calca" in grafo["Urubamba"]:
    print("Existe carretera directa")
else:
    print("No existe carretera directa")

####pregunta 4######


visitados = []
cola = deque(["Urubamba"])

while cola:
    pueblo = cola.popleft()

    if pueblo not in visitados:
        visitados.append(pueblo)

        for vecino in grafo[pueblo]:
            if vecino not in visitados and vecino not in cola:
                cola.append(vecino)

print("Recorrido BFS:", visitados)
##################################################################Pregunta Nro 5

visitados = []
pila = ["Urubamba"]

while pila:
    pueblo = pila.pop()

    if pueblo not in visitados:
        visitados.append(pueblo)

        for vecino in reversed(grafo[pueblo]):
            if vecino not in visitados:
                pila.append(vecino)

print("Recorrido DFS:", visitados)
