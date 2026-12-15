LARGEUR = 800
HAUTEUR = 600
LARGEUR_RAQUETTE = 10
HAUTEUR_RAQUETTE = 80
TAILLE_BALLE = 10
RAQUETTE_JOUEUR_X = 20
RAQUETTE_ORDI_X = LARGEUR - 20 - LARGEUR_RAQUETTE
VITESSE_RAQUETTE = 6

balle_x = LARGEUR // 2
balle_y = HAUTEUR // 2
vitesse_x = 5
vitesse_y = 3
raquette_joueur_y = (HAUTEUR // 2) - (HAUTEUR_RAQUETTE // 2)
raquette_ordi_y = (HAUTEUR // 2) - (HAUTEUR_RAQUETTE // 2)


def bouger_balle():
    global balle_x, balle_y, vitesse_x, vitesse_y
    balle_x += vitesse_x
    balle_y += vitesse_y
    if balle_y <= 0 or balle_y + TAILLE_BALLE >= HAUTEUR:
        vitesse_y = vitesse_y * -1


def bouger_joueur(sens):
    global raquette_joueur_y
    raquette_joueur_y += sens * VITESSE_RAQUETTE
    raquette_joueur_y = max(raquette_joueur_y, 0)
    raquette_joueur_y = min(raquette_joueur_y, HAUTEUR - HAUTEUR_RAQUETTE)
