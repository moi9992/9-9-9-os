TAILLE_GRILLE = 30

serpent = [(15, 15), (14, 15), (13, 15)]

direction = (1, 0)


def avancer():
    tete = serpent[0]
    nouvelle_tete = (
        (tete[0] + direction[0]) % TAILLE_GRILLE,
        (tete[1] + direction[1]) % TAILLE_GRILLE,
    )
    serpent.insert(0, nouvelle_tete)
    serpent.pop()


def changer_direction(nouvelle_direction):
    global direction
    if (
        direction[0] + nouvelle_direction[0] == 0
        and direction[1] + nouvelle_direction[1] == 0
    ):
        return
    direction = nouvelle_direction
