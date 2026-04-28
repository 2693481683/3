import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Button, Label, Panel, Slider
from config.settings import *


class OptionsState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        center_x = SCREEN_WIDTH // 2
        
        self.title_label = Label(center_x, 60, "游戏设置", color=YELLOW, font_size=48, centered=True)
        
        self.sound_volume_label = Label(center_x - 200, 150, "音效音量:", color=WHITE, font_size=32)
        self.sound_slider = Slider(center_x - 50, 150, 250, 30, 0, 100, 
                                     int(getattr(self.game, 'sound_volume', 70)))
        
        self.music_volume_label = Label(center_x - 200, 220, "音乐音量:", color=WHITE, font_size=32)
        self.music_slider = Slider(center_x - 50, 220, 250, 30, 0, 100,
                                     int(getattr(self.game, 'music_volume', 50)))
        
        self.fullscreen_label = Label(center_x - 200, 290, "全屏模式:", color=WHITE, font_size=32)
        self.fullscreen_button = Button(center_x - 50, 290, 150, 40, 
                                         "开启" if getattr(self.game, 'fullscreen', False) else "关闭")
        
        self.fps_label = Label(center_x - 200, 360, "显示FPS:", color=WHITE, font_size=32)
        self.fps_button = Button(center_x - 50, 360, 150, 40,
                                   "开启" if getattr(self.game, 'show_fps', False) else "关闭")
        
        self.controls_label = Label(center_x, 440, "操作说明", color=YELLOW, font_size=36, centered=True)
        
        self.back_button = Button(center_x - 100, 550, 200, 50, "返回")
        
        self.mouse_down = False
        self.prev_mouse_state = False
    
    def handle_events(self, events):
        mouse_pos = pygame.mouse.get_pos()
        
        mouse_click = False
        mouse_release = False
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_click = True
                self.mouse_down = True
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                mouse_release = True
                self.mouse_down = False
        
        self.sound_slider.update(mouse_pos, self.mouse_down, mouse_release)
        self.music_slider.update(mouse_pos, self.mouse_down, mouse_release)
        
        self.game.sound_volume = self.sound_slider.value
        self.game.music_volume = self.music_slider.value
        
        if hasattr(self.game, 'audio_manager'):
            self.game.audio_manager.set_sound_volume(self.sound_slider.value / 100)
            self.game.audio_manager.set_music_volume(self.music_slider.value / 100)
        
        if self.fullscreen_button.update(mouse_pos, mouse_click):
            self.game.fullscreen = not getattr(self.game, 'fullscreen', False)
            self.fullscreen_button.set_text("开启" if self.game.fullscreen else "关闭")
            self.game.audio_manager.play_sound("menu_select")
        
        if self.fps_button.update(mouse_pos, mouse_click):
            self.game.show_fps = not getattr(self.game, 'show_fps', False)
            self.fps_button.set_text("开启" if self.game.show_fps else "关闭")
            self.game.audio_manager.play_sound("menu_select")
        
        if self.back_button.update(mouse_pos, mouse_click):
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
        
        self.sound_volume_label.render(screen)
        self.sound_slider.render(screen)
        sound_value_label = Label(self.sound_slider.rect.right + 20, self.sound_slider.rect.y + 5,
                                    f"{int(self.sound_slider.value)}%", color=WHITE, font_size=28)
        sound_value_label.render(screen)
        
        self.music_volume_label.render(screen)
        self.music_slider.render(screen)
        music_value_label = Label(self.music_slider.rect.right + 20, self.music_slider.rect.y + 5,
                                    f"{int(self.music_slider.value)}%", color=WHITE, font_size=28)
        music_value_label.render(screen)
        
        self.fullscreen_label.render(screen)
        self.fullscreen_button.render(screen)
        
        self.fps_label.render(screen)
        self.fps_button.render(screen)
        
        self.controls_label.render(screen)
        
        font_small = pygame.font.Font(None, 28)
        controls = [
            "方向键 ← → : 左右移动",
            "方向键 ↑ : 跳跃",
            "空格键 : 使用技能",
            "ESC : 暂停游戏",
            "R : 游戏结束后重新开始",
            "N : 关卡完成后进入下一关"
        ]
        
        for i, control in enumerate(controls):
            text_surface = font_small.render(control, True, GRAY)
            screen.blit(text_surface, (SCREEN_WIDTH // 2 - 150, 480 + i * 30))
        
        self.back_button.render(screen)
