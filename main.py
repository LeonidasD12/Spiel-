import pygame
pygame.init()

# Fenster
RESOLUTION = (1024, 768)
screen = pygame.display.set_mode(RESOLUTION)

# Player
player = pygame.Rect(0, 0, 100, 100)

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

        
        screen.fill((255, 255, 255))
        pygame.draw.rect(screen, (0, 128, 128), player )
        pygame.display.flip()
        
