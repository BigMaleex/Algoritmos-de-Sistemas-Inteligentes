from app.algorithms.BinaryTree import BinaryTreeMenu
from app.algorithms.DecisionTreeRegression import DecisionTreeRegression
from app.algorithms.Graphs import GraphMenu
from app.algorithms.KNeighbors import KNeighborsClassifier
from app.algorithms.LogisticRegression import LogisticRegressionExample


class Menu:

    def showMenu(self):

        while True:

            option = int(input(

                "Selecciona una opción:\n"
                "1- Grafos\n"
                "2- Arboles binarios\n"
                "2- Aprendizaje supervisado\n"
                "3- Regresión de arboles de decisión\n"
                "4- Regresión logística\n"
                "5- Arboles aleatorios\n"
                "6- Salir\n"

            ))

            match (option):
                case 1:

                    graph = GraphMenu()
                    graph.graphMenu()

                case 2:

                    binaryTree = BinaryTreeMenu()
                    binaryTree.BinaryTreeMenu()

                case 3:

                    kNeighbors = KNeighborsClassifier()
                    kNeighbors.run()

                case 4:

                    logisticRegression = LogisticRegressionExample()
                    logisticRegression.run()

                case 5:

                    decisionTreeRegression = DecisionTreeRegression()
                    decisionTreeRegression.run()

                case 6:

                    exit()

                case _:
                    print(f"Por favor selecciona una opción valida, la opción {option} no está en el menú")
                    self.showMenu()