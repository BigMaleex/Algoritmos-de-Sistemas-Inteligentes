from app.algorithms.BinaryTree import BinaryTreeMenu
from app.algorithms.DecisionTreeRegression import DecisionTreeRegression
from app.algorithms.Graphs import GraphMenu
from app.algorithms.KNeighbors import KNeighborsClassifier
from app.algorithms.LogisticRegression import LogisticRegressionExample
from app.algorithms.Vision import DetectorRoboflow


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
                "6- Detector de objetos"
                "7- Salir\n"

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

                    detector = DetectorRoboflow(
                        api_key="MHi89LKo8UYHhz6",
                        workspace="maleex",
                        project_name="detector",
                        version=3,
                        url_cam="http://192.168.100.106:4747/0"
                    )


                    try:
                        detector.iniciar_deteccion()
                    except Exception as e:
                        print(f"Error en el sistema: {e}")
                    finally:
                        detector.detener()

                case 7:

                    exit()

                case _:
                    print(f"Por favor selecciona una opción valida, la opción {option} no está en el menú")
                    self.showMenu()