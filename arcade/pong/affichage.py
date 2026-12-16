import logique
import pygame

pygame.font.init()

POLICE = pygame.font.Font(None, 50)


def dessiner(
    ecran,
    balle_x,
    balle_y,
    raquette_joueur_y,
    raquette_ordi_y,
    score_joueur,
    score_ordi,
    game_over,
):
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
    texte_score_joueur = f"joueur : {score_joueur}"
    image_score_joueur = POLICE.render(texte_score_joueur, True, (255, 255, 255))
    ecran.blit(image_score_joueur, (logique.LARGEUR // 4, 20))
    texte_score_ordi = f"ordi : {score_ordi}"
    image_score_ordi = POLICE.render(texte_score_ordi, True, (255, 255, 255))
    ecran.blit(image_score_ordi, (3 * logique.LARGEUR // 4, 20))
    if game_over:
        if score_joueur > score_ordi:
            texte_victoire = "Victoire ! Espace pour rejouer"
            image_victoire = POLICE.render(texte_victoire, True, (255, 255, 255))
            ecran.blit(image_victoire, (200, 280))
        else:
            texte_defaite = "Défaite... Espace pour rejouer"
            image_defaite = POLICE.render(texte_defaite, True, (255, 255, 255))
            ecran.blit(image_defaite, (200, 280))
    pygame.display.flip()
