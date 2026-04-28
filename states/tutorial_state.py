import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.game_state import GameState
from core.ui_elements import Button, Label, Panel
from config.settings import *


class TutorialState(GameState):
    def __init__(self, game):
        super().__init__(game)
        
        self.current_page = 0
        self.total_pages = 5
        
        center_x = SCREEN_WIDTH // 2
        
        self.title_label = Label(center_x, 50, "游戏教程", color=YELLOW, font_size=48, centered=True)
        
        self.prev_button = Button(center_x - 200, SCREEN_HEIGHT - 80, 120, 50, "上一页")
        self.next_button = Button(center_x + 80, SCREEN_HEIGHT - 80, 120, 50, "下一页")
        self.back_button = Button(center_x - 60, SCREEN_HEIGHT - 80, 120, 50, "返回")
        
        self._update_buttons()
    
    def _update_buttons(self):
        if self.current_page <= 0:
            self.prev_button.color = GRAY
        else:
            self.prev_button.color = DARK_GREEN
        
        if self.current_page >= self.total_pages - 1:
            self.next_button.color = GRAY
        else:
            self.next_button.color = DARK_GREEN
        
        if self.current_page == 0:
            self.back_button.color = DARK_GREEN
            self.prev_button.color = GRAY
        else:
            self.back_button.color = GRAY
    
    def handle_events(self, events):
        mouse_pos = pygame.mouse.get_pos()
        mouse_click = False
        
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_click = True
        
        if self.prev_button.update(mouse_pos, mouse_click) and self.current_page > 0:
            self.current_page -= 1
            self._update_buttons()
            if hasattr(self.game, 'audio_manager'):
                self.game.audio_manager.play_sound("menu_select")
        
        if self.next_button.update(mouse_pos, mouse_click) and self.current_page < self.total_pages - 1:
            self.current_page += 1
            self._update_buttons()
            if hasattr(self.game, 'audio_manager'):
                self.game.audio_manager.play_sound("menu_select")
        
        if self.back_button.update(mouse_pos, mouse_click):
            if hasattr(self.game, 'audio_manager'):
                self.game.audio_manager.play_sound("menu_select")
            self.exit_state()
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and self.current_page > 0:
                    self.current_page -= 1
                    self._update_buttons()
                elif event.key == pygame.K_RIGHT and self.current_page < self.total_pages - 1:
                    self.current_page += 1
                    self._update_buttons()
                elif event.key == pygame.K_ESCAPE:
                    self.exit_state()
    
    def update(self, dt):
        pass
    
    def render(self, screen):
        screen.fill(BACKGROUND_COLOR)
        
        self.title_label.render(screen)
        
        center_x = SCREEN_WIDTH // 2
        
        page_font = pygame.font.Font(None, 28)
        page_text = f"第 {self.current_page + 1} / {self.total_pages} 页"
        page_surface = page_font.render(page_text, True, GRAY)
        page_rect = page_surface.get_rect(center=(center_x, 90))
        screen.blit(page_surface, page_rect)
        
        if self.current_page == 0:
            self._render_page_1(screen, center_x)
        elif self.current_page == 1:
            self._render_page_2(screen, center_x)
        elif self.current_page == 2:
            self._render_page_3(screen, center_x)
        elif self.current_page == 3:
            self._render_page_4(screen, center_x)
        elif self.current_page == 4:
            self._render_page_5(screen, center_x)
        
        self.prev_button.render(screen)
        self.next_button.render(screen)
        if self.current_page == 0:
            self.back_button.render(screen)
    
    def _render_page_1(self, screen, center_x):
        title_font = pygame.font.Font(None, 40)
        content_font = pygame.font.Font(None, 32)
        
        title_surface = title_font.render("基本操作", True, YELLOW)
        screen.blit(title_surface, (center_x - title_surface.get_width() // 2, 120))
        
        controls = [
            ("方向键 ← →", "左右移动角色"),
            ("方向键 ↑", "跳跃"),
            ("空格键", "使用角色技能"),
            ("ESC键", "暂停游戏"),
            ("R键", "游戏结束后重新开始"),
            ("N键", "关卡完成后进入下一关")
        ]
        
        for i, (key, desc) in enumerate(controls):
            y = 180 + i * 50
            
            key_surface = content_font.render(key, True, CYAN)
            screen.blit(key_surface, (center_x - 200, y))
            
            arrow_surface = content_font.render(":  ", True, WHITE)
            screen.blit(arrow_surface, (center_x - 50, y))
            
            desc_surface = content_font.render(desc, True, WHITE)
            screen.blit(desc_surface, (center_x - 20, y))
    
    def _render_page_2(self, screen, center_x):
        title_font = pygame.font.Font(None, 40)
        content_font = pygame.font.Font(None, 32)
        
        title_surface = title_font.render("道具系统", True, YELLOW)
        screen.blit(title_surface, (center_x - title_surface.get_width() // 2, 120))
        
        items = [
            ("❤️ 生命包", "恢复30点生命值", RED),
            ("💰 金币", "获得50积分", GOLD),
            ("2️⃣ 双倍积分", "10秒内积分翻倍", PURPLE),
            ("🛡️ 无敌护盾", "5秒内免疫伤害", CYAN),
            ("🏹 远程弹药", "获得3次远程攻击机会", BROWN),
            ("🥚 彩蛋", "隐藏的神秘奖励", GOLD)
        ]
        
        for i, (name, desc, color) in enumerate(items):
            y = 180 + i * 45
            
            name_surface = content_font.render(name, True, color)
            screen.blit(name_surface, (center_x - 250, y))
            
            desc_surface = content_font.render(f"- {desc}", True, WHITE)
            screen.blit(desc_surface, (center_x - 50, y))
    
    def _render_page_3(self, screen, center_x):
        title_font = pygame.font.Font(None, 40)
        content_font = pygame.font.Font(None, 32)
        small_font = pygame.font.Font(None, 26)
        
        title_surface = title_font.render("角色系统", True, YELLOW)
        screen.blit(title_surface, (center_x - title_surface.get_width() // 2, 120))
        
        characters = [
            ("⚔️ 骑士", "平衡型", "护盾: 5秒免疫伤害", BLUE),
            ("🏹 弓箭手", "远程型", "射击: 发射箭矢", GREEN),
            ("🔮 法师", "魔法型", "加速: 3秒速度翻倍", PURPLE),
            ("🥷 忍者", "敏捷型", "瞬移: 快速冲刺", GRAY)
        ]
        
        for i, (name, type_, skill, color) in enumerate(characters):
            y = 180 + i * 65
            
            name_surface = content_font.render(name, True, color)
            screen.blit(name_surface, (center_x - 280, y))
            
            type_surface = small_font.render(f"[{type_}]", True, GRAY)
            screen.blit(type_surface, (center_x - 180, y + 5))
            
            skill_surface = content_font.render(f"技能: {skill}", True, CYAN)
            screen.blit(skill_surface, (center_x - 50, y))
        
        note_surface = small_font.render("* 新角色通过完成成就解锁", True, YELLOW)
        screen.blit(note_surface, (center_x - note_surface.get_width() // 2, SCREEN_HEIGHT - 150))
    
    def _render_page_4(self, screen, center_x):
        title_font = pygame.font.Font(None, 40)
        content_font = pygame.font.Font(None, 32)
        small_font = pygame.font.Font(None, 26)
        
        title_surface = title_font.render("敌人系统与战斗技巧", True, YELLOW)
        screen.blit(title_surface, (center_x - title_surface.get_width() // 2, 120))
        
        enemies = [
            ("👹 普通敌人", "红色, 中等速度, 中等血量", RED),
            ("⚡ 快速敌人", "橙色, 高速, 低血量", ORANGE),
            ("🛡️ 坦克敌人", "深蓝色, 低速, 高血量", DARK_BLUE)
        ]
        
        for i, (name, desc, color) in enumerate(enemies):
            y = 180 + i * 50
            
            name_surface = content_font.render(name, True, color)
            screen.blit(name_surface, (center_x - 250, y))
            
            desc_surface = content_font.render(f"- {desc}", True, WHITE)
            screen.blit(desc_surface, (center_x - 50, y))
        
        tips = [
            "💡 从上方踩踏敌人可以造成伤害",
            "💡 击败敌人获得100积分",
            "💡 使用技能可以更有效地战斗",
            "💡 完美通关(不受伤害)有额外奖励"
        ]
        
        tips_title = title_font.render("战斗技巧", True, YELLOW)
        screen.blit(tips_title, (center_x - tips_title.get_width() // 2, 340))
        
        for i, tip in enumerate(tips):
            y = 390 + i * 35
            tip_surface = small_font.render(tip, True, LIGHT_GREEN)
            screen.blit(tip_surface, (center_x - 250, y))
    
    def _render_page_5(self, screen, center_x):
        title_font = pygame.font.Font(None, 40)
        content_font = pygame.font.Font(None, 32)
        small_font = pygame.font.Font(None, 26)
        
        title_surface = title_font.render("进阶系统", True, YELLOW)
        screen.blit(title_surface, (center_x - title_surface.get_width() // 2, 120))
        
        systems = [
            ("📊 成长系统", "击败敌人、收集道具获得经验值升级", "属性提升"),
            ("🏆 成就系统", "完成各种挑战解锁成就", "解锁角色/皮肤"),
            ("📈 排行榜", "记录最高积分和最快通关时间", "挑战记录"),
            ("💾 多存档", "支持3个存档槽,自动保存", "安全无忧"),
            ("🎯 隐藏关卡", "完成特定条件解锁隐藏关卡", "神秘彩蛋")
        ]
        
        for i, (name, desc, reward) in enumerate(systems):
            y = 180 + i * 55
            
            name_surface = content_font.render(name, True, CYAN)
            screen.blit(name_surface, (center_x - 280, y))
            
            desc_surface = small_font.render(desc, True, WHITE)
            screen.blit(desc_surface, (center_x - 100, y))
            
            reward_surface = small_font.render(f"→ {reward}", True, GOLD)
            screen.blit(reward_surface, (center_x + 150, y))
        
        tips = [
            "🎮 选择适合你风格的角色",
            "⏱️ 快速通关有时间奖励积分",
            "🔍 探索隐藏区域寻找彩蛋",
            "🏅 尝试不同难度获得更多挑战"
        ]
        
        tips_title = title_font.render("游戏小贴士", True, YELLOW)
        screen.blit(tips_title, (center_x - tips_title.get_width() // 2, 450))
        
        for i, tip in enumerate(tips):
            y = 500 + i * 30
            tip_surface = small_font.render(tip, True, LIGHT_GREEN)
            screen.blit(tip_surface, (center_x - 200, y))
