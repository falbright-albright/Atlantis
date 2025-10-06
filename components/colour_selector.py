import pygame
from scenes.scene import Scene

class ColourSelector(Scene):
    def __init__(self, game, x, y, width, height, colours, initial_color):
        super().__init__(game)
        self.rect = pygame.Rect(x, y, width, height)
        self.colours = colours
        self.selected_colour = initial_color if initial_color in colours else None

        # Calculate the size of each colour box
        self.box_size = min((width - 20) // len(colours), height - 60)
        self.boxes = []
        for i, colour in enumerate(colours):
            box_x = x + 10 + i * (self.box_size + 10)
            box_y = y + 50
            box_rect = pygame.Rect(box_x, box_y, self.box_size, self.box_size)
            self.boxes.append((box_rect, colour))

    def next_color(self):
        if self.selected_colour in self.colours:
            current_index = self.colours.index(self.selected_colour)
            next_index = (current_index + 1) % len(self.colours)
            self.selected_colour = self.colours[next_index]
        else:
            self.selected_colour = self.colours[0]

    def previous_color(self):
        if self.selected_colour in self.colours:
            current_index = self.colours.index(self.selected_colour)
            previous_index = (current_index - 1) % len(self.colours)
            self.selected_colour = self.colours[previous_index]
        else:
            self.selected_colour = self.colours[0]

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse button
                for box_rect, colour in self.boxes:
                    if box_rect.collidepoint(event.pos):
                        self.selected_colour = colour
                        self.game.sounds.se_menu_selection.play()

    def render(self, screen):
        # Draw the colour boxes
        for box_rect, colour in self.boxes:
            pygame.draw.rect(screen, colour, box_rect)
            pygame.draw.rect(screen, (255, 255, 255), box_rect, 2)

        # Highlight the selected colour
        if self.selected_colour:
            for box_rect, colour in self.boxes:
                if colour == self.selected_colour:
                    pygame.draw.rect(screen, (255, 215, 0), box_rect, 4)