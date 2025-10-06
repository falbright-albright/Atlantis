import pygame
from scenes.scene import Scene
from components.slider import Slider
from components.colour_selector import ColourSelector

class OptionsScene(Scene):
    def __init__(self, game):
        
        super().__init__(game)

        self.options_title = self.game.font_heading_three.render("Options", True, "white")
        self.options_bg_color = self.game.font_heading_three.render("Background Colour", True, "white")
        self.options_se_volume = self.game.font_heading_three.render("Sound Effect Volume", True, "white")
        self.options_bgm_volume = self.game.font_heading_three.render("Background Music Volume", True, "white")
        self.options_voice_volume = self.game.font_heading_three.render("Voice Volume", True, "white")
        self.options_back = self.game.font_heading_three.render("Back", True, "white")

        self.menu_cursor_position = 0
        self.number_of_options = 5  # Total number of options including "Back"

        # Background colors
        self.bg_colors = [
            (0, 0, 0),        # Black
            (255, 255, 255),  # White
            (128, 128, 128),  # Grey
            (0, 0, 255),      # Blue
            (0, 255, 0),      # Green
            (255, 0, 0),      # Red
            (255, 255, 0),    # Yellow
            (255, 165, 0),    # Orange
            (128, 0, 128),    # Purple
            (255, 192, 203)   # Pink
        ]
        self.selected_bg_color = self.bg_colors[0]  # Default to black
        self.selected_bg_color_index = 0
        
        # Background Colour Selector
        self.bg_colour_selector = ColourSelector(self.game, 520, self.game.screen_width / 8 + 110, 300, 100, 
                                                 self.bg_colors, self.game.background_color)

        # Sliders
        self.se_slider = Slider(520, self.game.screen_width / 8 + 255, 300, 10, 0, 100, int(self.game.sounds.se_volume) * 100, self)
        self.bgm_slider = Slider(520, self.game.screen_width / 8 + 310, 300, 10, 0, 100, int(self.game.sounds.bgm_volume) * 100, self)
        self.voice_slider = Slider(520, self.game.screen_width / 8 + 365, 300, 10, 0, 100, int(self.game.sounds.voice_volume) * 100, self)



    def save_settings(self):
        # Save the selected background color and volume settings
        self.save_bg_color()
        self.save_se_volume()
        self.save_bgm_volume()
        self.save_voice_volume()

    def save_bg_color(self):
        self.game.background_color = self.selected_bg_color

    def save_se_volume(self):
        self.game.sounds.set_se_volume(self.se_slider.get_value() / 100)

    def save_bgm_volume(self):
        self.game.sounds.set_bgm_volume(self.bgm_slider.get_value() / 100)

    def save_voice_volume(self):
        self.game.sounds.set_voice_volume(self.voice_slider.get_value() / 100)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.save_settings()
                self.game.sounds.se_menu_escape.play()
                self.game.set_scene("menu")
            elif event.key == pygame.K_UP:
                self.game.sounds.se_menu_navigation.play()
                self.menu_cursor_position = (self.menu_cursor_position - 1) % self.number_of_options
            elif event.key == pygame.K_DOWN:
                self.game.sounds.se_menu_navigation.play()
                self.menu_cursor_position = (self.menu_cursor_position + 1) % self.number_of_options
            elif event.key == pygame.K_a:
                if self.menu_cursor_position == 4:
                    self.save_settings()
                    self.menu_cursor_position = 0
                    self.game.sounds.se_menu_selection.play()
                    self.game.set_scene("menu")
            elif event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
                if self.menu_cursor_position == 0:
                    if event.key == pygame.K_LEFT:
                        self.bg_colour_selector.previous_color()
                    else:
                        self.bg_colour_selector.next_color()
                    
                    if self.bg_colour_selector.selected_colour:
                        self.selected_bg_color = self.bg_colour_selector.selected_colour
                        self.save_bg_color()

                elif self.menu_cursor_position == 1:
                    if event.key == pygame.K_LEFT:
                        self.se_slider.decrease()
                    else:
                        self.se_slider.increase()
                    self.save_se_volume()
                elif self.menu_cursor_position == 2:
                    if event.key == pygame.K_LEFT:
                        self.bgm_slider.decrease()
                    else:
                        self.bgm_slider.increase()
                    self.save_bgm_volume()
                elif self.menu_cursor_position == 3:
                    if event.key == pygame.K_LEFT:
                        self.voice_slider.decrease()
                    else:
                        self.voice_slider.increase()
                    self.save_voice_volume()

        self.bg_colour_selector.handle_event(event)
        self.se_slider.handle_event(event)
        self.bgm_slider.handle_event(event)
        self.voice_slider.handle_event(event)

    def render(self, screen):
        # fill the screen with a color to wipe away anything from last frame
        screen.fill(self.game.background_color)

        screen.blit(self.options_title, (self.game.screen_height / 2, self.game.screen_width / 8))
        screen.blit(self.options_bg_color, (self.game.screen_height / 2, self.game.screen_width / 8 + 100))
        screen.blit(self.options_se_volume, (self.game.screen_height / 2, self.game.screen_width / 8 + 200))
        screen.blit(self.options_bgm_volume, (self.game.screen_height / 2, self.game.screen_width / 8 + 255))
        screen.blit(self.options_voice_volume, (self.game.screen_height / 2, self.game.screen_width / 8 + 310))
        screen.blit(self.options_back, (self.game.screen_height / 2, self.game.screen_width / 8 + 365 + 55))

        # Draw cursor
        if self.menu_cursor_position == 0:
            pygame.draw.circle(screen, "white", (self.game.screen_height / 2 - 10, 
                                             self.game.screen_width / 8 + 100 + 35), 5)
        elif self.menu_cursor_position == 4:
            pygame.draw.circle(screen, "white", (self.game.screen_height / 2 - 10,
                                             self.game.screen_width / 8 + 365 + 35 + 55), 5)
        else:        
            pygame.draw.circle(screen, "white", (self.game.screen_height / 2 - 10, 
                                             self.game.screen_width / 8 + 200 + 35 + 55*(self.menu_cursor_position-1)), 5)

        self.bg_colour_selector.render(screen)

        #self.bg_color_selector.render(screen)
        #pygame.draw.rect(screen, self.selected_bg_color, (850, self.game.screen_width / 8 + 85, 100, 50))

        self.se_slider.render(screen)
        self.bgm_slider.render(screen)
        self.voice_slider.render(screen)