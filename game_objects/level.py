import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *


class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, theme="forest"):
        super().__init__()
        
        self.theme = theme
        theme_data = THEMES[theme]
        
        self.image = pygame.Surface((width, height))
        self.image.fill(theme_data["platform_color"])
        
        pygame.draw.rect(self.image, theme_data["grass_color"], (0, 0, width, 10))
        
        for i in range(0, width, 20):
            pygame.draw.rect(self.image, GRAY, (i + 5, 15, 10, 5))
        
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)


class MovingPlatform(Platform):
    def __init__(self, x, y, width, height, theme="forest", move_x=0, move_y=0, speed=2):
        super().__init__(x, y, width, height, theme)
        
        self.start_x = x
        self.start_y = y
        self.move_range_x = move_x
        self.move_range_y = move_y
        self.speed = speed
        
        self.direction = 1
        self.velocity_x = 0
        self.velocity_y = 0
    
    def update(self):
        if self.move_range_x > 0:
            self.rect.x += self.speed * self.direction
            if self.rect.x > self.start_x + self.move_range_x or self.rect.x < self.start_x:
                self.direction *= -1
            self.velocity_x = self.speed * self.direction
        
        if self.move_range_y > 0:
            self.rect.y += self.speed * self.direction
            if self.rect.y > self.start_y + self.move_range_y or self.rect.y < self.start_y:
                self.direction *= -1
            self.velocity_y = self.speed * self.direction


class Level:
    def __init__(self, level_num, theme="forest", difficulty="normal"):
        self.level_num = level_num
        self.theme = theme
        self.difficulty = difficulty
        self.theme_data = THEMES[theme]
        
        self.platforms = pygame.sprite.Group()
        self.moving_platforms = pygame.sprite.Group()
        self.enemies = []
        self.items = []
        self.hidden_items = []
        self.goal = pygame.Rect(0, 0, 60, 60)
        
        self.hidden_easter_egg = None
        self.easter_egg_found = False
        
        self._create_level()
    
    def _create_level(self):
        diff_multiplier = {
            "easy": 0.7,
            "normal": 1.0,
            "hard": 1.5
        }[self.difficulty]
        
        if self.level_num == 1:
            self._create_level_1(diff_multiplier)
        elif self.level_num == 2:
            self._create_level_2(diff_multiplier)
        elif self.level_num == 3:
            self._create_level_3(diff_multiplier)
        elif self.level_num == 4:
            self._create_level_4(diff_multiplier)
        elif self.level_num == 5:
            self._create_level_5(diff_multiplier)
        elif self.level_num == 6:
            self._create_level_6(diff_multiplier)
        elif self.level_num == 7:
            self._create_level_7(diff_multiplier)
        elif self.level_num == 8:
            self._create_level_8(diff_multiplier)
        elif self.level_num == 9:
            self._create_level_9(diff_multiplier)
        elif self.level_num == 10:
            self._create_level_10(diff_multiplier)
        elif self.level_num == 11:
            self._create_hidden_level_1(diff_multiplier)
        elif self.level_num == 12:
            self._create_hidden_level_2(diff_multiplier)
        else:
            self._create_level_1(diff_multiplier)
    
    def _create_level_1(self, diff):
        ground = Platform(0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60, self.theme)
        self.platforms.add(ground)
        
        p1 = Platform(150, SCREEN_HEIGHT - 180, 120, 30, self.theme)
        self.platforms.add(p1)
        
        p2 = Platform(350, SCREEN_HEIGHT - 280, 120, 30, self.theme)
        self.platforms.add(p2)
        
        p3 = Platform(550, SCREEN_HEIGHT - 180, 120, 30, self.theme)
        self.platforms.add(p3)
        
        p4 = Platform(750, SCREEN_HEIGHT - 280, 120, 30, self.theme)
        self.platforms.add(p4)
        
        enemy_count = int(2 * diff)
        for i in range(enemy_count):
            self.enemies.append({
                "x": 200 + i * 200,
                "y": SCREEN_HEIGHT - 110,
                "type": "basic",
                "speed": 1.5 * diff
            })
        
        self.items.append({"x": 180, "y": SCREEN_HEIGHT - 230, "type": "health"})
        self.items.append({"x": 380, "y": SCREEN_HEIGHT - 330, "type": "coin"})
        self.items.append({"x": 580, "y": SCREEN_HEIGHT - 230, "type": "coin"})
        
        self.goal = pygame.Rect(800, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_2(self, diff):
        ground1 = Platform(0, SCREEN_HEIGHT - 60, 250, 60, self.theme)
        self.platforms.add(ground1)
        
        ground2 = Platform(400, SCREEN_HEIGHT - 60, 250, 60, self.theme)
        self.platforms.add(ground2)
        
        ground3 = Platform(700, SCREEN_HEIGHT - 60, 260, 60, self.theme)
        self.platforms.add(ground3)
        
        p1 = Platform(150, SCREEN_HEIGHT - 180, 100, 30, self.theme)
        self.platforms.add(p1)
        
        p2 = Platform(280, SCREEN_HEIGHT - 300, 100, 30, self.theme)
        self.platforms.add(p2)
        
        p3 = Platform(430, SCREEN_HEIGHT - 220, 100, 30, self.theme)
        self.platforms.add(p3)
        
        p4 = Platform(580, SCREEN_HEIGHT - 350, 100, 30, self.theme)
        self.platforms.add(p4)
        
        enemy_count = int(3 * diff)
        for i in range(enemy_count):
            self.enemies.append({
                "x": 100 + i * 250,
                "y": SCREEN_HEIGHT - 110,
                "type": "basic",
                "speed": 2 * diff
            })
        
        self.items.append({"x": 180, "y": SCREEN_HEIGHT - 230, "type": "health"})
        self.items.append({"x": 310, "y": SCREEN_HEIGHT - 350, "type": "double_score"})
        self.items.append({"x": 460, "y": SCREEN_HEIGHT - 270, "type": "coin"})
        self.items.append({"x": 610, "y": SCREEN_HEIGHT - 400, "type": "coin"})
        
        self.goal = pygame.Rect(850, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_3(self, diff):
        ground = Platform(0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60, self.theme)
        self.platforms.add(ground)
        
        mp1 = MovingPlatform(200, SCREEN_HEIGHT - 200, 100, 30, self.theme, move_x=150, speed=2)
        self.platforms.add(mp1)
        self.moving_platforms.add(mp1)
        
        mp2 = MovingPlatform(500, SCREEN_HEIGHT - 320, 100, 30, self.theme, move_x=100, speed=1.5)
        self.platforms.add(mp2)
        self.moving_platforms.add(mp2)
        
        p1 = Platform(350, SCREEN_HEIGHT - 280, 80, 30, self.theme)
        self.platforms.add(p1)
        
        p2 = Platform(650, SCREEN_HEIGHT - 200, 100, 30, self.theme)
        self.platforms.add(p2)
        
        enemy_count = int(4 * diff)
        for i in range(enemy_count):
            if i % 2 == 0:
                self.enemies.append({
                    "x": 150 + i * 180,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "basic",
                    "speed": 2 * diff
                })
            else:
                self.enemies.append({
                    "x": 150 + i * 180,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "fast",
                    "speed": 3 * diff
                })
        
        self.items.append({"x": 250, "y": SCREEN_HEIGHT - 250, "type": "invincible"})
        self.items.append({"x": 380, "y": SCREEN_HEIGHT - 330, "type": "health"})
        self.items.append({"x": 530, "y": SCREEN_HEIGHT - 370, "type": "coin"})
        self.items.append({"x": 680, "y": SCREEN_HEIGHT - 250, "type": "double_score"})
        
        self.hidden_items.append({"x": 50, "y": SCREEN_HEIGHT - 150, "type": "coin", "hidden": True})
        
        self.goal = pygame.Rect(850, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_4(self, diff):
        ground1 = Platform(0, SCREEN_HEIGHT - 60, 200, 60, self.theme)
        self.platforms.add(ground1)
        
        ground2 = Platform(300, SCREEN_HEIGHT - 60, 150, 60, self.theme)
        self.platforms.add(ground2)
        
        ground3 = Platform(550, SCREEN_HEIGHT - 60, 150, 60, self.theme)
        self.platforms.add(ground3)
        
        ground4 = Platform(800, SCREEN_HEIGHT - 60, 160, 60, self.theme)
        self.platforms.add(ground4)
        
        p1 = Platform(100, SCREEN_HEIGHT - 180, 80, 30, self.theme)
        self.platforms.add(p1)
        
        p2 = Platform(220, SCREEN_HEIGHT - 300, 80, 30, self.theme)
        self.platforms.add(p2)
        
        mp1 = MovingPlatform(350, SCREEN_HEIGHT - 200, 80, 30, self.theme, move_y=100, speed=1.5)
        self.platforms.add(mp1)
        self.moving_platforms.add(mp1)
        
        p3 = Platform(480, SCREEN_HEIGHT - 320, 80, 30, self.theme)
        self.platforms.add(p3)
        
        p4 = Platform(600, SCREEN_HEIGHT - 180, 80, 30, self.theme)
        self.platforms.add(p4)
        
        p5 = Platform(720, SCREEN_HEIGHT - 260, 80, 30, self.theme)
        self.platforms.add(p5)
        
        enemy_count = int(4 * diff)
        for i in range(enemy_count):
            if i == 2:
                self.enemies.append({
                    "x": 350,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "tank",
                    "speed": 1 * diff
                })
            else:
                self.enemies.append({
                    "x": 100 + i * 200,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "basic",
                    "speed": 2 * diff
                })
        
        self.items.append({"x": 130, "y": SCREEN_HEIGHT - 230, "type": "health"})
        self.items.append({"x": 250, "y": SCREEN_HEIGHT - 350, "type": "coin"})
        self.items.append({"x": 380, "y": SCREEN_HEIGHT - 250, "type": "projectile"})
        self.items.append({"x": 510, "y": SCREEN_HEIGHT - 370, "type": "double_score"})
        self.items.append({"x": 630, "y": SCREEN_HEIGHT - 230, "type": "coin"})
        
        self.goal = pygame.Rect(850, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_5(self, diff):
        ground = Platform(0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60, self.theme)
        self.platforms.add(ground)
        
        for i in range(5):
            p = Platform(100 + i * 180, SCREEN_HEIGHT - 150 - i * 60, 100, 30, self.theme)
            self.platforms.add(p)
        
        mp1 = MovingPlatform(500, SCREEN_HEIGHT - 400, 100, 30, self.theme, move_x=200, speed=2.5)
        self.platforms.add(mp1)
        self.moving_platforms.add(mp1)
        
        enemy_count = int(5 * diff)
        for i in range(enemy_count):
            enemy_type = "basic" if i % 3 != 0 else "fast"
            self.enemies.append({
                "x": 150 + i * 150,
                "y": SCREEN_HEIGHT - 110,
                "type": enemy_type,
                "speed": (2 if enemy_type == "basic" else 3.5) * diff
            })
        
        self.items.append({"x": 130, "y": SCREEN_HEIGHT - 200, "type": "health"})
        self.items.append({"x": 310, "y": SCREEN_HEIGHT - 320, "type": "invincible"})
        self.items.append({"x": 550, "y": SCREEN_HEIGHT - 450, "type": "double_score"})
        self.items.append({"x": 730, "y": SCREEN_HEIGHT - 200, "type": "coin"})
        
        self.goal = pygame.Rect(850, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_6(self, diff):
        ground1 = Platform(0, SCREEN_HEIGHT - 60, 150, 60, self.theme)
        self.platforms.add(ground1)
        
        ground2 = Platform(250, SCREEN_HEIGHT - 60, 120, 60, self.theme)
        self.platforms.add(ground2)
        
        ground3 = Platform(450, SCREEN_HEIGHT - 60, 120, 60, self.theme)
        self.platforms.add(ground3)
        
        ground4 = Platform(650, SCREEN_HEIGHT - 60, 120, 60, self.theme)
        self.platforms.add(ground4)
        
        ground5 = Platform(850, SCREEN_HEIGHT - 60, 110, 60, self.theme)
        self.platforms.add(ground5)
        
        p1 = Platform(80, SCREEN_HEIGHT - 180, 80, 30, self.theme)
        self.platforms.add(p1)
        
        mp1 = MovingPlatform(180, SCREEN_HEIGHT - 280, 80, 30, self.theme, move_x=120, speed=2)
        self.platforms.add(mp1)
        self.moving_platforms.add(mp1)
        
        p2 = Platform(350, SCREEN_HEIGHT - 200, 80, 30, self.theme)
        self.platforms.add(p2)
        
        mp2 = MovingPlatform(450, SCREEN_HEIGHT - 320, 80, 30, self.theme, move_y=80, speed=1.5)
        self.platforms.add(mp2)
        self.moving_platforms.add(mp2)
        
        p3 = Platform(550, SCREEN_HEIGHT - 180, 80, 30, self.theme)
        self.platforms.add(p3)
        
        p4 = Platform(700, SCREEN_HEIGHT - 260, 80, 30, self.theme)
        self.platforms.add(p4)
        
        enemy_count = int(6 * diff)
        for i in range(enemy_count):
            if i == 3:
                self.enemies.append({
                    "x": 480,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "tank",
                    "speed": 1 * diff
                })
            else:
                enemy_type = "fast" if i % 2 == 0 else "basic"
                self.enemies.append({
                    "x": 100 + i * 140,
                    "y": SCREEN_HEIGHT - 110,
                    "type": enemy_type,
                    "speed": (2.5 if enemy_type == "fast" else 2) * diff
                })
        
        self.items.append({"x": 110, "y": SCREEN_HEIGHT - 230, "type": "health"})
        self.items.append({"x": 220, "y": SCREEN_HEIGHT - 330, "type": "coin"})
        self.items.append({"x": 380, "y": SCREEN_HEIGHT - 250, "type": "projectile"})
        self.items.append({"x": 480, "y": SCREEN_HEIGHT - 370, "type": "invincible"})
        self.items.append({"x": 580, "y": SCREEN_HEIGHT - 230, "type": "double_score"})
        self.items.append({"x": 730, "y": SCREEN_HEIGHT - 310, "type": "coin"})
        
        self.goal = pygame.Rect(880, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_7(self, diff):
        ground = Platform(0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60, self.theme)
        self.platforms.add(ground)
        
        for i in range(6):
            y_offset = -50 if i % 2 == 0 else 50
            p = Platform(100 + i * 150, SCREEN_HEIGHT - 200 + y_offset, 80, 30, self.theme)
            self.platforms.add(p)
        
        mp1 = MovingPlatform(400, SCREEN_HEIGHT - 350, 100, 30, self.theme, move_x=150, speed=3)
        self.platforms.add(mp1)
        self.moving_platforms.add(mp1)
        
        mp2 = MovingPlatform(600, SCREEN_HEIGHT - 450, 80, 30, self.theme, move_y=100, speed=2)
        self.platforms.add(mp2)
        self.moving_platforms.add(mp2)
        
        enemy_count = int(7 * diff)
        for i in range(enemy_count):
            if i in [2, 5]:
                self.enemies.append({
                    "x": 200 + i * 100,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "tank",
                    "speed": 1 * diff
                })
            else:
                enemy_type = "fast" if i % 3 == 0 else "basic"
                self.enemies.append({
                    "x": 100 + i * 120,
                    "y": SCREEN_HEIGHT - 110,
                    "type": enemy_type,
                    "speed": (3 if enemy_type == "fast" else 2) * diff
                })
        
        self.items.append({"x": 130, "y": SCREEN_HEIGHT - 250, "type": "health"})
        self.items.append({"x": 280, "y": SCREEN_HEIGHT - 150, "type": "coin"})
        self.items.append({"x": 430, "y": SCREEN_HEIGHT - 400, "type": "invincible"})
        self.items.append({"x": 580, "y": SCREEN_HEIGHT - 250, "type": "double_score"})
        self.items.append({"x": 630, "y": SCREEN_HEIGHT - 500, "type": "projectile"})
        self.items.append({"x": 780, "y": SCREEN_HEIGHT - 150, "type": "coin"})
        
        self.goal = pygame.Rect(880, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_8(self, diff):
        ground1 = Platform(0, SCREEN_HEIGHT - 60, 100, 60, self.theme)
        self.platforms.add(ground1)
        
        ground2 = Platform(200, SCREEN_HEIGHT - 60, 100, 60, self.theme)
        self.platforms.add(ground2)
        
        ground3 = Platform(400, SCREEN_HEIGHT - 60, 100, 60, self.theme)
        self.platforms.add(ground3)
        
        ground4 = Platform(600, SCREEN_HEIGHT - 60, 100, 60, self.theme)
        self.platforms.add(ground4)
        
        ground5 = Platform(800, SCREEN_HEIGHT - 60, 160, 60, self.theme)
        self.platforms.add(ground5)
        
        p1 = Platform(50, SCREEN_HEIGHT - 180, 70, 30, self.theme)
        self.platforms.add(p1)
        
        mp1 = MovingPlatform(150, SCREEN_HEIGHT - 280, 70, 30, self.theme, move_x=80, speed=2.5)
        self.platforms.add(mp1)
        self.moving_platforms.add(mp1)
        
        p2 = Platform(280, SCREEN_HEIGHT - 200, 70, 30, self.theme)
        self.platforms.add(p2)
        
        mp2 = MovingPlatform(380, SCREEN_HEIGHT - 320, 70, 30, self.theme, move_y=100, speed=2)
        self.platforms.add(mp2)
        self.moving_platforms.add(mp2)
        
        p3 = Platform(480, SCREEN_HEIGHT - 220, 70, 30, self.theme)
        self.platforms.add(p3)
        
        mp3 = MovingPlatform(580, SCREEN_HEIGHT - 350, 70, 30, self.theme, move_x=100, speed=3)
        self.platforms.add(mp3)
        self.moving_platforms.add(mp3)
        
        p4 = Platform(700, SCREEN_HEIGHT - 180, 70, 30, self.theme)
        self.platforms.add(p4)
        
        p5 = Platform(780, SCREEN_HEIGHT - 280, 70, 30, self.theme)
        self.platforms.add(p5)
        
        enemy_count = int(8 * diff)
        for i in range(enemy_count):
            if i in [3, 6]:
                self.enemies.append({
                    "x": 230 + i * 80,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "tank",
                    "speed": 1.2 * diff
                })
            else:
                enemy_type = "fast"
                self.enemies.append({
                    "x": 100 + i * 100,
                    "y": SCREEN_HEIGHT - 110,
                    "type": enemy_type,
                    "speed": 3.5 * diff
                })
        
        self.items.append({"x": 80, "y": SCREEN_HEIGHT - 230, "type": "health"})
        self.items.append({"x": 180, "y": SCREEN_HEIGHT - 330, "type": "coin"})
        self.items.append({"x": 310, "y": SCREEN_HEIGHT - 250, "type": "invincible"})
        self.items.append({"x": 410, "y": SCREEN_HEIGHT - 370, "type": "projectile"})
        self.items.append({"x": 510, "y": SCREEN_HEIGHT - 270, "type": "double_score"})
        self.items.append({"x": 610, "y": SCREEN_HEIGHT - 400, "type": "coin"})
        self.items.append({"x": 730, "y": SCREEN_HEIGHT - 230, "type": "health"})
        self.items.append({"x": 810, "y": SCREEN_HEIGHT - 330, "type": "invincible"})
        
        self.goal = pygame.Rect(880, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_9(self, diff):
        ground = Platform(0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60, self.theme)
        self.platforms.add(ground)
        
        for i in range(7):
            height_offset = -80 + (i % 3) * 60
            p = Platform(80 + i * 130, SCREEN_HEIGHT - 180 + height_offset, 70, 30, self.theme)
            self.platforms.add(p)
        
        mp1 = MovingPlatform(300, SCREEN_HEIGHT - 380, 80, 30, self.theme, move_x=150, speed=3)
        self.platforms.add(mp1)
        self.moving_platforms.add(mp1)
        
        mp2 = MovingPlatform(550, SCREEN_HEIGHT - 450, 80, 30, self.theme, move_y=120, speed=2.5)
        self.platforms.add(mp2)
        self.moving_platforms.add(mp2)
        
        mp3 = MovingPlatform(750, SCREEN_HEIGHT - 350, 80, 30, self.theme, move_x=100, speed=3.5)
        self.platforms.add(mp3)
        self.moving_platforms.add(mp3)
        
        enemy_count = int(9 * diff)
        for i in range(enemy_count):
            if i in [2, 5, 7]:
                self.enemies.append({
                    "x": 150 + i * 90,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "tank",
                    "speed": 1.5 * diff
                })
            else:
                enemy_type = "fast" if i % 2 == 0 else "basic"
                self.enemies.append({
                    "x": 100 + i * 95,
                    "y": SCREEN_HEIGHT - 110,
                    "type": enemy_type,
                    "speed": (3.5 if enemy_type == "fast" else 2.5) * diff
                })
        
        for i in range(8):
            item_type = "health" if i in [0, 4] else "coin" if i in [2, 6] else "invincible" if i == 1 else "projectile" if i == 3 else "double_score"
            self.items.append({
                "x": 100 + i * 110,
                "y": SCREEN_HEIGHT - 280 - (i % 3) * 80,
                "type": item_type
            })
        
        self.goal = pygame.Rect(880, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_level_10(self, diff):
        ground1 = Platform(0, SCREEN_HEIGHT - 60, 80, 60, self.theme)
        self.platforms.add(ground1)
        
        ground2 = Platform(180, SCREEN_HEIGHT - 60, 80, 60, self.theme)
        self.platforms.add(ground2)
        
        ground3 = Platform(360, SCREEN_HEIGHT - 60, 80, 60, self.theme)
        self.platforms.add(ground3)
        
        ground4 = Platform(540, SCREEN_HEIGHT - 60, 80, 60, self.theme)
        self.platforms.add(ground4)
        
        ground5 = Platform(720, SCREEN_HEIGHT - 60, 80, 60, self.theme)
        self.platforms.add(ground5)
        
        ground6 = Platform(880, SCREEN_HEIGHT - 60, 80, 60, self.theme)
        self.platforms.add(ground6)
        
        for i in range(8):
            y_base = SCREEN_HEIGHT - 200
            height_offset = -60 + (i % 4) * 40
            p = Platform(50 + i * 115, y_base + height_offset, 60, 30, self.theme)
            self.platforms.add(p)
        
        for i in range(4):
            if i % 2 == 0:
                mp = MovingPlatform(150 + i * 200, SCREEN_HEIGHT - 400 - i * 30, 70, 30, 
                                   self.theme, move_x=100, speed=3 + i * 0.5)
            else:
                mp = MovingPlatform(150 + i * 200, SCREEN_HEIGHT - 450 - i * 30, 70, 30,
                                   self.theme, move_y=80, speed=2.5 + i * 0.3)
            self.platforms.add(mp)
            self.moving_platforms.add(mp)
        
        enemy_count = int(12 * diff)
        for i in range(enemy_count):
            if i in [3, 6, 9, 11]:
                self.enemies.append({
                    "x": 100 + i * 75,
                    "y": SCREEN_HEIGHT - 110,
                    "type": "tank",
                    "speed": 1.8 * diff
                })
            else:
                enemy_type = "fast"
                self.enemies.append({
                    "x": 80 + i * 75,
                    "y": SCREEN_HEIGHT - 110,
                    "type": enemy_type,
                    "speed": 4 * diff
                })
        
        for i in range(10):
            item_type = "health" if i in [0, 5, 9] else "invincible" if i in [2, 7] else "projectile" if i in [4, 8] else "double_score"
            self.items.append({
                "x": 80 + i * 90,
                "y": SCREEN_HEIGHT - 300 - (i % 4) * 50,
                "type": item_type
            })
        
        self.goal = pygame.Rect(890, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_hidden_level_1(self, diff):
        ground = Platform(0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60, self.theme)
        self.platforms.add(ground)
        
        for i in range(10):
            p = Platform(50 + i * 90, SCREEN_HEIGHT - 150 - i * 40, 70, 30, self.theme)
            self.platforms.add(p)
        
        mp1 = MovingPlatform(400, SCREEN_HEIGHT - 500, 100, 30, self.theme, move_x=200, speed=4)
        self.platforms.add(mp1)
        self.moving_platforms.add(mp1)
        
        for i in range(6):
            self.items.append({
                "x": 100 + i * 140,
                "y": SCREEN_HEIGHT - 200 - i * 50,
                "type": "coin"
            })
        
        self.items.append({"x": 450, "y": SCREEN_HEIGHT - 550, "type": "invincible"})
        self.items.append({"x": 500, "y": SCREEN_HEIGHT - 550, "type": "double_score"})
        self.items.append({"x": 550, "y": SCREEN_HEIGHT - 550, "type": "health"})
        
        self.hidden_easter_egg = {"x": 800, "y": SCREEN_HEIGHT - 150, "type": "easter_egg"}
        
        self.goal = pygame.Rect(880, SCREEN_HEIGHT - 120, 60, 60)
    
    def _create_hidden_level_2(self, diff):
        ground = Platform(0, SCREEN_HEIGHT - 60, SCREEN_WIDTH, 60, self.theme)
        self.platforms.add(ground)
        
        for i in range(5):
            mp = MovingPlatform(100 + i * 170, SCREEN_HEIGHT - 180 - i * 70, 80, 30,
                               self.theme, move_x=80, speed=3 + i * 0.5)
            self.platforms.add(mp)
            self.moving_platforms.add(mp)
        
        for i in range(10):
            item_type = "invincible" if i % 3 == 0 else "health" if i % 3 == 1 else "double_score"
            self.items.append({
                "x": 100 + i * 85,
                "y": SCREEN_HEIGHT - 250 - (i % 5) * 40,
                "type": item_type
            })
        
        self.hidden_easter_egg = {"x": 850, "y": SCREEN_HEIGHT - 150, "type": "easter_egg"}
        
        self.goal = pygame.Rect(880, SCREEN_HEIGHT - 120, 60, 60)
    
    def update(self):
        self.moving_platforms.update()
    
    def render(self, screen):
        self.platforms.draw(screen)
        
        goal_surface = pygame.Surface((60, 60), pygame.SRCALPHA)
        pygame.draw.rect(goal_surface, GOLD, (0, 0, 60, 60))
        pygame.draw.rect(goal_surface, YELLOW, (10, 10, 40, 40))
        screen.blit(goal_surface, self.goal.topleft)
        
        flag_image = pygame.Surface((35, 45), pygame.SRCALPHA)
        pygame.draw.rect(flag_image, BROWN, (0, 0, 5, 45))
        pygame.draw.polygon(flag_image, RED, [(5, 0), (35, 12), (5, 24)])
        screen.blit(flag_image, (self.goal.x + 15, self.goal.y - 40))
        
        if self.hidden_easter_egg and not self.easter_egg_found:
            egg_surface = pygame.Surface((40, 40), pygame.SRCALPHA)
            pygame.draw.ellipse(egg_surface, GOLD, (0, 0, 40, 40))
            pygame.draw.ellipse(egg_surface, WHITE, (5, 5, 30, 30))
            pygame.draw.ellipse(egg_surface, GOLD, (10, 10, 20, 20))
            screen.blit(egg_surface, (self.hidden_easter_egg["x"], self.hidden_easter_egg["y"]))
