import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Button, Label, Panel
from core.data_manager import LeaderboardManager
from config.settings import *


class LeaderboardState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        self.leaderboard_manager = LeaderboardManager()
        
        center_x = SCREEN_WIDTH // 2
        
        self.title_label = Label(center_x, 60, "排行榜", color=YELLOW, font_size=48, centered=True)
        
        self.total_button = Button(center_x - 120, 120, 100, 40, "总积分")
        self.fastest_button = Button(center_x + 20, 120, 100, 40, "最快时间")
        
        self.current_view = "total"
        
        self.back_button = Button(center_x - 100, SCREEN_HEIGHT - 80, 200, 50, "返回")
        
        self._update_view()
    
    def _update_view(self):
        if self.current_view == "total":
            self.total_button.color = LIGHT_GREEN
            self.fastest_button.color = GRAY
            self.data = self.leaderboard_manager.get_top_scores("total_score", 10)
        else:
            self.total_button.color = GRAY
            self.fastest_button.color = LIGHT_GREEN
            self.data = self.leaderboard_manager.get_top_scores("fastest_time", 10)
    
    def handle_events(self, events):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_click = True
        
        if self.total_button.update(mouse_pos, mouse_click):
            self.current_view = "total"
            self._update_view()
            if hasattr(self.game, 'audio_manager'):
                self.game.audio_manager.play_sound("menu_select")
        
        if self.fastest_button.update(mouse_pos, mouse_click):
            self.current_view = "fastest"
            self._update_view()
            if hasattr(self.game, 'audio_manager'):
                self.game.audio_manager.play_sound("menu_select")
        
        if self.back_button.update(mouse_pos, mouse_click):
            if hasattr(self.game, 'audio_manager'):
                self.game.audio_manager.play_sound("menu_select")
            self.exit_state()
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.exit_state()
    
    def update(self, dt):
        pass
    
    def render(self, screen):
        screen.fill(BACKGROUND_COLOR)
        
        self.title_label.render(screen)
        self.total_button.render(screen)
        self.fastest_button.render(screen)
        
        center_x = SCREEN_WIDTH // 2
        
        header_font = pygame.font.Font(None, 32)
        data_font = pygame.font.Font(None, 28)
        
        if self.current_view == "total":
            header_text = "排名    玩家名        积分        关卡        日期"
        else:
            header_text = "排名    玩家名        时间(秒)    关卡        日期"
        
        header_surface = header_font.render(header_text, True, GRAY)
        screen.blit(header_surface, (center_x - 350, 180))
        
        pygame.draw.line(screen, GRAY, (center_x - 360, 210), (center_x + 360, 210), 2)
        
        for i, entry in enumerate(self.data):
            y = 230 + i * 40
            
            rank_color = YELLOW if i < 3 else WHITE
            rank_surface = data_font.render(f"{i+1}.", True, rank_color)
            screen.blit(rank_surface, (center_x - 350, y))
            
            name_surface = data_font.render(f"{entry.get('name', '未知')}", True, WHITE)
            screen.blit(name_surface, (center_x - 250, y))
            
            if self.current_view == "total":
                score_surface = data_font.render(f"{entry.get('score', 0)}", True, YELLOW)
                screen.blit(score_surface, (center_x - 80, y))
            else:
                time_surface = data_font.render(f"{entry.get('time_taken', 0)}", True, CYAN)
                screen.blit(time_surface, (center_x - 80, y))
            
            level_surface = data_font.render(f"{entry.get('level', 1)}", True, WHITE)
            screen.blit(level_surface, (center_x + 80, y))
            
            date_surface = data_font.render(f"{entry.get('date', '未知')}", True, GRAY)
            screen.blit(date_surface, (center_x + 200, y))
        
        if not self.data:
            empty_label = Label(center_x, 300, "暂无记录", color=GRAY, font_size=36, centered=True)
            empty_label.render(screen)
        
        self.back_button.render(screen)
