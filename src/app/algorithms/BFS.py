from collections import deque

#Método para recorrer un árbol binario por anchura
def BFSForBinaryTree(root):

    #Si la raíz es nula, no hace nada
    if root is None:
        return

    #Crea una cola con la raíz como inicio
    queue = deque([root])

    #Mientras la cola no esté vacía
    while queue:

        #Saca el nodo de la cola y le da el valor a la variable
        node = queue.popleft()

        #Imprime el nodo que sacó
        print(node.value)

        #Si tiene un nodo a la izquierda, lo añade a la cola
        if node.left:

            queue.append(node.left)

        #Si tiene un nodo a la derecha, lo añade a la cola
        if node.right:

            queue.append(node.right)

#Método para recorrer un grafo por anchura
def BFSForGraph(graph, start):

    #Crea una lista de nodos visitados
    visited = set()

    #Crea una cola con el nodo de inicio
    queue = deque([start])

    #Mientras la cola no esté vacía
    while queue:

        #Saca el nodo de la cola y le da el valor a la variable
        node = queue.popleft()

        #Si el nodo no ha sido visitado
        if node not in visited:

            #Imprime el nodo
            print(node.value)

            #Extrae todos sus nodos adyacentes
            for neighbor in graph[node]:

                if neighbor not in visited:

                    #Se añade el nodo a los visitados para no agregarlo en la cola
                    visited.add(neighbor)

                    #añade el vecino a la cola
                    queue.append(neighbor)

