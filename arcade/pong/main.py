import asyncio

import affichage
import logique
import pygame

pygame.init()


async def main():
    ecran = pygame.display.set_mode((800, 600))
    en_cours = True
    horloge = pygame.time.Clock()

    while en_cours:
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                en_cours = False
        ecran.fill((0, 0, 0))
        pygame.display.flip()
        horloge.tick(60)
        await asyncio.sleep(0)
    pygame.quit()


asyncio.run(main())
