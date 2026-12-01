import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)

    # Conversion des valeurs du tableau

    cars["weight"] = cars["weight"] / 2204.6
    cars[TARGET] = 235.215 / cars["mpg"]

    # Création des variables d'entraînement et des variables de test

    X = cars[VARIABLES]
    y = cars[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(  # noqa: RUF059
        X, y, test_size=0.2, random_state=42
    )

    # Entraînement du modèle

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    # Récupération des voitures de test avec leurs noms

    test = cars.loc[
        X_test.index, ["car_name", TARGET, "weight", "horsepower", "cylinders"]
    ]

    return modele, test
