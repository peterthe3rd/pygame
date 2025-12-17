import pygame
pygame.init()
screen_width=1200
screen_height=800
window = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("MOUNTAIN GUI")
background_pic=pygame.transform.scale(pygame.image.load("mont.jpeg").convert(),(screen_width,screen_height))
text_font=pygame.font.Font(None,36).render("this is mountain gui",True,pygame.Color("red"))
def draw_window():
    run=True
    while run:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
        window.blit(background_pic,(0,0))
        window.blit(text_font,(56,92))
        pygame.display.flip()
    pygame.quit()
if __name__=="__main__":
    draw_window()
