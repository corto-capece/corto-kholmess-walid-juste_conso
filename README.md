## Installation et lancement du jeu

### Cloner et se rendre dans le dépôt

SSH :

```bash
git clone git@github.com:corto-capece/corto-kholmess-walid-juste_conso.git
```

HTTPS :

```bash
git clone <https://github.com/corto-capece/corto-kholmess-walid-juste_conso.git>
```

puis :

```bash
cd corto-kholmess-walid-juste_conso
```

### Installer les bibliothèques (si nécessaire)

```bash
python -m pip install pandas scikit-learn
```

## Lancement du jeu

Vérifier que votre arborescence est la suivante :

```
C:.
└───corto-kholmess-walid-juste_conso
    ├── cars.csv
    └── game.py
```

Lancer ensuite le jeu :

```bash
py game.py
```

## Ce que j'ai compris à propos de l'IA

### 1. Une IA est un programme informatique que l'on entraîne à partir de données et de méthodes d'apprentissage

### 2. Le Machine Learning consiste à entraîner une IA à partir d'exemples

### 3. Il faut séparer les données d'entraînement des données de test (80% pour l'entraînement, 20% pour le test)

### 4. Une IA ne "comprend pas" les données, mais exploite des formules mathématiques pour produire des résultats

### 5. Elle n'est pas infaillible, la précision de ses prédictions dépend fortement de la qualité et du choix de ses données ainsi que de son modèle d'entraînement