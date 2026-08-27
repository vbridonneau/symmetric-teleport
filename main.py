"""
Téléportation symétrique — visualisation interactive
=====================================================
 
Trois punaises sont posées sur une grille infinie affichée comme un damier
(façon échiquier). Le seul déplacement autorisé est la *téléportation
symétrique* : une punaise P1 peut sauter par-dessus une autre punaise P2 et
atterrir de l'autre côté, à la position 2*P2 - P1 (autrement dit P2 est le
milieu du segment [P1 P1']).
 
Utilisation :
  - 1er clic sur une punaise      -> on la sélectionne (elle passe en doré).
  - 2e clic sur une AUTRE punaise -> la punaise sélectionnée saute par-dessus
    elle (téléportation symétrique).
  - clic dans le vide             -> annule la sélection courante.
 
Les cases déjà quittées par une punaise sont marquées (vert plus vif + croix
bleue), ce qui permet de visualiser l'ensemble des cases atteignables.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, MultipleLocator
from matplotlib.patches import Rectangle, Circle
from matplotlib.colors import to_rgb

def edge_for(facecolor):
    """Renvoie une couleur de liseré contrastée avec la couleur de fond donnée.
     
    On calcule la luminance perçue du fond (moyenne pondérée des canaux R, G, B,
    l'œil étant surtout sensible au vert), puis on renvoie un liseré foncé sur un
    fond clair et un liseré clair sur un fond foncé.
    """
    r, g, b = to_rgb(facecolor)
    luminance = 0.2126*r + 0.7152*g + 0.0722*b
    return '#333333' if luminance > 0.5 else '#dddddd'

class Board:
    def __init__(self, positions):
        self.pos = [np.array(p, dtype=int) for p in positions]  # 3 punaises
        self.selected = None                                    # P1 en attente
        self.fig, self.ax = plt.subplots()
        self.ax.set_aspect('equal')
        self.fig.canvas.mpl_connect('button_press_event', self.onclick)
        self.locator = MultipleLocator(1)
        self.visited = []
        self.draw()

    def bug_at(self, cell):
        """Renvoie l'indice de la punaise située sur la case `cell`, ou None."""
        for i, p in enumerate(self.pos):
            if np.array_equal(p, cell):
                return i
        return None

    def onclick(self, event):
        if event.inaxes is not self.ax:      # clic hors du graphe
            self.selected = None
            return
        cell = np.array([round(event.xdata), round(event.ydata)])
        i = self.bug_at(cell)
        print(i)
        if i is None:
            self.selected = None             # clic dans le vide -> on annules
        else:
            if self.selected is None or self.selected == i:
                self.selected = i                # 1er clic : la punaise qui bouge
            else:
                self.visited.append([c for c in self.pos[self.selected]])
                pivot, mover = self.pos[i], self.pos[self.selected]
                self.pos[self.selected] = 2*pivot - mover   # tp symétrique
                self.selected = None
        self.draw()

    def has_been_visited(self, x, y):
        """Indique si la case (x, y) a déjà été quittée par une punaise."""
        for coord in self.visited:
            if coord[0] == x and coord[1] == y:
                return True
        return False

    def coordmax(self, axis_id):
        """Plus grande coordonnée absolue occupée sur l'axe donné (+1 de marge).

        Sert à dimensionner le damier et la fenêtre pour englober toutes les
        punaises et toutes les cases visitées.
        """
        return max(map(lambda p : abs(p[axis_id]), self.pos + self.visited)) + 1

    def draw_lichess_like(self):
        """Dessine le damier et marque les cases déjà visitées."""
        xmax = self.coordmax(0)
        ymax = self.coordmax(1)

        for xcell in range(-xmax - 1, xmax + 2):
            for ycell in range(-ymax - 1, ymax + 2):
                # Couleur de la case selon la parité (xcell + ycell) -> damier.
                # Une seconde paire de verts, plus vive, signale les cases visitées.
                visited = self.has_been_visited(xcell, ycell)
                facecolor = '#f0d9b5' if (xcell + ycell) % 2 == 0 else '#4a7c3f'
                if visited:
                    facecolor = '#c8e890' if (xcell + ycell) % 2 == 0 else "#5fa030"
                cell = Rectangle(
                    (xcell - .5, ycell - .5),
                    1, 1,
                    facecolor=facecolor) 
                self.ax.add_patch(cell)
                if visited:
                    length = .25
                    self.ax.plot((xcell - length, xcell + length), (ycell, ycell), color="blue")
                    self.ax.plot((xcell, xcell), (ycell - length, ycell + length), color="blue")

    def draw(self):
        """Efface tout et redessine : damier, cases visitées, puis punaises."""
        self.ax.clear()

        self.draw_lichess_like()

        for i, pos in enumerate(self.pos):
            pin_color = "#e6b800" if not self.selected is None and self.selected == i else "#2b2b2b"
            print(to_rgb(pin_color))
            pin = Circle(pos, 0.3, facecolor=pin_color, edgecolor=edge_for(pin_color), linewidth=2)
            self.ax.add_patch(pin)

        self.fig.canvas.mpl_connect("button_press_event", self.onclick)

        xmax = self.coordmax(0)
        ymax = self.coordmax(1)

        self.ax.set_xlim((-xmax, xmax))
        self.ax.set_ylim((-ymax, ymax))

        self.ax.set_aspect("equal")
        self.ax.axis("off")

        self.fig.canvas.draw_idle()

if __name__ == "__main__":
    positions = [[0, 0], [0, 1], [1, 0]]
    board = Board(positions)
    plt.show()