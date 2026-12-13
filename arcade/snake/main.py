import pygame

pygame.init()

ecran = pygame.display.set_mode((600, 600))
en_cours = True

while en_cours:
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            en_cours = False
        elif evenement.type == pygame.KEYDOWN:
            if evenement.key == pygame.K_UP or evenement.key == pygame.K_z:
                print("haut !")
            elif evenement.key == pygame.K_DOWN or evenement.key == pygame.K_s:
                print("bas !")
            elif evenement.key == pygame.K_LEFT or evenement.key == pygame.K_q:
                print("gauche !")
            elif evenement.key == pygame.K_RIGHT or evenement.key == pygame.K_d:
                print("droite !")
pygame.quit()
