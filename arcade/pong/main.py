import asyncio

import affichage
import logique
import pygame

pygame.init()


async def main():
    ecran = pygame.display.set_mode((logique.LARGEUR, logique.HAUTEUR))
    en_cours = True
    horloge = pygame.time.Clock()
    game_over = False
    while en_cours:
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                en_cours = False
            elif (
                evenement.type == pygame.KEYDOWN
                and evenement.key == pygame.K_SPACE
                and game_over
            ):
                logique.reinitialiser()
                game_over = False
        touches = pygame.key.get_pressed()
        if touches[pygame.K_UP] or touches[pygame.K_z]:
            logique.bouger_joueur(-1)
        elif touches[pygame.K_DOWN] or touches[pygame.K_s]:
            logique.bouger_joueur(1)
        if not game_over:
            logique.bouger_ordi()
            logique.bouger_balle()
            if logique.partie_finie():
                game_over = True
        affichage.dessiner(
            ecran,
            logique.balle_x,
            logique.balle_y,
            logique.raquette_joueur_y,
            logique.raquette_ordi_y,
            logique.score_joueur,
            logique.score_ordi,
            game_over,
        )
        horloge.tick(60)
        await asyncio.sleep(0)
    pygame.quit()


asyncio.run(main())
