import pygame , sys
from pygame.locals import  QUIT
import time
fenetre = pygame.display.set_mode((400,(500)))
pygame.display.set_caption("1st game in pygame ")
fps = 60
horloge = pygame.time.Clock()
def dessiner ():
    fenetre.fill("#040034")
    pygame.display.update()
    pygame.draw.rect(fenetre,"#998562",(50,100,200,250))
    pygame.draw.circle(fenetre,"#089ABB",(100,180),40,40)
    pygame.draw.circle(fenetre,"#089ABB",(200,180),40,20)
    pygame.draw.ellipse(fenetre,"#D681AB",(80,250,150,80))

while True :
    temps = time.time()
    for event in pygame.event.get() :
        if event.type == QUIT :
            pygame.quit()
            sys.exit()
        dessiner()
    
    horloge.tick(fps)
    pygame.display.update()
exit()
