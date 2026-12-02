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
    X_train, X_test, y_train, _y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Entraînement du modèle

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    # Récupération des voitures de test avec leurs noms

    test = cars.loc[X_test.index, ["car_name", "model_year", *VARIABLES, TARGET]]

    return modele, test


def read_propositions(text):

    # Valide et nettoie la saisie de l'utilisateur

    text = text.replace(",", ".")
    try:
        text = float(text)
    except ValueError:
        return None

    if text <= 0:
        return None

    return text


def compare(proposition_player, proposition_ai, real_value):

    # Calcule l'écart des propositions du joueur et de l'IA avec la vraie valeur

    diff_player = abs(proposition_player - real_value)
    diff_ai = abs(proposition_ai - real_value)

    if diff_player < diff_ai:
        return "player"
    elif diff_ai < diff_player:
        return "ai"
    else:
        return "draw"
