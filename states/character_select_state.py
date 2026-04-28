import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Button, Label, Panel
from config.settings import *


class CharacterSelectState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        self.characters = CHARACTERS.copy()
        self.selected_index = 0
        
        if not hasattr(self.game, 'player_stats'):
            from core.player_stats import PlayerStats
            self.game.player_stats = PlayerStats()
        
        self.unlocked_chars = self.game.player_stats.unlocked_characters
        for char_id in self.unlocked_chars:
            if char_id in self.characters:
                self.characters[char_id]["unlocked"] = True
        
        self.character_list = list(self.characters.keys())
        
        center_x = SCREEN_WIDTH // 2
        
        self.title_label = Label(center_x, 60, "选择角色", color=YELLOW, font_size=48, centered=True)
        
        self.left_button = Button(80, 280, 60, 60, "<", font_size=48)
        self.right_button = Button(SCREEN_WIDTH - 140, 280, 60, 60, ">", font_size=48)
        
        self.character_panel = Panel(center_x - 200, 150, 400, 350, color=DARK_GREEN, alpha=200)
        
        self.select_button = Button(center_x - 100, 520, 200, 50, "选择此角色")
        self.back_button = Button(center_x - 100, 590, 200, 50, "返回")
        
        self.character_preview = None
        self._update_preview()
    
    def _update_preview(self):
        char_id = self.character_list[self.selected_index]
        char_data = self.characters[char_id]
        
        self.preview_surface = pygame.Surface((100, 120), pygame.SRCALPHA)
        
        color = char_data["color"]
        
        pygame.draw.rect(self.preview_surface, color, (30, 50, 40, 48))
        pygame.draw.rect(self.preview_surface, (255, 220, 180), (30, 16, 40, 40))
        
        if char_id == "knight":
            pygame.draw.rect(self.preview_surface, DARK_GREEN, (30, 8, 40, 16))
        elif char_id == "archer":
            pygame.draw.rect(self.preview_surface, BROWN, (22, 8, 56, 16))
        elif char_id == "mage":
            pygame.draw.rect(self.preview_surface, PURPLE, (22, 0, 56, 24))
            pygame.draw.rect(self.preview_surface, PURPLE, (38, -8, 24, 16))
        elif char_id == "ninja":
            pygame.draw.rect(self.preview_surface, BLACK, (22, 8, 56, 24))
            pygame.draw.rect(self.preview_surface, BLACK, (30, 24, 40, 8))
        
        pygame.draw.rect(self.preview_surface, BLACK, (38, 28, 8, 8))
        pygame.draw.rect(self.preview_surface, BLACK, (54, 28, 8, 8))
        
        pygame.draw.rect(self.preview_surface, GRAY, (30, 98, 16, 22))
        pygame.draw.rect(self.preview_surface, GRAY, (54, 98, 16, 22))
    
    def handle_events(self, events):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_click = True
        
        if self.left_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_select")
            self.selected_index = (self.selected_index - 1) % len(self.character_list)
            self._update_preview()
        
        if self.right_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_select")
            self.selected_index = (self.selected_index + 1) % len(self.character_list)
            self._update_preview()
        
        if self.select_button.update(mouse_pos, mouse_click):
            char_id = self.character_list[self.selected_index]
            if self.characters[char_id]["unlocked"]:
                self.game.audio_manager.play_sound("menu_confirm")
                self.game.selected_character = char_id
                if hasattr(self.game, 'game_data'):
                    self.game.game_data["character_type"] = char_id
                self.exit_state()
            else:
                self.game.audio_manager.play_sound("hurt")
        
        if self.back_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_select")
            self.exit_state()
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.selected_index = (self.selected_index - 1) % len(self.character_list)
                    self._update_preview()
                elif event.key == pygame.K_RIGHT:
                    self.selected_index = (self.selected_index + 1) % len(self.character_list)
                    self._update_preview()
                elif event.key == pygame.K_RETURN:
                    char_id = self.character_list[self.selected_index]
                    if self.characters[char_id]["unlocked"]:
                        self.game.selected_character = char_id
                        self.exit_state()
                elif event.key == pygame.K_ESCAPE:
                    self.exit_state()
    
    def update(self, dt):
        pass
    
    def render(self, screen):
        screen.fill(BACKGROUND_COLOR)
        
        self.title_label.render(screen)
        
        self.left_button.render(screen)
        self.right_button.render(screen)
        
        self.character_panel.render(screen)
        
        center_x = SCREEN_WIDTH // 2
        
        char_id = self.character_list[self.selected_index]
        char_data = self.characters[char_id]
        
        preview_x = center_x - 50
        preview_y = 180
        screen.blit(self.preview_surface, (preview_x, preview_y))
        
        font_large = pygame.font.Font(None, 40)
        font_medium = pygame.font.Font(None, 32)
        font_small = pygame.font.Font(None, 28)
        
        name_color = YELLOW if char_data["unlocked"] else GRAY
        name_surface = font_large.render(char_data["name"], True, name_color)
        name_rect = name_surface.get_rect(center=(center_x, 320))
        screen.blit(name_surface, name_rect)
        
        desc_surface = font_medium.render(char_data["description"], True, WHITE)
        desc_rect = desc_surface.get_rect(center=(center_x, 360))
        screen.blit(desc_surface, desc_rect)
        
        skill_name_surface = font_medium.render(f"技能: {char_data['skill_name']}", True, CYAN)
        skill_name_rect = skill_name_surface.get_rect(center=(center_x, 400))
        screen.blit(skill_name_surface, skill_name_rect)
        
        skill_desc_surface = font_small.render(char_data["skill_description"], True, LIGHT_GREEN)
        skill_desc_rect = skill_desc_surface.get_rect(center=(center_x, 430))
        screen.blit(skill_desc_surface, skill_desc_rect)
        
        stats_text = f"生命: {char_data['base_health']} | 速度: {char_data['base_speed']} | 跳跃: {abs(char_data['base_jump'])}"
        stats_surface = font_small.render(stats_text, True, GRAY)
        stats_rect = stats_surface.get_rect(center=(center_x, 460))
        screen.blit(stats_surface, stats_rect)
        
        if not char_data["unlocked"]:
            lock_surface = font_medium.render(f"🔒 解锁条件: {char_data['unlock_condition']}", True, RED)
            lock_rect = lock_surface.get_rect(center=(center_x, 490))
            screen.blit(lock_surface, lock_rect)
        
        nav_text = f"{self.selected_index + 1} / {len(self.character_list)}"
        nav_surface = font_small.render(nav_text, True, WHITE)
        nav_rect = nav_surface.get_rect(center=(center_x, 160))
        screen.blit(nav_surface, nav_rect)
        
        self.select_button.render(screen)
        self.back_button.render(screen)
