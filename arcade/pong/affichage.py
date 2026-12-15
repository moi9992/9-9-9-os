import pygame
import logique


def dessiner(ecran, balle_x, balle_y):
    ecran.fill((0, 0, 0))
    pygame.draw.rect(
        ecran,
        (255, 255, 255),
        (balle_x, balle_y, logique.TAILLE_BALLE, logique.TAILLE_BALLE),
    )
    pygame.display.flip()
