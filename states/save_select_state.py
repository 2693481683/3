import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Button, Label, Panel
from core.data_manager import SaveManager
from config.settings import *


class SaveSelectState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        self.save_manager = SaveManager()
        self.save_slots = self.save_manager.get_all_save_slots()
        
        center_x = SCREEN_WIDTH // 2
        
        self.title_label = Label(center_x, 60, "选择存档", color=YELLOW, font_size=48, centered=True)
        
        self.slot_buttons = []
        self.delete_buttons = []
        
        for i in range(3):
            slot = self.save_slots[i] if i < len(self.save_slots) else {"exists": False}
            
            if slot["exists"]:
                text = f"存档槽 {i+1}\n关卡: {slot.get('level', 1)}\n积分: {slot.get('score', 0)}\n时间: {slot.get('play_time', 0)}秒"
            else:
                text = f"存档槽 {i+1}\n空存档"
            
            button = Button(
                center_x - 150, 
                150 + i * 130, 
                300, 
                120, 
                "",
                color=DARK_GREEN if slot["exists"] else GRAY
            )
            self.slot_buttons.append(button)
            
            delete_button = Button(
                center_x + 180,
                150 + i * 130 + 40,
                60,
                40,
                "删除",
                color=RED
            )
            self.delete_buttons.append(delete_button)
        
        self.back_button = Button(center_x - 100, SCREEN_HEIGHT - 100, 200, 50, "返回")
        
        self.selected_slot = None
        self.confirm_delete = False
        self.delete_slot = None
    
    def handle_events(self, events):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_click = True
        
        if self.confirm_delete:
            self._handle_delete_confirm(mouse_pos, mouse_click)
            return
        
        for i, button in enumerate(self.slot_buttons):
            if button.update(mouse_pos, mouse_click):
                self.game.audio_manager.play_sound("menu_confirm")
                self._select_slot(i)
                return
        
        for i, button in enumerate(self.delete_buttons):
            slot = self.save_slots[i] if i < len(self.save_slots) else {"exists": False}
            if slot["exists"] and button.update(mouse_pos, mouse_click):
                self.game.audio_manager.play_sound("menu_select")
                self.confirm_delete = True
                self.delete_slot = i
                return
        
        if self.back_button.update(mouse_pos, mouse_click):
            self.game.audio_manager.play_sound("menu_select")
            self.exit_state()
            return
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.exit_state()
    
    def _handle_delete_confirm(self, mouse_pos, mouse_click):
        if not hasattr(self, 'confirm_buttons'):
            center_x = SCREEN_WIDTH // 2
            self.confirm_panel = Panel(center_x - 200, 250, 400, 150, color=GRAY, alpha=230)
            self.confirm_label = Label(center_x, 280, "确定要删除这个存档吗？", color=WHITE, font_size=32, centered=True)
            self.yes_button = Button(center_x - 120, 340, 100, 40, "确定", color=RED)
            self.no_button = Button(center_x + 20, 340, 100, 40, "取消", color=DARK_GREEN)
            self.confirm_buttons = [self.yes_button, self.no_button]
        
        if self.yes_button.update(mouse_pos, mouse_click):
            self.save_manager.delete_save(self.delete_slot)
            self.save_slots = self.save_manager.get_all_save_slots()
            self._update_slot_buttons()
            self.confirm_delete = False
            delattr(self, 'confirm_buttons')
            self.game.audio_manager.play_sound("menu_confirm")
            return
        
        if self.no_button.update(mouse_pos, mouse_click):
            self.confirm_delete = False
            delattr(self, 'confirm_buttons')
            self.game.audio_manager.play_sound("menu_select")
            return
        
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.confirm_delete = False
                    delattr(self, 'confirm_buttons')
    
    def _update_slot_buttons(self):
        for i in range(3):
            slot = self.save_slots[i] if i < len(self.save_slots) else {"exists": False}
            
            if slot["exists"]:
                text = f"存档槽 {i+1}\n关卡: {slot.get('level', 1)}\n积分: {slot.get('score', 0)}\n时间: {slot.get('play_time', 0)}秒"
                self.slot_buttons[i].color = DARK_GREEN
            else:
                text = f"存档槽 {i+1}\n空存档"
                self.slot_buttons[i].color = GRAY
    
    def _select_slot(self, slot_index):
        slot = self.save_slots[slot_index] if slot_index < len(self.save_slots) else {"exists": False}
        
        game_data = {
            "current_slot": slot_index,
            "new_game": not slot["exists"]
        }
        
        if slot["exists"]:
            loaded_data = self.save_manager.load_game(slot_index)
            if loaded_data:
                game_data.update(loaded_data)
        
        self.game.game_data = game_data
        self.game.current_slot = slot_index
        
        from states.level_select_state import LevelSelectState
        LevelSelectState(self.game).enter_state()
    
    def update(self, dt):
        pass
    
    def render(self, screen):
        screen.fill(BACKGROUND_COLOR)
        
        self.title_label.render(screen)
        
        for button in self.slot_buttons:
            button.render(screen)
        
        for i, button in enumerate(self.delete_buttons):
            slot = self.save_slots[i] if i < len(self.save_slots) else {"exists": False}
            if slot["exists"]:
                button.render(screen)
        
        self._render_slot_text(screen)
        
        self.back_button.render(screen)
        
        if self.confirm_delete and hasattr(self, 'confirm_panel'):
            self.confirm_panel.render(screen)
            self.confirm_label.render(screen)
            self.yes_button.render(screen)
            self.no_button.render(screen)
    
    def _render_slot_text(self, screen):
        font_small = pygame.font.Font(None, 28)
        font_large = pygame.font.Font(None, 36)
        
        for i in range(3):
            slot = self.save_slots[i] if i < len(self.save_slots) else {"exists": False}
            button = self.slot_buttons[i]
            
            title_surface = font_large.render(f"存档槽 {i+1}", True, YELLOW)
            title_rect = title_surface.get_rect(center=(button.rect.centerx, button.rect.y + 25))
            screen.blit(title_surface, title_rect)
            
            if slot["exists"]:
                level_surface = font_small.render(f"关卡: {slot.get('level', 1)}", True, WHITE)
                score_surface = font_small.render(f"积分: {slot.get('score', 0)}", True, WHITE)
                time_surface = font_small.render(f"时间: {slot.get('play_time', 0)}秒", True, WHITE)
                
                screen.blit(level_surface, (button.rect.x + 20, button.rect.y + 50))
                screen.blit(score_surface, (button.rect.x + 20, button.rect.y + 75))
                screen.blit(time_surface, (button.rect.x + 150, button.rect.y + 75))
            else:
                empty_surface = font_large.render("空存档 - 点击开始新游戏", True, GRAY)
                empty_rect = empty_surface.get_rect(center=button.rect.center)
                screen.blit(empty_surface, empty_rect)
