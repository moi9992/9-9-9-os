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
        logique.bouger_balle()
        affichage.dessiner(
            ecran,
            logique.balle_x,
            logique.balle_y,
            logique.raquette_joueur_y,
            logique.raquette_ordi_y,
        )
        horloge.tick(60)
        await asyncio.sleep(0)
    pygame.quit()


asyncio.run(main())
