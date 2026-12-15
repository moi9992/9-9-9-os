import pygame
import logique


def dessiner(ecran, balle_x, balle_y, raquette_joueur_y, raquette_ordi_y):
    ecran.fill((0, 0, 0))
    pygame.draw.rect(
        ecran,
        (255, 255, 255),
        (balle_x, balle_y, logique.TAILLE_BALLE, logique.TAILLE_BALLE),
    )
    pygame.draw.rect(
        ecran,
        (255, 255, 255),
        (
            logique.RAQUETTE_JOUEUR_X,
            raquette_joueur_y,
            logique.LARGEUR_RAQUETTE,
            logique.HAUTEUR_RAQUETTE,
        ),
    )
    pygame.draw.rect(
        ecran,
        (255, 255, 255),
        (
            logique.RAQUETTE_ORDI_X,
            raquette_ordi_y,
            logique.LARGEUR_RAQUETTE,
            logique.HAUTEUR_RAQUETTE,
        ),
    )
    pygame.display.flip()
