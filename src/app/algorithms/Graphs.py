from app.algorithms.BFS import BFSForGraph
from app.algorithms.DFS import DFSForGraph
from app.algorithms.HillClimbing import *


class DirectionalGraph:

    #Constructor (se inicializa con cada instancia de la clase)
    def __init__(self):

        #Lista que almacenará cada nodo
        self.graph = {}

    #Método para añadir un nodo a la lista
    def addNode(self, node):

        #Si un nodo no está en la lista lo añade
        if node not in self.graph:

            self.graph[node] = []

    #Método que se encarga de añadir una arista
    def addEdge(self, nodeOrigin, nodeDestination):

        #Si el nodo de origen no está en la lista, lo añade
        if nodeOrigin not in self.graph:

            self.addNode(nodeOrigin)

        #Si el nodo de destino no stá en la lista, lo añade
        if nodeDestination not in self.graph:

            self.addNode(nodeDestination)

        #Por último, si todo está siendo correcto, se agrega la arista
        self.graph[nodeOrigin].append(nodeDestination)

    #Imprimir grafo
    def printGraph(self):

        #Recorrer toda la lista
        for node in self.graph:

                print(f"{node} -> {self.graph[node]}")

    #Mostrat vecinos de un nodo
    def showNeighbors(self, node):

        #Verificar si el nodo existe
        if node in self.graph:

            #imprimir vecinos
            print(f"Los vecinos del nodo {node} son:\n{node} -> {self.graph[node]}")

        #Si no existe
        else:

            #Imprimir mensaje de error
            print(f"el nodo {node} no está registrado, por favor registralo e intentalo nuevamente")

    #Verificar si graph esta vació, retorna true si es nulo o está vació
    def isBlank (self):

        return not self.graph

    #Obtener el grafo
    def getGraph(self):

        return self.graph

class UndirectedGraph(DirectionalGraph):

    #Método que se encarga de añadir una arista
    def addEdge(self, nodeOrigin, nodeDestination):

        # Si el nodo de origen no está en la lista, lo añade
        if nodeOrigin not in self.graph:

            self.addNode(nodeOrigin)

        # Si el nodo de destino no stá en la lista, lo añade
        if nodeDestination not in self.graph:

            self.addNode(nodeDestination)

        # Por último, si todo está siendo correcto, se agrega la arista pero en ambos lados
        self.graph[nodeOrigin].append(nodeDestination)
        self.graph[nodeDestination].append(nodeOrigin)

class GraphMenu:

    def graphMenu(self):
        #Clase encargada de las acciones de los grafos
        directionalGraph = DirectionalGraph()
        undirectedGraph = UndirectedGraph()

        #Hacemos que se repita infinitamente
        while True:

            #Preguntamos por la opción del usuario
            option = int(input(

                "Selecciona la opción que deseas:\n"
                "1- imprimir grafo\n"
                "2- Añadir/modificar nodo\n"
                "3- Ver vecinos del nodo\n"
                "4- Búsqueda por profundidad (DFS)\n"
                "5- Búsqueda por anchura (BFS)\n"
                "6- Subida a la cima (Hill Climbing)\n"
                "7- Regresar al menú\n"

            ))

            #Hacer x cosa según el usuario escogió
            match(option):

                case 1:

                    #Verificar si el nodo está vació, (no hace falta verificar el otro porque se llenan los dos)
                    if directionalGraph.isBlank():

                        #Imprimir mensaje de error
                        print("No hay ningún nodo registrado, necesitas registrar por lo menos uno para que puedas imprimirlo")

                    else:

                        #Imprimir grafos
                        print("El grafo direccional es:\n")
                        directionalGraph.printGraph()
                        print("\nEl grafo bidireccional es:\n")
                        undirectedGraph.printGraph()
                        print ("\n")

                case 2:

                    #Preguntar el nodo a añadir
                    node = input("¿Cuál es el nodo que deseas añadir o modificar?")

                    #Preguntar los vecinos
                    neighborsString = input(f"¿Cuáles son los nodos vecinos del nodo {node}? agrégalos de la siguiente manera:\"A, B, C\"\n")

                    #Obtener la lista de los vecinos
                    neighbors = self.splitString(neighborsString)

                    for neighbor in neighbors:

                        #Verificamos que el nodo sea distinto del vecino
                        if neighbor != node:
                            directionalGraph.addEdge(node, neighbor)
                            undirectedGraph.addEdge(node, neighbor)

                case 3:

                    neighbor = input("¿De qué nodo quieres ver los vecinos?\n")

                    print(f"Los vecinos del nodo {neighbor} en el grafo direccional es:\n")
                    directionalGraph.showNeighbors(neighbor)


                    print(f"Los vecinos del nodo {neighbor} en el grafo bidireccional es:\n")
                    undirectedGraph.showNeighbors(neighbor)
                    print("\n")

                case 4:

                    startNode = input ("¿De qué nodo quieres que empiece la búsqueda?\n")

                    undirGraph = undirectedGraph.getGraph()
                    dirGraph = directionalGraph.getGraph()

                    #Verificar que el nodo exista en el nodo unidireccional (no es necesario en ambos ya, que se llenan ambos a la vez)
                    if startNode in undirGraph:

                        print(f"El recorrido mediante la búsqueda por profundidad (DFS) a partir del nodo {startNode} en el grafo direccional es:\n")
                        DFSForGraph(dirGraph, startNode, set())
                        print(f"El recorrido mediante la búsqueda por profundidad (DFS) a partir del nodo {startNode} en el grafo bidireccional es:\n")
                        DFSForGraph(undirGraph, startNode, set())

                    else:

                        #Informar que no existe
                        print(f"El nodo {startNode} no existe en el grafo")

                case 5:

                    startNode = input("¿De qué nodo quieres que empiece la búsqueda?\n")

                    undirGraph = undirectedGraph.getGraph()

                    dirGraph = directionalGraph.getGraph()

                    #Verificar que el nodo exista en el grafo unidireccional (no es necesario en ambos ya, que se llenan ambos a la vez)
                    if startNode in undirGraph:

                        print(f"El recorrido mediante la búsqueda por anchura (BFS) a partir del nodo {startNode} en el grafo direccional es:\n")
                        BFSForGraph(dirGraph, startNode)
                        print(f"El recorrido mediante la búsqueda por anchura (BFS) a partir del nodo {startNode} en el grafo bidireccional es:\n")
                        BFSForGraph(undirGraph, startNode)

                    else:

                        #Informar que no existe
                        print(f"El nodo {startNode} no existe en el grafo")

                case 6:

                    startNode = input("¿De qué nodo quieres que empiece la búsqueda?\n")

                    endNode = input("¿Hasta que nodo quieres que llegue?")

                    undirGraph = undirectedGraph.getGraph()

                    dirGraph = directionalGraph.getGraph()

                    # Verificar que los nodos existan en el grafo unidireccional (no es necesario en ambos ya, que se llenan ambos a la vez)
                    if startNode in undirGraph and endNode in undirGraph:

                        print(f"El recorrido mediante la búsqueda de ascenso de montaña a partir del nodo {startNode} en el grafo direccional es:\n")

                        hillClimbingForDirectionalGraph(dirGraph, startNode, endNode)

                        print(f"El recorrido mediante la búsqueda de ascenso de montaña a partir del nodo {startNode} en el grafo bidireccional es:\n")

                        hillClimbingForUndirectionalGraph(undirGraph, startNode, endNode)

                    else:

                        # Informar que no existe
                        print(f"El nodo {startNode} no existe en el grafo")

                case 7:

                    break

                case _:

                    print(f"La opción {option} no existe, inténtalo de nuevo")



    #Parte el string para que pueda retornar una lista con los nodos
    def splitString(self, input):

        return [x.strip() for x in input.split(",")]