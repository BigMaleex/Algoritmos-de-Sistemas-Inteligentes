# Importa numpy para trabajar con arreglos numéricos
import numpy as np

# Importa el modelo de árbol de decisión para regresión
from sklearn.tree import DecisionTreeRegressor

class DecisionTreeRegression:

    def run (self):
        # Datos de entrenamiento (X)
        # Cada valor representa el tamaño de una casa en metros cuadrados
        X = np.array([[50], [60], [70], [80], [90], [100]])

        # Valores reales (y)
        # Cada valor representa el precio de la casa en miles
        y = np.array([150, 180, 200, 240, 260, 300])

        # Se crea el modelo de árbol de decisión para regresión
        model = DecisionTreeRegressor()

        # Se entrena el modelo usando los datos de entrada X y los precios reales y
        # El árbol aprende cómo dividir los datos para predecir precios
        model.fit(X, y)

        # Nuevo dato para probar el modelo
        # Una casa de 85 metros cuadrados
        new_house = np.array([[85]])

        # El modelo predice el precio de la casa
        prediction = model.predict(new_house)

        # Se imprime el precio estimado
        print("Precio estimado de la casa:", prediction[0])