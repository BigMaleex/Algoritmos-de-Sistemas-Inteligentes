# Importa numpy para manejar arreglos numéricos
import numpy as np

# Importa el algoritmo K-Nearest Neighbors de scikit-learn
from sklearn.neighbors import KNeighborsClassifier

class KNeighborsClassifier:

    def run(self):
        # Datos de entrenamiento (X)
        # Cada sublista representa una flor con dos características:
        # longitud del pétalo y ancho del pétalo
        X = np.array([
            [1.0, 0.2],
            [1.4, 0.3],
            [4.5, 1.5],
            [5.1, 1.8],
            [6.0, 2.2],
            [5.9, 2.3]
        ])

        # Etiquetas o clases (y)
        # 0 representa una flor de tipo A
        # 1 representa una flor de tipo B
        y = np.array([0, 0, 1, 1, 1, 1])

        # Se crea el modelo KNN con k = 3 vecinos
        model = KNeighborsClassifier(n_neighbors=3)

        # Se entrena el modelo con los datos de entrenamiento
        # El algoritmo aprende la relación entre características y clases
        model.fit(X, y)

        # Nueva flor que queremos clasificar
        # longitud del pétalo = 1.2
        # ancho del pétalo = 0.25
        new_flower = np.array([[1.2, 0.25]])

        # El modelo predice a qué clase pertenece la nueva flor
        prediction = model.predict(new_flower)

        # Se imprime la clase predicha
        print("Clase predicha:", prediction[0])