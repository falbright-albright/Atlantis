# Example file showing a basic pygame "game loop"
import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

font_scheherazade_reg = pygame.font.Font('resources/fonts/Scheherazade-Regular.ttf', 30)

a_pressed = False
a_held = False
a_pressed_surface = font_scheherazade_reg.render("Key A Down", True, (255, 255, 255))
a_released_surface = font_scheherazade_reg.render("Key A Up", True, (255, 255, 255))
a_held_surface = font_scheherazade_reg.render("Key A Held", True, (255, 255, 255))
a_not_held_surface = font_scheherazade_reg.render("Key A Not Held", True, (255, 255, 255))  

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                a_pressed = True
                print("Key A pressed")
        
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                a_pressed = False
                print("Key A released")

        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_a]:
            a_held = True            
            print("Key A is being held down")
        else:
            a_held = False
            print("Key A is not being held down")

        if event.type == pygame.QUIT:
            running = False

        

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    # RENDER YOUR GAME HERE
    if a_pressed:
        screen.blit(a_pressed_surface, (100, 100))
    else:
        screen.blit(a_released_surface, (100, 100))

    if a_held:
        screen.blit(a_held_surface, (100, 200))
    else:
        screen.blit(a_not_held_surface, (100, 200))

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()