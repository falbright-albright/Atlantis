import pygame

class Slider:
    def __init__(self, x, y, width, height, min_value, max_value, initial_value, scene):
        self.rect = pygame.Rect(x, y, width, height)
        self.min_value = min_value
        self.max_value = max_value
        self.value = initial_value
        self.handle_radius = height // 2
        self.handle_pos = self.get_handle_position()
        self.dragging = False

        self.scene = scene

        # Adjust jump size as needed
        self.handle_keyboard_jump_size = (max_value - min_value) // 20  

    def get_value(self):
        return self.value

    def increase(self):
        if self.value < self.max_value:
            self.value += min(self.max_value - self.value,
                                self.handle_keyboard_jump_size)
            self.handle_pos = self.get_handle_position()
            self.scene.game.sounds.se_menu_navigation.play()
    
    def decrease(self):
        if self.value > self.min_value:
            self.value -= min(self.value, 
                              self.handle_keyboard_jump_size)
            self.handle_pos = self.get_handle_position()
            self.scene.game.sounds.se_menu_navigation.play()

    def get_handle_position(self):
        ratio = (self.value - self.min_value) / (self.max_value - self.min_value)
        return int(self.rect.x + ratio * self.rect.width)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if pygame.Rect(self.handle_pos - self.handle_radius, self.rect.y, self.handle_radius * 2, self.rect.height).collidepoint(event.pos):
                self.dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION and self.dragging:
            new_x = max(self.rect.x, min(event.pos[0], self.rect.x + self.rect.width))
            ratio = (new_x - self.rect.x) / self.rect.width
            self.value = int(self.min_value + ratio * (self.max_value - self.min_value))
            self.handle_pos = new_x

    def render(self, screen):
        # Draw the slider track
        pygame.draw.rect(screen, (200, 200, 200), self.rect)
        # Draw the handle
        pygame.draw.circle(screen, (100, 100, 250), (self.handle_pos, self.rect.y + self.rect.height // 2), self.handle_radius)
        screen.blit(self.scene.game.font_heading_three.render(f"{self.value}", True, "white"), (self.rect.x + self.rect.width + 25, self.rect.y - 30))