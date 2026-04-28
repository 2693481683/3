import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Button, Label, Panel
from config.settings import *


class AchievementsState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        self.achievements = ACHIEVEMENTS.copy()
        
        if hasattr(game, 'achievement_manager'):
            for aid in game.achievement_manager.unlocked_achievements:
                if aid in self.achievements:
                    self.achievements[aid]["unlocked"] = True
        
        self.achievement_list = list(self.achievements.items())
        self.selected_index = 0
        self.scroll_offset = 0
        self.max_visible = 4
        
        center_x = SCREEN_WIDTH // 2
        
        self.title_label = Label(center_x, 50, "成就系统", color=YELLOW, font_size=48, centered=True)
        
        self.up_button = Button(SCREEN_WIDTH - 80, 120, 50, 50, "↑")
        self.down_button = Button(SCREEN_WIDTH - 80, SCREEN_HEIGHT - 120, 50, 50, "↓")
        
        self.back_button = Button(center_x - 100, SCREEN_HEIGHT - 80, 200, 50, "返回")
        
        self._update_buttons()
    
    def _update_buttons(self):
        total_achievements = len(self.achievement_list)
        
        if self.scroll_offset <= 0:
            self.up_button.color = GRAY
        else:
            self.up_button.color = DARK_GREEN
        
        if self.scroll_offset + self.max_visible >= total_achievements:
            self.down_button.color = GRAY
        else:
            self.down_button.color = DARK_GREEN
    
    def handle_events(self, events):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_click = True
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4:
                    self.scroll_offset = max(0, self.scroll_offset - 1)
                    self._update_buttons()
                elif event.button == 5:
                    max_offset = max(0, len(self.achievement_list) - self.max_visible)
                    self.scroll_offset = min(max_offset, self.scroll_offset + 1)
                    self._update_buttons()
        
        if self.up_button.update(mouse_pos, mouse_click) and self.scroll_offset > 0:
            self.scroll_offset -= 1
            self._update_buttons()
            if hasattr(self.game, 'audio_manager'):
                self.game.audio_manager.play_sound("menu_select")
        
        if self.down_button.update(mouse_pos, mouse_click):
            max_offset = max(0, len(self.achievement_list) - self.max_visible)
            if self.scroll_offset < max_offset:
                self.scroll_offset += 1
                self._update_buttons()
                if hasattr(self.game, 'audio_manager'):
                    self.game.audio_manager.play_sound("menu_select")
        
        if self.back_button.update(mouse_pos, mouse_click):
            if hasattr(self.game, 'audio_manager'):
                self.game.audio_manager.play_sound("menu_select")
            self.exit_state()
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.scroll_offset = max(0, self.scroll_offset - 1)
                    self._update_buttons()
                elif event.key == pygame.K_DOWN:
                    max_offset = max(0, len(self.achievement_list) - self.max_visible)
                    self.scroll_offset = min(max_offset, self.scroll_offset + 1)
                    self._update_buttons()
                elif event.key == pygame.K_ESCAPE:
                    self.exit_state()
    
    def update(self, dt):
        pass
    
    def render(self, screen):
        screen.fill(BACKGROUND_COLOR)
        
        self.title_label.render(screen)
        
        center_x = SCREEN_WIDTH // 2
        
        title_font = pygame.font.Font(None, 36)
        desc_font = pygame.font.Font(None, 28)
        small_font = pygame.font.Font(None, 24)
        
        visible_achievements = self.achievement_list[self.scroll_offset:self.scroll_offset + self.max_visible]
        
        for i, (aid, achievement) in enumerate(visible_achievements):
            y = 100 + i * 130
            
            is_unlocked = achievement.get("unlocked", False)
            
            panel_color = DARK_GREEN if is_unlocked else GRAY
            panel = Panel(center_x - 350, y, 700, 120, color=panel_color, alpha=200)
            panel.render(screen)
            
            icon_x = center_x - 330
            icon_y = y + 30
            
            if is_unlocked:
                pygame.draw.circle(screen, GOLD, (icon_x + 25, icon_y + 25), 25)
                pygame.draw.circle(screen, YELLOW, (icon_x + 25, icon_y + 25), 20)
                
                icon_text = title_font.render("★", True, WHITE)
                screen.blit(icon_text, (icon_x + 15, icon_y + 10))
            else:
                pygame.draw.circle(screen, GRAY, (icon_x + 25, icon_y + 25), 25)
                lock_text = title_font.render("🔒", True, DARK_GREEN)
                screen.blit(lock_text, (icon_x + 12, icon_y + 8))
            
            name_color = YELLOW if is_unlocked else GRAY
            name_surface = title_font.render(achievement["name"], True, name_color)
            screen.blit(name_surface, (center_x - 260, y + 20))
            
            desc_color = WHITE if is_unlocked else GRAY
            desc_surface = desc_font.render(achievement["description"], True, desc_color)
            screen.blit(desc_surface, (center_x - 260, y + 55))
            
            reward_surface = small_font.render(f"奖励: {achievement['reward']}", True, CYAN if is_unlocked else GRAY)
            screen.blit(reward_surface, (center_x - 260, y + 90))
        
        self.up_button.render(screen)
        self.down_button.render(screen)
        self.back_button.render(screen)
        
        progress_text = f"已解锁: {len([a for a in self.achievements.values() if a.get('unlocked', False)])}/{len(self.achievements)}"
        progress_label = Label(center_x, 90, progress_text, color=GRAY, font_size=28, centered=True)
        progress_label.render(screen)
