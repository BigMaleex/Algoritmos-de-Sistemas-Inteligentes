# Importa la biblioteca numpy para trabajar con arreglos numéricos
import numpy as np

# Importa el modelo de regresión logística de scikit-learn
from sklearn.linear_model import LogisticRegression


class LogisticRegressionExample:

    # Método que ejecuta el ejemplo de regresión logística
    def run(self):

        # Datos de entrada (horas estudiadas)
        X = np.array([[1], [2], [3], [4], [5], [6]])

        # Resultados esperados (0 = no aprueba, 1 = aprueba)
        y = np.array([0, 0, 0, 1, 1, 1])

        # Se crea el modelo de regresión logística
        model = LogisticRegression()

        # El modelo aprende la relación entre X y y
        model.fit(X, y)

        # Nuevo dato para probar el modelo
        new_data = np.array([[3.5]])

        # Predicción del modelo
        prediction = model.predict(new_data)

        # Mostrar resultado
        print("Predicción (0 = no aprueba, 1 = aprueba):", prediction[0])