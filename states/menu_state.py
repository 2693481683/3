import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Button, Label, Panel
from config.settings import *


class MainMenuState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        center_x = SCREEN_WIDTH // 2
        start_y = 200
        
        self.title_label = Label(center_x, 80, "像素冒险闯关", color=YELLOW, font_size=64, centered=True)
        
        self.start_button = Button(center_x - 100, start_y, 200, 50, "开始游戏")
        self.character_select_button = Button(center_x - 100, start_y + 70, 200, 50, "角色选择")
        self.options_button = Button(center_x - 100, start_y + 140, 200, 50, "游戏设置")
        self.leaderboard_button = Button(center_x - 100, start_y + 210, 200, 50, "排行榜")
        self.achievements_button = Button(center_x - 100, start_y + 280, 200, 50, "成就系统")
        self.tutorial_button = Button(center_x - 100, start_y + 350, 200, 50, "游戏教程")
        self.quit_button = Button(center_x - 100, start_y + 420, 200, 50, "退出游戏")
        
        self.version_label = Label(10, SCREEN_HEIGHT - 30, "版本 2.0", color=GRAY, font_size=24)
        
        self.buttons = [
            self.start_button,
            self.character_select_button,
            self.options_button,
            self.leaderboard_button,
            self.achievements_button,
            self.tutorial_button,
            self.quit_button
        ]
    
    def handle_events(self, events):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_click = True
        
        if self.start_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_confirm")
            from states.save_select_state import SaveSelectState
            SaveSelectState(self.game).enter_state()
        
        elif self.character_select_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_confirm")
            from states.character_select_state import CharacterSelectState
            CharacterSelectState(self.game).enter_state()
        
        elif self.options_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_confirm")
            from states.options_state import OptionsState
            OptionsState(self.game).enter_state()
        
        elif self.leaderboard_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_confirm")
            from states.leaderboard_state import LeaderboardState
            LeaderboardState(self.game).enter_state()
        
        elif self.achievements_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_confirm")
            from states.achievements_state import AchievementsState
            AchievementsState(self.game).enter_state()
        
        elif self.tutorial_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_confirm")
            from states.tutorial_state import TutorialState
            TutorialState(self.game).enter_state()
        
        elif self.quit_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_confirm")
            pygame.quit()
            sys.exit()
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
    
    def update(self, dt):
        pass
    
    def render(self, screen):
        screen.fill(BACKGROUND_COLOR)
        
        self._draw_background_decorations(screen)
        
        self.title_label.render(screen)
        
        for button in self.buttons:
            button.render(screen)
        
        self.version_label.render(screen)
    
    def _draw_background_decorations(self, screen):
        import random
        
        for i in range(20):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            size = random.randint(2, 5)
            alpha = random.randint(50, 150)
            
            surface = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.rect(surface, (*WHITE, alpha), (0, 0, size, size))
            screen.blit(surface, (x, y))
