import pygame
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import *
from core.audio import AudioManager
from core.data_manager import SaveManager, AchievementManager, LeaderboardManager
from core.player_stats import PlayerStats
from states.menu_state import MainMenuState


class Game:
    def __init__(self):
        pygame.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("像素冒险闯关 - 加强版")
        
        self.clock = pygame.time.Clock()
        self.running = True
        self.dt = 0
        
        self.state_stack = []
        
        self.audio_manager = AudioManager()
        self.save_manager = SaveManager()
        self.achievement_manager = AchievementManager()
        self.leaderboard_manager = LeaderboardManager()
        
        self.player_stats = PlayerStats()
        
        self.current_slot = 0
        self.selected_character = "knight"
        self.current_level = 1
        self.difficulty = "normal"
        self.total_score = 0
        
        self.sound_volume = 70
        self.music_volume = 50
        self.fullscreen = False
        self.show_fps = False
        
        self._load_global_settings()
        self._setup_initial_state()
    
    def _load_global_settings(self):
        settings_path = "settings.json"
        if os.path.exists(settings_path):
            try:
                with open(settings_path, "r") as f:
                    settings = json.load(f)
                    self.sound_volume = settings.get("sound_volume", 70)
                    self.music_volume = settings.get("music_volume", 50)
                    self.fullscreen = settings.get("fullscreen", False)
                    self.show_fps = settings.get("show_fps", False)
                    
                    self.audio_manager.set_sound_volume(self.sound_volume / 100)
                    self.audio_manager.set_music_volume(self.music_volume / 100)
            except:
                pass
    
    def _save_global_settings(self):
        settings_path = "settings.json"
        settings = {
            "sound_volume": self.sound_volume,
            "music_volume": self.music_volume,
            "fullscreen": self.fullscreen,
            "show_fps": self.show_fps
        }
        with open(settings_path, "w") as f:
            json.dump(settings, f, indent=2)
    
    def _setup_initial_state(self):
        main_menu = MainMenuState(self)
        main_menu.enter_state()
    
    def handle_events(self):
        events = pygame.event.get()
        
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
                self._save_global_settings()
        
        if self.state_stack:
            current_state = self.state_stack[-1]
            current_state.handle_events(events)
    
    def update(self):
        if self.state_stack:
            current_state = self.state_stack[-1]
            current_state.update(self.dt)
    
    def render(self):
        if self.state_stack:
            current_state = self.state_stack[-1]
            current_state.render(self.screen)
        
        pygame.display.flip()
    
    def run(self):
        while self.running:
            self.dt = self.clock.tick(FPS)
            
            self.handle_events()
            self.update()
            self.render()
        
        pygame.quit()
        sys.exit()


import json

if __name__ == "__main__":
    game = Game()
    game.run()
