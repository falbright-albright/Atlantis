import pygame
from scenes.scene import Scene

class LoginScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.menu_cursor_position = 0
        self.number_of_cursor_positions = 4  # Number of menu options
        self.title_surface = self.game.font_heading_three.render("Multiplayer Mode", True, "white")
        self.username_label = self.game.font_heading_three.render("Username:", True, "white")
        self.password_label = self.game.font_heading_three.render("Password:", True, "white")
        self.input_box_color_active = pygame.Color((255, 215, 0))
        self.input_box_color_inactive = pygame.Color((255, 255, 255))
        self.menu_option_login = self.game.font_heading_three.render("Login", True, "white")
        self.menu_option_back = self.game.font_heading_three.render("Back", True, "white")

        # Create input boxes for username and password
        self.username_input_box = pygame.Rect(self.game.screen_width / 2 + 5, 331, 200, 40)
        self.password_input_box = pygame.Rect(self.game.screen_width / 2 + 5, 381, 200, 40)
        self.input_boxes = [self.username_input_box, self.password_input_box]

        self.username = ""
        self.password = ""

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                self.game.sounds.se_menu_navigation.play()
                self.menu_cursor_position = (self.menu_cursor_position + 1) % self.number_of_cursor_positions
            elif event.key == pygame.K_UP:
                self.game.sounds.se_menu_navigation.play()
                self.menu_cursor_position = (self.menu_cursor_position - 1) % self.number_of_cursor_positions
            elif event.key == pygame.K_ESCAPE:
                self.game.sounds.se_menu_escape.play()
                self.game.set_scene("menu")
            elif self.menu_cursor_position in [0, 1]:
                # Typing for username (0) or password (1)
                if event.key == pygame.K_BACKSPACE:
                    if self.menu_cursor_position == 0 and len(self.username) > 0:
                        self.username = self.username[:-1]
                    elif self.menu_cursor_position == 1 and len(self.password) > 0:
                        self.password = self.password[:-1]
                elif event.key == pygame.K_RETURN:
                    pass  # Ignore enter for typing
                else:
                    # Only add printable characters
                    if event.unicode.isprintable() and len(event.unicode) == 1:
                        if self.menu_cursor_position == 0:
                            self.username += event.unicode
                        elif self.menu_cursor_position == 1:
                            self.password += event.unicode
            elif self.menu_cursor_position == 2:
                if event.key in [pygame.K_a, pygame.K_RETURN]:
                    self.game.sounds.se_menu_selection.play()
                    print("Login selected - feature not implemented yet")
                    # Placeholder for future login functionality
                    # self.game.set_scene("room_selection")
            elif self.menu_cursor_position == 3:
                if event.key in [pygame.K_a, pygame.K_RETURN]:
                    self.game.sounds.se_menu_escape.play()
                    print("Setting scene to MenuScene")
                    self.game.set_scene("menu")

    def render(self, screen):
        # fill the screen with a color to wipe away anything from last frame
        screen.fill(self.game.background_color)

        screen.blit(self.title_surface, (self.game.screen_width / 2 - 294/2, self.game.screen_height / 2 - 105))
        screen.blit(self.username_label, (self.game.screen_width / 2 - 145, 317))
        screen.blit(self.password_label, (self.game.screen_width / 2 - 140, 367))

        # Draw input boxes
        for index, box in enumerate(self.input_boxes):
            if index == self.menu_cursor_position:
                pygame.draw.rect(screen, self.input_box_color_active, box, 2)
            else:
                pygame.draw.rect(screen, self.input_box_color_inactive, box, 2)
        


        # Render the text inside the input boxes
        username_surface = self.game.font_heading_three.render(self.username, True, "white")
        password_surface = self.game.font_heading_three.render('*' * len(self.password), True, "white")
        screen.blit(username_surface, (self.username_input_box.x + 5, 317))
        screen.blit(password_surface, (self.password_input_box.x + 5, 362))

        screen.blit(self.menu_option_login, (self.game.screen_width / 2 - 32, self.game.screen_height / 3 + 170))
        screen.blit(self.menu_option_back, (self.game.screen_width / 2 - 30, self.game.screen_height / 3 + 205))

        if (self.menu_cursor_position == 0):
            pygame.draw.circle(screen, "white", (486, 355), 5)
        elif (self.menu_cursor_position == 1):
            pygame.draw.circle(screen, "white", (491, 404), 5)
        elif (self.menu_cursor_position == 2):
            pygame.draw.circle(screen, "white", (600, 445), 5)
        elif (self.menu_cursor_position == 3):
            pygame.draw.circle(screen, "white", (600, 480), 5)