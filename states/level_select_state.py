import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Button, Label, Panel
from config.settings import *


class LevelSelectState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        self.max_main_level = 10
        self.total_levels = 12
        
        if not hasattr(self.game, 'player_stats'):
            from core.player_stats import PlayerStats
            self.game.player_stats = PlayerStats()
        
        if hasattr(self.game, 'game_data'):
            self.game.player_stats.load_from_data(self.game.game_data)
        
        self.unlocked_levels = self.game.player_stats.unlocked_levels
        
        center_x = SCREEN_WIDTH // 2
        
        self.title_label = Label(center_x, 50, "选择关卡", color=YELLOW, font_size=48, centered=True)
        
        self.level_buttons = []
        
        rows = 3
        cols = 4
        start_x = 100
        start_y = 120
        spacing_x = 180
        spacing_y = 160
        
        for row in range(rows):
            for col in range(cols):
                level_num = row * cols + col + 1
                if level_num > self.total_levels:
                    continue
                
                x = start_x + col * spacing_x
                y = start_y + row * spacing_y
                
                is_unlocked = level_num in self.unlocked_levels or level_num <= max(self.unlocked_levels, default=0) + 1
                
                if level_num <= self.max_main_level:
                    level_name = f"关卡 {level_num}"
                else:
                    if level_num == 11:
                        level_name = "隐藏关1"
                    else:
                        level_name = "隐藏关2"
                
                button = Button(
                    x, y, 150, 130, "",
                    color=LIGHT_GREEN if is_unlocked else GRAY
                )
                button.level_num = level_num
                button.unlocked = is_unlocked
                button.level_name = level_name
                
                self.level_buttons.append(button)
        
        self.difficulty_label = Label(center_x, 580, "难度:", color=WHITE, font_size=32, centered=True)
        self.easy_button = Button(center_x - 180, 610, 100, 40, "简单", color=GREEN)
        self.normal_button = Button(center_x - 50, 610, 100, 40, "普通", color=YELLOW)
        self.hard_button = Button(center_x + 80, 610, 100, 40, "困难", color=RED)
        
        self.difficulty = getattr(self.game, 'difficulty', 'normal')
        self._update_difficulty_buttons()
        
        self.back_button = Button(50, 610, 100, 40, "返回")
    
    def _update_difficulty_buttons(self):
        self.easy_button.color = GREEN if self.difficulty == 'easy' else GRAY
        self.normal_button.color = YELLOW if self.difficulty == 'normal' else GRAY
        self.hard_button.color = RED if self.difficulty == 'hard' else GRAY
    
    def handle_events(self, events):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_click = True
        
        for button in self.level_buttons:
            if button.update(mouse_pos, mouse_click) and button.unlocked:
                self.game.audio_manager.play_sound("menu_confirm")
                self._start_level(button.level_num)
                return
        
        if self.easy_button.update(mouse_pos, mouse_click):
            self.difficulty = 'easy'
            self.game.difficulty = 'easy'
            self._update_difficulty_buttons()
            self.game.audio_manager.play_sound("menu_select")
        
        if self.normal_button.update(mouse_pos, mouse_click):
            self.difficulty = 'normal'
            self.game.difficulty = 'normal'
            self._update_difficulty_buttons()
            self.game.audio_manager.play_sound("menu_select")
        
        if self.hard_button.update(mouse_pos, mouse_click):
            self.difficulty = 'hard'
            self.game.difficulty = 'hard'
            self._update_difficulty_buttons()
            self.game.audio_manager.play_sound("menu_select")
        
        if self.back_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_select")
            self.exit_state()
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.exit_state()
    
    def _start_level(self, level_num):
        self.game.current_level = level_num
        self.game.difficulty = self.difficulty
        
        if not hasattr(self.game, 'selected_character'):
            self.game.selected_character = "knight"
        
        from states.game_play_state import GamePlayState
        GamePlayState(self.game).enter_state()
    
    def update(self, dt):
        pass
    
    def render(self, screen):
        screen.fill(BACKGROUND_COLOR)
        
        self.title_label.render(screen)
        
        font_large = pygame.font.Font(None, 40)
        font_medium = pygame.font.Font(None, 32)
        font_small = pygame.font.Font(None, 24)
        
        for button in self.level_buttons:
            button.render(screen)
            
            theme_key = LEVEL_THEMES.get(button.level_num, "forest")
            theme = THEMES.get(theme_key, THEMES["forest"])
            
            if button.unlocked:
                name_surface = font_medium.render(button.level_name, True, WHITE)
                name_rect = name_surface.get_rect(center=button.rect.center)
                screen.blit(name_surface, (name_rect.x, name_rect.y - 20))
                
                theme_surface = font_small.render(theme["name"], True, YELLOW)
                theme_rect = theme_surface.get_rect(center=button.rect.center)
                screen.blit(theme_surface, (theme_rect.x, theme_rect.y + 10))
            else:
                lock_surface = font_large.render("🔒", True, GRAY)
                lock_rect = lock_surface.get_rect(center=button.rect.center)
                screen.blit(lock_surface, lock_rect)
                
                name_surface = font_small.render(button.level_name, True, GRAY)
                name_rect = name_surface.get_rect(center=button.rect.center)
                screen.blit(name_surface, (name_rect.x, name_rect.y + 30))
        
        self.difficulty_label.render(screen)
        self.easy_button.render(screen)
        self.normal_button.render(screen)
        self.hard_button.render(screen)
        self.back_button.render(screen)
        
        stats_text = f"已解锁: {len([b for b in self.level_buttons if b.unlocked])}/{len(self.level_buttons)} 关卡"
        stats_surface = font_small.render(stats_text, True, GRAY)
        screen.blit(stats_surface, (10, SCREEN_HEIGHT - 30))
