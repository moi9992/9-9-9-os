import random

TAILLE_GRILLE = 30

serpent = [(15, 15), (14, 15), (13, 15)]

direction = (1, 0)
score = 0


def nouvelle_pomme():
    return (random.randint(0, TAILLE_GRILLE - 1), random.randint(0, TAILLE_GRILLE - 1))


pomme = nouvelle_pomme()


def avancer():
    global pomme
    global score
    tete = serpent[0]
    nouvelle_tete = (
        (tete[0] + direction[0]) % TAILLE_GRILLE,
        (tete[1] + direction[1]) % TAILLE_GRILLE,
    )
    if nouvelle_tete in serpent:
        return False
    serpent.insert(0, nouvelle_tete)
    if nouvelle_tete != pomme:
        serpent.pop()
    else:
        pomme = nouvelle_pomme()
        score += 1
    return True


def changer_direction(nouvelle_direction):
    global direction
    if (
        direction[0] + nouvelle_direction[0] == 0
        and direction[1] + nouvelle_direction[1] == 0
    ):
        return
    direction = nouvelle_direction


def reinitialiser():
    global serpent, direction, pomme, score
    serpent = [(15, 15), (14, 15), (13, 15)]
    direction = (1, 0)
    score = 0
    pomme = nouvelle_pomme()
