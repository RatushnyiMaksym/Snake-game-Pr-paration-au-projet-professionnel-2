import pygame


class Map:
    """
    Gère la grille, les dimensions, les règles de bordure et les obstacles
    en fonction du map_id choisi.
    """

    def __init__(self, map_id, cell_size=20):
        self.map_id = map_id
        self.cell_size = cell_size

        # Configuration des différentes cartes selon le map_id (1 à 4)
        if map_id == 1:
            # Carte 1 : Classique ouverte (les bords traversent)
            self.width = 20  # Nombre de colonnes (cases)
            self.height = 20  # Nombre de lignes (cases)
            self.wraps = True
            self.obstacles = set()

        elif map_id == 2:
            # Carte 2 : Fermée (les murs tuent le serpent)
            self.width = 20
            self.height = 20
            self.wraps = False
            self.obstacles = set()

        elif map_id == 4:
            # Carte 4 : 25x25 fermée - coins en L, barres latérales et deux T centraux
            self.width = 25
            self.height = 25
            self.wraps = False
            self.obstacles = {
                # Coin supérieur gauche
                (2, 2), (3, 2), (4, 2), (5, 2),
                (2, 3), (2, 4), (2, 5),
                # Coin supérieur droit
                (19, 2), (20, 2), (21, 2), (22, 2),
                (22, 3), (22, 4), (22, 5),
                # Coin inférieur gauche
                (2, 19), (2, 20), (2, 21), (2, 22),
                (3, 22), (4, 22), (5, 22),
                # Coin inférieur droit
                (19, 22), (20, 22), (21, 22), (22, 22),
                (22, 19), (22, 20), (22, 21),
                # Barres latérales
                (2, 11), (2, 12), (2, 13),
                (22, 11), (22, 12), (22, 13),
                # T supérieur (pointe vers le bas)
                (12, 6), (12, 7), (12, 8),
                (9, 9), (10, 9), (11, 9), (12, 9), (13, 9), (14, 9), (15, 9),
                # T inférieur (pointe vers le haut)
                (9, 15), (10, 15), (11, 15), (12, 15), (13, 15), (14, 15), (15, 15),
                (12, 16), (12, 17), (12, 18),
            }

        elif map_id == 3:
            # Carte 3 : 24x24 traversante - couloirs verticaux, poche haute droite et chicanes
            self.width = 24
            self.height = 24
            self.wraps = True
            self.obstacles = {
                # Colonne gauche + extension horizontale basse
                (7, 2), (7, 3), (7, 4), (7, 5), (7, 6), (7, 7), (7, 8),
                (7, 9), (7, 10), (7, 11), (7, 12), (7, 13), (7, 14), (7, 15), (7, 16),
                (4, 16), (5, 16), (6, 16),
                # Colonne centrale-droite + barre horizontale vers la droite
                (14, 2), (14, 3), (14, 4), (14, 5), (14, 6), (14, 7), (14, 8), (14, 9), (14, 10), (14, 11),
                (15, 11), (16, 11), (17, 11), (18, 11), (19, 11), (20, 11),
                # Coin supérieur droit
                (18, 2), (19, 2), (20, 2), (21, 2),
                (21, 3), (21, 4), (21, 5),
                # Segments verticaux inférieurs
                (14, 17), (14, 18), (14, 19), (14, 20), (14, 21),
                (21, 14), (21, 15), (21, 16), (21, 17), (21, 18), (21, 19), (21, 20),
            }
        else:
            raise ValueError("Map ID invalide (doit être entre 1 et 4).")
                # Si la carte est fermée, ajouter les cases de la bordure comme obstacles
        
        if not self.wraps:
            for x in range(self.width):
                self.obstacles.add((x, 0))
                self.obstacles.add((x, self.height - 1))
            for y in range(self.height):
                self.obstacles.add((0, y))
                self.obstacles.add((self.width - 1, y))



    def get_width(self):
        """Retourne la largeur de la carte en nombre de cases."""
        return self.width

    def get_height(self):
        """Retourne la hauteur de la carte en nombre de cases."""
        return self.height

    def get_cell_size(self):
        """Retourne la taille d'une case en pixels."""
        return self.cell_size
        
    def wraps_edges(self):
        """Retourne True si le serpent traverse les bords, False sinon."""
        return self.wraps

    def is_obstacle(self, position):
        """Vérifie si une position (x, y en cases) contient un obstacle."""
        return position in self.obstacles

    def get_center(self):
        """Retourne les coordonnées centrales de la carte pour faire spawn le serpent."""
        return (self.width // 2, self.height // 2)

    
    # Affichage (pygame)
    

    def draw(self, screen):
        """Dessine le fond de la carte, la grille et les obstacles."""

        # 1. Remplir le fond de la fenêtre
        screen.fill((78, 158, 72))

        # 2. Dessiner une grille visuelle discrète
        window_width = self.width * self.cell_size
        window_height = self.height * self.cell_size

        for x in range(0, window_width, self.cell_size):
            for y in range(0, window_height, self.cell_size):
                rect = pygame.Rect(x, y, self.cell_size, self.cell_size)
                pygame.draw.rect(screen, (66, 138, 61), rect, 1) 

        # 3. Dessiner les obstacles s'il y en a
        for obs_x, obs_y in self.obstacles:
            obstacle_rect = pygame.Rect(
                obs_x * self.cell_size,
                obs_y * self.cell_size,
                self.cell_size,
                self.cell_size
            )
            pygame.draw.rect(screen, (122, 74, 40), obstacle_rect) 


