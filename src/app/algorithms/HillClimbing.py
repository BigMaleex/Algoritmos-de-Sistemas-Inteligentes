from collections import deque

#Método para calcular la heurística
def calculateHeuristics(graph, goal):
    heuristics = {node: float("inf") for node in graph}
    visited = set()
    queue = deque([goal])
    heuristics[goal] = 0
    visited.add(goal)

    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in visited:
                heuristics[neighbor] = heuristics[current] + 1
                visited.add(neighbor)
                queue.append(neighbor)

    return heuristics

#HillClimb para nodo direccional
def hillClimbingForDirectionalGraph(graph, start, goal):

    heuristics = calculateHeuristics(graph, goal)

    #Hacer que el actual sea el inicio
    current = start
    print(current)

    while True:

        neighbors = graph[current]

        if not neighbors:
            break

        best = current

        for neighbor in neighbors:

            if heuristics[neighbor] < heuristics[best]:
                best = neighbor

        if best == current:
            break

        current = best
        print(current)

        if current == goal:
            break

#HillClimb para nodo bidireccional
def hillClimbingForUndirectionalGraph(graph, start, goal):

    heuristics = calculateHeuristics(graph, goal)

    current = start

    print(current)

    while True:
        neighbors = graph[current]
        if not neighbors:
            break

        # Buscar el vecino con menor heurística
        best = current
        for neighbor in neighbors:
            if heuristics[neighbor] < heuristics[best]:
                best = neighbor

        if best == current:
            break

        current = best
        print(current)

        if current == goal:
            break

#Convertir el árbol a grafo
def treeToGraph(root):

    graph = {}

    if root is None:
        return graph

    queue = deque([root])

    while queue:

        node = queue.popleft()

        graph[node.value] = []

        if node.left:
            graph[node.value].append(node.left.value)
            queue.append(node.left)

        if node.right:
            graph[node.value].append(node.right.value)
            queue.append(node.right)

    return graph

#Método para recorrer el árbol
def hillClimbingForBinaryTree(root, start, goal):

    graph = treeToGraph(root)

    heuristics = calculateHeuristics(graph, goal)

    current = start

    print(current)

    while True:

        neighbors = graph[current]

        if not neighbors:
            break

        best = current

        for neighbor in neighbors:

            if heuristics[neighbor] < heuristics[best]:
                best = neighbor

        if best == current:
            break

        current = best
        print(current)

        if current == goal:
            break