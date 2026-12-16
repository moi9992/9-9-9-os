import asyncio

import affichage
import logique
import pygame

pygame.init()


async def main():
    ecran = pygame.display.set_mode((logique.LARGEUR, logique.HAUTEUR))
    en_cours = True
    horloge = pygame.time.Clock()

    while en_cours:
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                en_cours = False
        touches = pygame.key.get_pressed()
        if touches[pygame.K_UP] or touches[pygame.K_z]:
            logique.bouger_joueur(-1)
        elif touches[pygame.K_DOWN] or touches[pygame.K_s]:
            logique.bouger_joueur(1)
        logique.bouger_ordi()
        logique.bouger_balle()
        affichage.dessiner(
            ecran,
            logique.balle_x,
            logique.balle_y,
            logique.raquette_joueur_y,
            logique.raquette_ordi_y,
            logique.score_joueur,
            logique.score_ordi,
        )
        horloge.tick(60)
        await asyncio.sleep(0)
    pygame.quit()


asyncio.run(main())
