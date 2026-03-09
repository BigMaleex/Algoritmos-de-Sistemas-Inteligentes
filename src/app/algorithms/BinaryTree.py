from app.algorithms.BFS import BFSForBinaryTree
from app.algorithms.DFS import DFSForBinaryTree
from app.algorithms.HillClimbing import *
from collections import deque


class Node:

    #Definir el nodo
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinaryTree:

    def __init__(self):

        self.root = None

    #Método para encontrar los nodos
    def findNode(self, value):

        if self.root is None:
            return None

        queue = deque([self.root])

        while queue:

            current = queue.popleft()

            if current.value == value:
                return current

            if current.left:
                queue.append(current.left)

            if current.right:
                queue.append(current.right)

        return None

    #Método para añadir sus hijos
    def addChild(self, parentValue, childValue, side):

        parent = self.findNode(parentValue)

        if parent is None:
            print("El nodo padre no existe")
            return

        if side == "left":

            if parent.left is None:
                parent.left = Node(childValue)
                print("Hijo izquierdo agregado")
            else:
                print("Ese nodo ya tiene hijo izquierdo")

        elif side == "right":

            if parent.right is None:
                parent.right = Node(childValue)
                print("Hijo derecho agregado")
            else:
                print("Ese nodo ya tiene hijo derecho")

    #Crear la raíz
    def setRoot(self, value):

        if self.root is None:

            self.root = Node(value)

            print("Raíz creada")

        else:

            print("La raíz ya existe")

    #Imprimir árbol
    def printTree(self):

        if self.root is None:
            return

        queue = deque([self.root])

        while queue:

            node = queue.popleft()
            print(node.value, end=" ")

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

class BinaryTreeMenu:

    def BinaryTreeMenu(self):

        binaryTree = BinaryTree()

        # Hacemos que se repita infinitamente
        while True:
            # Preguntamos por la opción del usuario
            option = int(input(

                "Selecciona la opción que deseas:\n"
                "1- Imprimir árbol\n"
                "2- Añadir/modificar nodo hijo\n"
                "3- Crear el nodo raíz\n"
                "4- Búsqueda por profundidad (DFS)\n"
                "5- Búsqueda por anchura (BFS)\n"
                "6- Subida a la cima (Hill Climbing)\n"
                "7- Regresar al menú\n"

            ))

            match(option):

                case 1:

                    binaryTree.printTree()

                case 2:

                    fatherNode = input ("¿Quién es el padre del nodo que deseas añadir?\n")

                    childNode = input (f"¿Qué nodo deseas añadir como hijo para el nodo {fatherNode}?\n")

                    side = input(f"¿De qué lado quieres que se añada el nodo {childNode}?¿Izquierda o derecha?")

                    side = side.lower()

                    if side != "derecha" and side != "izquierda":

                        while True:

                            side = input (f"¿De qué lado quieres que se añada el nodo {childNode}?¿Izquierda o derecha?")

                            side = side.lower()

                            if side == "izquierda" or side == "derecha":

                                break

                    if side == "izquierda":

                        side = "left"

                    else:

                        side = "right"

                    binaryTree.addChild(fatherNode, childNode, side)

                case 3:

                    root = input ("¿Qué nodo quieres que sea el nodo raíz?")

                    binaryTree.setRoot(root)

                case 4:

                    DFSForBinaryTree(binaryTree)

                case 5:

                    BFSForBinaryTree(binaryTree)

                case 6:

                    startNode = input("¿En qué nodo quieres comenzar?")

                    endNode = input ("¿En qué nodo quieres terminar?")

                    #Verificar si ambos existen en el arbol
                    if binaryTree.findNode(startNode) is not None and binaryTree.findNode(endNode) is not None:

                        hillClimbingForBinaryTree(treeToGraph(binaryTree),startNode,endNode)

                    else:

                        print ("Alguno de los nodos que ingresaste no existe, intentalo de nuevo")

                case 7:

                    break

                case _:

                    print (f"La opción {option} no existe, inténtalo de nuevo")




