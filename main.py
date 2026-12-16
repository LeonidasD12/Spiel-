import pygame

pygame.init()

# Fenster
RESOLUTION = (1024, 768)
pygame.display.set_mode(RESOLUTION)

# Game loop
while True:

    # Event hsndler
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            exit()

Test
        