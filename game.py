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


def play_game(modele, test, nb_rounds=5):
    cars = test.sample(nb_rounds)
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []

    # Affichage des infos de la voiture et demande d'une estimation à l'utilisateur

    for row_number, (_, car) in enumerate(cars.iterrows(), start=1):
        print(
            f"""
...
Manche {row_number} : {car["car_name"].title()} ({car["model_year"]})
{round(car["weight"] * 1000, 2)} kg, {car["horsepower"]} ch, {car["cylinders"]} cylindres
        """.strip()
        )

        proposition_player = None
        while proposition_player is None:
            proposition_player = read_propositions(
                input("Votre estimation (L/100km) : ")
            )

        # Calcul de la prédiction de l'IA

        proposition_ai = modele.predict(
            pd.DataFrame([car[VARIABLES]], columns=VARIABLES)
        )[0]

        # Comparaison des résultats, mise à jour des scores et des listes d'écarts

        real_value = car[TARGET]
        errors_player.append(abs(proposition_player - real_value))
        errors_ai.append(abs(proposition_ai - real_value))

        result = compare(proposition_player, proposition_ai, real_value)
        if result == "player":
            score_player += 1
        elif result == "ai":
            score_ai += 1

        # Affichage du résultat

        print(
            f"""
Vraie consommation : {real_value:.2f} L/100km
Vous : {proposition_player:.2f} L/100km
IA : {proposition_ai:.2f} L/100km
-> gagnant : {result}
Score : Vous {score_player} - {score_ai} IA
        """.strip()
        )

        # Affichage de l'erreur moyenne de chaque joueur

    print(
        f"""
...
Partie terminée !
Score final : Vous {score_player} - {score_ai} IA
Votre erreur moyenne : {round(sum(errors_player) / len(errors_player), 2)} L/100km
Erreur moyenne de l'IA : {round(sum(errors_ai) / len(errors_ai), 2)} L/100km
    """.strip()
    )


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)
