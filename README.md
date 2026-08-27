# Téléportation symétrique

Petit outil interactif (Python + matplotlib) pour explorer un problème de
combinatoire géométrique : trois « punaises » se déplacent sur une grille
infinie, et l'on cherche à visualiser quelles cases elles peuvent atteindre.

![Aperçu du plateau](demo.png)

## Le problème

Trois punaises occupent des cases entières du plan. Le **seul** déplacement
autorisé est la *téléportation symétrique* : une punaise `P1` peut sauter
par-dessus une autre punaise `P2` et atterrir de l'autre côté, en

```
P1' = 2*P2 - P1
```

Autrement dit, `P2` devient le milieu du segment `[P1 P1']`. La question de fond :
**quelles cases sont atteignables** en partant d'une configuration donnée ?

À partir de la position initiale `(0,0)`, `(0,1)`, `(1,0)`, deux invariants
contraignent le résultat :

- **Parité individuelle.** Chaque punaise garde sa classe `(x mod 2, y mod 2)`
  pour toujours, puisque `2*P2 - P1 ≡ -P1 ≡ P1 (mod 2)`. Aucune punaise ne
  visite donc jamais une case `(impair, impair)`.
- **Aire du triangle.** L'aire (signée) du triangle formé par les trois punaises
  est invariante en valeur absolue : chaque coup en inverse seulement
  l'orientation.

Réunies, les trois punaises couvrent exactement le complémentaire des cases
`(impair, impair)` — c'est ce que l'outil fait apparaître à l'œil au fur et à
mesure des coups.

## Installation

Il faut Python 3 (≥ 3.8) et deux bibliothèques : `numpy` et `matplotlib`.

```bash
# (optionnel mais recommandé) un environnement virtuel isolé
python3 -m venv .venv
source .venv/bin/activate        # sous Windows : .venv\Scripts\activate

pip install -r requirements.txt
```

## Utilisation

```bash
python symmetric_teleport.py
```

Une fenêtre s'ouvre avec le damier et les trois pions. Les commandes sont
uniquement à la souris :

- **1er clic sur une punaise** → on la sélectionne (elle passe en doré).
- **2e clic sur une autre punaise** → la punaise sélectionnée saute par-dessus
  elle (téléportation symétrique).
- **clic dans le vide** → annule la sélection courante.

Les cases déjà quittées par une punaise sont marquées d'un fond vert vif et
d'une croix bleue : c'est la trace des cases atteintes.

### Depuis un notebook Jupyter

Le mode d'affichage par défaut (`inline`) ne transmet pas les clics. Il faut un
backend interactif, à mettre en tête de notebook :

```python
%matplotlib qt      # ou : %matplotlib widget
```

## Limitations connues

- Les coordonnées peuvent croître très vite (chaque coup peut doubler une
  distance). Comme le damier est redessiné en entier à chaque coup, la fenêtre
  et le nombre de cases dessinées grandissent avec, ce qui finit par ralentir
  l'affichage après beaucoup de téléportations « fuyantes ».
- L'ensemble « cases visitées » recense les cases *quittées* par une punaise,
  pas les cases actuellement occupées.

## Structure

```
symmetric_teleport.py   # tout le programme (classe Board + rendu + interaction)
requirements.txt        # dépendances
demo.png                # capture d'écran utilisée dans ce README
```