import pygame

pygame.init()
window=pygame.display.set_mode((1000,800))
pygame.display.set_caption("Pygame GUI")
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    pygame.display.flip()

