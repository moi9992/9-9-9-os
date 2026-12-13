import pygame

TAILLE_CASE = 20


def dessiner(ecran, serpent, pomme):
    ecran.fill((0, 0, 0))
    for case in serpent:
        x_pixel = case[0] * TAILLE_CASE
        y_pixel = case[1] * TAILLE_CASE
        pygame.draw.rect(
            ecran, (0, 255, 0), (x_pixel, y_pixel, TAILLE_CASE, TAILLE_CASE)
        )
    x_pomme = pomme[0] * TAILLE_CASE
    y_pomme = pomme[1] * TAILLE_CASE
    pygame.draw.rect(ecran, (255, 0, 0), (x_pomme, y_pomme, TAILLE_CASE, TAILLE_CASE))
    pygame.display.flip()
