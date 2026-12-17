import pygame
pygame.init()

# Fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768)
screen = pygame.display.set_mode(RESOLUTION)

# Player
w, h = 50, 50
player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

        
        screen.fill((255, 255, 255))
        pygame.draw.rect(screen, (0, 128, 128), player )
        pygame.display.flip()
        
