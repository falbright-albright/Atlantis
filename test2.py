import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

running = True
circle_positions = []
draw_circle = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                draw_circle = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                draw_circle = False

    screen.fill((0, 0, 0))
    if draw_circle:
        # Add a new circle position each frame while 'a' is held
        circle_positions.append((320, 240))
    # Draw all circles
    for pos in circle_positions:
        pygame.draw.circle(screen, (255, 0, 0), pos, 50)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
