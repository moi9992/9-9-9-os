import pygame
import affichage, logique

pygame.init()

ecran = pygame.display.set_mode((600, 600))
en_cours = True
horloge = pygame.time.Clock()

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
    logique.avancer()
    affichage.dessiner(ecran, logique.serpent)
    horloge.tick(10)
pygame.quit()
