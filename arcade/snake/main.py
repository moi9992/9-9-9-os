import asyncio

import affichage
import logique
import pygame

pygame.init()


async def main():
    ecran = pygame.display.set_mode((600, 600))
    en_cours = True
    horloge = pygame.time.Clock()
    game_over = False

    while en_cours:
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                en_cours = False
            elif evenement.type == pygame.KEYDOWN:
                if evenement.key == pygame.K_UP or evenement.key == pygame.K_z:
                    logique.changer_direction((0, -1))
                elif evenement.key == pygame.K_DOWN or evenement.key == pygame.K_s:
                    logique.changer_direction((0, 1))
                elif evenement.key == pygame.K_LEFT or evenement.key == pygame.K_q:
                    logique.changer_direction((-1, 0))
                elif evenement.key == pygame.K_RIGHT or evenement.key == pygame.K_d:
                    logique.changer_direction((1, 0))
                elif evenement.key == pygame.K_SPACE and game_over:
                    logique.reinitialiser()
                    game_over = False
        if not game_over and not logique.avancer():
            game_over = True
        affichage.dessiner(
            ecran,
            logique.serpent,
            logique.pomme,
            logique.score,
            game_over,
            logique.meilleur_score,
        )
        vitesse = min(10 + (logique.score // 5), 25)
        horloge.tick(vitesse)
        await asyncio.sleep(0)
    pygame.quit()


asyncio.run(main())
