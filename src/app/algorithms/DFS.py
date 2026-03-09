#Método encargado de recorrer un arból binario por profundidad
def DFSForBinaryTree(node):

    #Verifica si el nodo es nulo
    if node is None:

        return

    #Imprime el valor del nodo
    print(node.value)

    #Hace recursividad con los nodos de la izquierda
    DFSForBinaryTree(node.left)

    #Cuando ya no hay más lo hace con los de la derecha
    DFSForBinaryTree(node.right)

#Método encargado de recorrer un grafo por profundidad
def DFSForGraph(graph, node, visited):

    #si el nodo fue visitado, se rompe
    if node in visited:

        return

    #Imprime el nodo visitado
    print(node)

    #Añade el nodo a la lista
    visited.add(node)

    #Obtiene los vecinos del nodo
    for neighbor in graph[node]:

        #Vuelve a llamar al método con cada nodo para visitarlo
        DFSForGraph(graph, neighbor, visited)