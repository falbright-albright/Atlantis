import pygame
import json
import csv
from sounds.sounds import Sounds
from scenes.game_scene import GameScene
from scenes.menu_scene import MenuScene
from scenes.login_scene import LoginScene
from scenes.options_scene import OptionsScene
from scenes.gameover_scene import GameOverScene

VERSION = "0.1.2"

class Game:
    def __init__(self):
        pygame.init()
        self.version = VERSION
        self.screen_width = 1280
        self.screen_height = 720
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        self.clock = pygame.time.Clock()
        self.running = True

        # Fonts
        self.font_scheherazade_reg = pygame.font.Font('client/resources/fonts/Scheherazade-Regular.ttf', 30)
        self.font_scheherazade_bold = pygame.font.Font('client/resources/fonts/Scheherazade-Bold.ttf', 30)
        self.font_title = pygame.font.Font('client/resources/fonts/Scheherazade-Regular.ttf', 90)
        self.font_heading_three = pygame.font.Font('client/resources/fonts/Scheherazade-Regular.ttf', 45)
        self.font_regular_one = pygame.font.Font('client/resources/fonts/Scheherazade-Regular.ttf', 35)

        # Sounds
        self.sounds = Sounds()

        # Settings
        self.background_color = (0, 0, 0)

        # Scenes
        self.scene = None
        self.menu_scene = MenuScene(self)
        self.login_scene = LoginScene(self)
        self.options_scene = OptionsScene(self)
        self.game_scene = GameScene(self)
        self.gameover_scene = GameOverScene(self)
        self.set_scene("menu")

        # Dictionary
        self.dictionary = {}
        self.init_dictionary()
        
        # Check dictionary (temporary)
        no_meanings = 0
        for word in list(self.dictionary.keys()):
            if len(self.dictionary[word]['meanings']) == 0:
                print(word)
                no_meanings += 1
        print(f"Total words with no meanings: {no_meanings}")

    def init_dictionary(self):
        # Load Word Dictionary
        with open("client/resources/words/words.json", encoding="utf8") as file:
            json_file = json.load(file)
            for i in range(len(json_file)):
                self.dictionary[json_file[i]['value']['word'].lower()] = {
                    'id': i,
                    'type': json_file[i]['value']['type'],
                    'level': json_file[i]['value']['level'],
                    'origin': '',
                    'meanings': [],
                    'completed': False }

        with open("client/resources/words/dictionary.csv", encoding="utf8") as file:
            csv_file = csv.reader(file)
            for row in csv_file:
                word = row[0].lower()
                if word in self.dictionary:
                    position = row[1]
                    meaning = row[2]
                    self.dictionary[word]['meanings'].append([position, meaning])
                    # print(word, position, meaning)
                    
        with open("client/resources/words/missing_words_dictionary.csv", encoding="utf8") as file:
            csv_file = csv.reader(file)
            for row in csv_file:
                word = row[0].lower()
                position = row[1]
                meaning = row[2]
                if word in self.dictionary:
                    self.dictionary[word]['meanings'].append([position, meaning])
                    # print(word, origin, meaning)

    def set_scene(self, scene_name):
        if scene_name == "menu":
            self.scene = self.menu_scene
        elif scene_name == "login":
            self.scene = self.login_scene
        elif scene_name == "game":
            self.game_scene.reset()
            # Disable key repeat for game scene
            pygame.key.set_repeat()
            self.scene = self.game_scene
        elif scene_name == "options":
            # Enable key repeat for options scene
            # (Used by the slider for sound volume adjustment)
            pygame.key.set_repeat(300, 100)
            self.scene = self.options_scene
        elif scene_name == "gameover":
            self.scene = self.gameover_scene

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            else:
                self.scene.handle_event(event)

    def update(self):
        self.scene.update()

    def render(self):
        self.scene.render(self.screen)
        
    def render_debug(self):
        # Get mouse position
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Render mouse position and framerate
        mouse_pos_surface = self.font_scheherazade_reg.render(f"Mouse Position: {mouse_x}, {mouse_y}", True, (200, 200, 200))
        framerate_surface = self.font_scheherazade_reg.render(f"Framerate: {self.clock.get_fps()}", True, (200, 200, 200))

        self.screen.blit(mouse_pos_surface, (15, 650))
        self.screen.blit(framerate_surface, (15, 670))

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.render()

            self.render_debug()
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()