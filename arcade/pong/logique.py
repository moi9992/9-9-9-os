LARGEUR = 800
HAUTEUR = 600
LARGEUR_RAQUETTE = 10
HAUTEUR_RAQUETTE = 80
TAILLE_BALLE = 10

balle_x = LARGEUR // 2
balle_y = HAUTEUR // 2
vitesse_x = 5
vitesse_y = 3


def bouger_balle():
    global balle_x, balle_y, vitesse_x, vitesse_y
    balle_x += vitesse_x
    balle_y += vitesse_y
    if balle_y <= 0 or balle_y + TAILLE_BALLE >= HAUTEUR:
        vitesse_y = vitesse_y * -1
