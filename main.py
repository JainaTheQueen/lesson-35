import pygame
import random
pygame.init()
screenwidth=450
screenheight=450
movementpeed=5
textsize=15
font=pygame.font.SysFont("Times New Roman",50)
class Sprite(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image=pygame.Surface([width,height])
        self.image.fill(pygame.Color("white"))
        pygame.draw.rect(self.image,color,pygame.Rect(0,0,width,height))
        self.rect=self.image.get_rect()
    def move(self,xchange,ychange):
        self.rect.x=max(min(self.rect.x+xchange,screenwidth-self.rect.width),0)
        self.rect.y=max(min(self.rect.y+ychange,screenheight-self.rect.height),0)

screen=pygame.display.set_mode((screenwidth,screenheight))
pygame.display.set_caption("sprite collision")
spg=pygame.sprite.Group()
s1=Sprite(pygame.Color("blue"),20,30)
s2=Sprite(pygame.Color("green"),20,30)
s1.rect.x=random.randint(0,screenwidth-s1.rect.width)
s2.rect.x=random.randint(0,screenwidth-s2.rect.width)
s1.rect.y=random.randint(0,screenheight-s1.rect.height)
s2.rect.y=random.randint(0,screenheight-s2.rect.height)
spg.add(s1)
spg.add(s2)
clock=pygame.time.Clock()
win=False
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    if not win:
        click=pygame.key.get_pressed()
        xchange=(click[pygame.K_RIGHT]-click[pygame.K_LEFT])*movementpeed
        ychange=(click[pygame.K_DOWN]-click[pygame.K_UP])*movementpeed
        s1.move(xchange,ychange)
        if s1.rect.colliderect(s2.rect):
            win=True
    screen.fill((255,255,255))
    spg.draw(screen)
    if win:
        text=font.render("you won the game",True,pygame.Color("pink"))
        screen.blit(text,(25,190))
    pygame.display.flip()
    clock.tick(90)