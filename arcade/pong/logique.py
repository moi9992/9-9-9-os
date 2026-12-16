import random

LARGEUR = 800
HAUTEUR = 600
LARGEUR_RAQUETTE = 10
HAUTEUR_RAQUETTE = 80
TAILLE_BALLE = 10
RAQUETTE_JOUEUR_X = 20
RAQUETTE_ORDI_X = LARGEUR - 20 - LARGEUR_RAQUETTE
VITESSE_RAQUETTE = 6
VITESSE_ORDI = 4
SCORE_VICTOIRE = 10


balle_x = LARGEUR // 2
balle_y = HAUTEUR // 2
vitesse_x = -5
vitesse_y = 3
raquette_joueur_y = (HAUTEUR // 2) - (HAUTEUR_RAQUETTE // 2)
raquette_ordi_y = (HAUTEUR // 2) - (HAUTEUR_RAQUETTE // 2)
score_joueur = 0
score_ordi = 0


def remettre_balle():
    global balle_x, balle_y, vitesse_x, vitesse_y
    balle_x = LARGEUR // 2
    balle_y = HAUTEUR // 2
    vitesse_x = vitesse_x * -1
    vitesse_y = random.choice([-4, -3, -2, 2, 3, 4])


def bouger_balle():
    global balle_x, balle_y, vitesse_x, vitesse_y, score_joueur, score_ordi
    balle_x += vitesse_x
    balle_y += vitesse_y
    au_niveau = False
    pas_au_dessus = False
    pas_en_dessous = False
    au_niveau_ordi = False
    pas_au_dessus_ordi = False
    pas_en_dessous_ordi = False
    if balle_y <= 0 or balle_y + TAILLE_BALLE >= HAUTEUR:
        vitesse_y = vitesse_y * -1
    if balle_x <= RAQUETTE_JOUEUR_X + LARGEUR_RAQUETTE:
        au_niveau = True
    if balle_y + TAILLE_BALLE >= raquette_joueur_y:
        pas_au_dessus = True
    if balle_y <= raquette_joueur_y + HAUTEUR_RAQUETTE:
        pas_en_dessous = True
    if au_niveau and pas_en_dessous and pas_au_dessus and vitesse_x < 0:
        vitesse_x = vitesse_x * -1
        centre_raquette_joueur = raquette_joueur_y + HAUTEUR_RAQUETTE // 2
        centre_balle = balle_y + TAILLE_BALLE // 2
        decalage = centre_balle - centre_raquette_joueur
        vitesse_y = decalage // 5
    if balle_x + TAILLE_BALLE >= RAQUETTE_ORDI_X:
        au_niveau_ordi = True
    if balle_y + TAILLE_BALLE >= raquette_ordi_y:
        pas_au_dessus_ordi = True
    if balle_y <= raquette_ordi_y + HAUTEUR_RAQUETTE:
        pas_en_dessous_ordi = True
    if au_niveau_ordi and pas_en_dessous_ordi and pas_au_dessus_ordi and vitesse_x > 0:
        vitesse_x = vitesse_x * -1
    if balle_x + TAILLE_BALLE < 0:
        score_ordi += 1
        remettre_balle()
    elif balle_x > LARGEUR:
        score_joueur += 1
        remettre_balle()


def bouger_joueur(sens):
    global raquette_joueur_y
    raquette_joueur_y += sens * VITESSE_RAQUETTE
    raquette_joueur_y = max(raquette_joueur_y, 0)
    raquette_joueur_y = min(raquette_joueur_y, HAUTEUR - HAUTEUR_RAQUETTE)


def bouger_ordi():
    global raquette_ordi_y
    centre_raquette = raquette_ordi_y + HAUTEUR_RAQUETTE // 2
    centre_balle = balle_y + TAILLE_BALLE // 2
    if centre_balle < centre_raquette:
        raquette_ordi_y -= VITESSE_ORDI
    elif centre_balle > centre_raquette:
        raquette_ordi_y += VITESSE_ORDI
    raquette_ordi_y = max(raquette_ordi_y, 0)
    raquette_ordi_y = min(raquette_ordi_y, HAUTEUR - HAUTEUR_RAQUETTE)


def partie_finie():
    return score_ordi >= SCORE_VICTOIRE or score_joueur >= SCORE_VICTOIRE


def reinitialiser():
    global \
        score_joueur, \
        score_ordi, \
        raquette_joueur_y, \
        raquette_ordi_y, \
        balle_y, \
        balle_x, \
        vitesse_y, \
        vitesse_x
    balle_x = LARGEUR // 2
    balle_y = HAUTEUR // 2
    vitesse_x = -5
    vitesse_y = 3
    raquette_joueur_y = (HAUTEUR // 2) - (HAUTEUR_RAQUETTE // 2)
    raquette_ordi_y = (HAUTEUR // 2) - (HAUTEUR_RAQUETTE // 2)
    score_joueur = 0
    score_ordi = 0
