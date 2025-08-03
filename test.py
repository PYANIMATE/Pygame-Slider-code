import pygame 
from slider import Slider

pygame.init()

run = True
screen = pygame.display.set_mode((600, 500))

slider = Slider(0, 50, 250, 10, (200, 300), (187, 38, 185), (143, 30, 145), (94, 63, 204), (57, 32, 148),
                (0, 0, 0))

slider2 = Slider(20, 50, 250, 10, (200, 30), (187, 38, 185), (143, 30, 145), (94, 63, 204), (57, 32, 148),
                (0, 0, 0))

while run:
    mouse_pos = pygame.mouse.get_pos()
    mouse_state = pygame.mouse.get_pressed()

    slider.update_slider(mouse_pos, mouse_state)
    slider2.update_slider(mouse_pos, mouse_state)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    screen.fill((150, 150, 150))

    slider.draw_slider(screen)
    slider2.draw_slider(screen)
    pygame.display.update()


    
    