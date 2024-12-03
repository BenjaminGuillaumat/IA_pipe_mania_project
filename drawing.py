import tkinter as tk
from PIL import Image, ImageTk  # Nécessaire pour la rotation des images

# Taille des cellules dans l'interface
CELL_SIZE = 20

# Dictionnaire pour stocker les images et leurs rotations
PIECE_IMAGES = {}


def _load_images():
    """Charge les images pour les pièces et leurs rotations."""
    for i in range(0, 9):  # Les pièces sont numérotées de 1 à 8
        # Charger l'image originale avec Pillow
        image = Image.open(f"./assets/piece_{i}.png").resize((CELL_SIZE, CELL_SIZE), Image.Resampling.LANCZOS)

        # Générer les rotations et les stocker dans le dictionnaire
        PIECE_IMAGES[i] = {
            0: ImageTk.PhotoImage(image),  # 0° rotation
            1: ImageTk.PhotoImage(image.rotate(-90, expand=True)),  # 90° rotation
            2: ImageTk.PhotoImage(image.rotate(-180, expand=True)),  # 180° rotation
            3: ImageTk.PhotoImage(image.rotate(-270, expand=True))  # 270° rotation
        }


def _draw_state(canvas, state):
    """Dessine la grille de jeu sur le canevas."""
    canvas.delete("all")  # Effacer l'ancien contenu
    rows, cols = len(state), len(state[0])

    for i in range(rows):
        for j in range(cols):
            x1, y1 = j * CELL_SIZE, i * CELL_SIZE

            # Récupération des données de la cellule
            cell = state[i][j]
            piece_type, rotation, _ = cell

            # Si la pièce a une image associée, l'afficher avec la rotation correspondante
            if piece_type in PIECE_IMAGES and rotation in PIECE_IMAGES[piece_type]:
                image = PIECE_IMAGES[piece_type][rotation]
                canvas.create_image(x1, y1, anchor=tk.NW, image=image)
            else:
                # Dessiner un rectangle blanc pour les cellules vides ou inconnues
                canvas.create_rectangle(
                    x1, y1, x1 + CELL_SIZE, y1 + CELL_SIZE, fill="white", outline="black"
                )


def _update_interface(state, canvas):
    """Met à jour l'interface graphique avec la grille actuelle."""
    _draw_state(canvas, state)


def draw(state):
    """Programme principal pour afficher l'interface graphique."""
    root = tk.Tk()
    root.title("Jeu de Tuyauterie")

    # Charger les images avant d'afficher l'interface
    _load_images()

    # Dimensions de la grille
    rows, cols = len(state), len(state[0])
    canvas_width, canvas_height = cols * CELL_SIZE, rows * CELL_SIZE

    # Création du canevas
    canvas = tk.Canvas(root, width=canvas_width, height=canvas_height)
    canvas.pack()

    # Afficher la grille initiale
    _update_interface(state, canvas)

    # Lancer la boucle principale
    root.mainloop()


if __name__ == "__main__":
    # Exemple de grille
    state = [
        [(5, 1, 0), (3, 2, 0), (4, 3, 0), (6, 2, 0), (3, 2, 0)],
        [(4, 3, 0), (1, 0, 0), (6, 2, 0), (6, 3, 0), (5, 0, 0)],
        [(4, 0, 0), (6, 1, 0), (6, 0, 0), (3, 3, 0), (5, 0, 0)],
        [(3, 0, 0), (1, 0, 0), (5, 1, 0), (6, 2, 0), (6, 3, 0)],
        [(2, 0, 0), (4, 2, 0), (2, 0, 0), (4, 2, 0), (3, 0, 0)],
    ]
    draw(state)
