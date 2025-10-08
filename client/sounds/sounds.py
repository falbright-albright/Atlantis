import pygame

class Sounds:
    def __init__(self):
        pygame.mixer.init()

        self.se_volume = 1.0
        self.bgm_volume = 1.0
        self.voice_volume = 1.0

        # Sound Effects
        self.se_correct_word = pygame.mixer.Sound('client/resources/sounds/correct_word.mp3')
        self.se_incorrect_word = pygame.mixer.Sound('client/resources/sounds/incorrect_word.mp3')
        self.se_gameover = pygame.mixer.Sound('client/resources/sounds/game_over_sound.mp3')
        self.se_menu_selection = pygame.mixer.Sound('client/resources/sounds/menu_selection_sound.mp3')
        self.se_menu_navigation = pygame.mixer.Sound('client/resources/sounds/menu_navigation_sound.mp3')
        self.se_menu_escape = pygame.mixer.Sound('client/resources/sounds/menu_escape_sound.mp3')

    def set_se_volume(self, volume):
        self.se_volume = max(0.0, min(1.0, volume))
        self.se_correct_word.set_volume(self.se_volume)
        self.se_incorrect_word.set_volume(self.se_volume)
        self.se_gameover.set_volume(self.se_volume)
        self.se_menu_selection.set_volume(self.se_volume)
        self.se_menu_navigation.set_volume(self.se_volume)
        self.se_menu_escape.set_volume(self.se_volume)
    
    def set_bgm_volume(self, volume):
        self.bgm_volume = max(0.0, min(1.0, volume))
        
    def set_voice_volume(self, volume):
        self.voice_volume = max(0.0, min(1.0, volume))