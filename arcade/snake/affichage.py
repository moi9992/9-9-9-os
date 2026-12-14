import pygame

pygame.font.init()


POLICE = pygame.font.Font(None, 36)
TAILLE_CASE = 20


def dessiner(ecran, serpent, pomme, score, game_over, meilleur_score):
    ecran.fill((0, 0, 0))
    for case in serpent:
        x_pixel = case[0] * TAILLE_CASE
        y_pixel = case[1] * TAILLE_CASE
        if case == serpent[0]:
            couleur = (255, 255, 255)
        else:
            couleur = (0, 255, 0)
        pygame.draw.rect(ecran, couleur, (x_pixel, y_pixel, TAILLE_CASE, TAILLE_CASE))
    x_pomme = pomme[0] * TAILLE_CASE
    y_pomme = pomme[1] * TAILLE_CASE
    pygame.draw.rect(ecran, (255, 0, 0), (x_pomme, y_pomme, TAILLE_CASE, TAILLE_CASE))
    texte_score = f"score : {score}"
    image_texte_score = POLICE.render(texte_score, True, (255, 255, 255))
    ecran.blit(image_texte_score, (10, 10))
    texte_meilleur_score = f"Record : {meilleur_score}"
    image_meilleur_score = POLICE.render(texte_meilleur_score, True, (255, 255, 255))
    ecran.blit(image_meilleur_score, (10, 40))
    if game_over:
        texte_over = "Game over - Espace pour rejouer"
        image_texte_over = POLICE.render(texte_over, True, (255, 255, 255))
        ecran.blit(image_texte_over, (120, 280))
    pygame.display.flip()
