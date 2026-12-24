
import pygame


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((700, 700), pygame.RESIZABLE)
    clock = pygame.time.Clock()            #get a pygame clock object
    player = pygame.image.load('assets/drone.svg')
    #background = pygame.image.load('assets/graph.svg')
    #screen.blit(background, (0, 0))
    position = player.get_rect()
    screen.blit(player, position)          #draw the player
    pygame.display.update()                #and show it all
    x = 100
    y = 100
    for _ in range(100):                   #animate 100 frames
        screen.fill((255,255,255))
        # screen.blit(background, position, position) #erase
        x += 1
        y += 1
        position.center = (x, y)     #move player
        screen.blit(player, position)      #draw new player
        pygame.display.update()            #and show it all
        clock.tick(60) 
