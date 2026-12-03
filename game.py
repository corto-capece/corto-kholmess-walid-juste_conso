import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def train_ai(path="cars.csv"):
    data = pd.read_csv(path)
    data = data.dropna(subset=["mpg", "weight", "horsepower", "displacement"])
    data["name"] = data["car_name"]
    data["year"] = data["model_year"]
    data["weight"] = (data["weight"] * 0.453592).round().astype(int)
    data["cylinders"] = (data["displacement"] * 16.3871).round().astype(int)
    data["conso_l100km"] = (235.215 / data["mpg"]).round(1)

    X = data[VARIABLES]
    y = data[TARGET]

    x_train, x_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(x_train, y_train)

    test = data.loc[x_test.index]
    return model, test


def read_propositions(text):
    text = text.replace(",", ".")
    try:
        nombre = float(text)
        if nombre > 0:
            return nombre
        else:
            return None
    except ValueError:
        return None


def compare(proposition_player, proposition_ai, real_value):
    ecart_player = abs(proposition_player - real_value)
    ecart_ai = abs(proposition_ai - real_value)

    if ecart_player < ecart_ai:
        return "player"
    elif ecart_ai < ecart_player:
        return "ai"
    else:
        return "draw"


def play_game(model, test, nb_rounds=5):
    cars = test.sample(nb_rounds)
    score_player = 0
    score_ai = 0
    errors_player = []
    errors_ai = []

    manche = 1
    for _, car in cars.iterrows():
        print()
        print(
            f"Manche {manche} : {car['name']} ({car['year']}) - {car['weight']} kg, {car['horsepower']} ch, {car['cylinders']} cm3"
        )

        proposition_player = None
        while proposition_player is None:
            saisie = input("Votre estimation (L/100 km) : ")
            proposition_player = read_propositions(saisie)

        tableau_voiture = pd.DataFrame([car[VARIABLES]])
        proposition_ai = model.predict(tableau_voiture)[0]
        real_value = car[TARGET]

        gagnant = compare(proposition_player, proposition_ai, real_value)

        if gagnant == "player":
            score_player = score_player + 1
        elif gagnant == "ai":
            score_ai = score_ai + 1

        ecart_player = abs(proposition_player - real_value)
        ecart_ai = abs(proposition_ai - real_value)
        errors_player.append(ecart_player)
        errors_ai.append(ecart_ai)

        print(
            "Vraie conso :",
            round(real_value, 1),
            "| Vous :",
            round(proposition_player, 1),
            "| IA :",
            round(proposition_ai, 1),
            "-> gagnant :",
            gagnant,
        )
        print("Score : vous", score_player, "-", score_ai, "IA")

        manche = manche + 1

    moyenne_player = sum(errors_player) / len(errors_player)
    moyenne_ai = sum(errors_ai) / len(errors_ai)

    print()
    print("Partie terminée !")
    print("Votre erreur moyenne :", round(moyenne_player, 2), "L/100 km")
    print("Erreur moyenne de l'IA :", round(moyenne_ai, 2), "L/100 km")


if __name__ == "__main__":
    model, test = train_ai()
    play_game(model, test)