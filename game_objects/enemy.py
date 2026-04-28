import pygame
from pygame.math import Vector2
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, enemy_type="basic", difficulty="normal"):
        super().__init__()
        
        self.type = enemy_type
        self.difficulty = difficulty
        
        if enemy_type == "basic":
            self.width = 50
            self.height = 50
            self.base_speed = 2
            self.health = 30
            self.damage = 20
            self.color = RED
        elif enemy_type == "fast":
            self.width = 40
            self.height = 45
            self.base_speed = 4
            self.health = 20
            self.damage = 15
            self.color = ORANGE
        elif enemy_type == "tank":
            self.width = 60
            self.height = 60
            self.base_speed = 1
            self.health = 80
            self.damage = 35
            self.color = DARK_BLUE
        else:
            self.width = 50
            self.height = 50
            self.base_speed = 2
            self.health = 30
            self.damage = 20
            self.color = RED
        
        diff_settings = DIFFICULTY_SETTINGS[difficulty]
        self.speed = self.base_speed * diff_settings["enemy_speed"]
        self.damage = int(self.damage * (diff_settings["enemy_damage"] / 20))
        self.max_health = self.health
        
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self._draw_enemy()
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        
        self.velocity = Vector2(self.speed, 0)
        self.direction = 1
        
        self.is_hurt = False
        self.hurt_timer = 0
        
        self.patrol_left = x - 100
        self.patrol_right = x + 100
        
        self.animation_frame = 0
        self.animation_timer = 0
    
    def _draw_enemy(self):
        self.image.fill((0, 0, 0, 0))
        
        if self.type == "basic":
            self._draw_basic_enemy()
        elif self.type == "fast":
            self._draw_fast_enemy()
        elif self.type == "tank":
            self._draw_tank_enemy()
        else:
            self._draw_basic_enemy()
    
    def _draw_basic_enemy(self):
        pygame.draw.rect(self.image, self.color, (0, 10, self.width, self.height - 10))
        
        pygame.draw.rect(self.image, WHITE, (5, 15, 12, 12))
        pygame.draw.rect(self.image, WHITE, (self.width - 17, 15, 12, 12))
        pygame.draw.rect(self.image, BLACK, (8, 18, 6, 6))
        pygame.draw.rect(self.image, BLACK, (self.width - 14, 18, 6, 6))
        
        pygame.draw.rect(self.image, GRAY, (0, 0, 12, 12))
        pygame.draw.rect(self.image, GRAY, (self.width - 12, 0, 12, 12))
        
        pygame.draw.rect(self.image, BLACK, (10, 32, self.width - 20, 6))
        for x in range(15, self.width - 15, 10):
            pygame.draw.rect(self.image, WHITE, (x, 32, 6, 6))
    
    def _draw_fast_enemy(self):
        pygame.draw.rect(self.image, self.color, (5, 8, 30, 32))
        
        pygame.draw.rect(self.image, WHITE, (8, 12, 8, 8))
        pygame.draw.rect(self.image, WHITE, (24, 12, 8, 8))
        pygame.draw.rect(self.image, BLACK, (10, 14, 4, 4))
        pygame.draw.rect(self.image, BLACK, (26, 14, 4, 4))
        
        pygame.draw.rect(self.image, self.color, (0, 0, 8, 12))
        pygame.draw.rect(self.image, self.color, (32, 0, 8, 12))
        
        pygame.draw.polygon(self.image, self.color, [(5, 40), (35, 40), (40, 45), (0, 45)])
    
    def _draw_tank_enemy(self):
        pygame.draw.rect(self.image, self.color, (0, 15, 60, 40))
        
        pygame.draw.rect(self.image, GRAY, (5, 20, 50, 30))
        
        pygame.draw.rect(self.image, RED, (10, 25, 15, 10))
        pygame.draw.rect(self.image, RED, (35, 25, 15, 10))
        
        pygame.draw.rect(self.image, self.color, (10, 0, 40, 18))
        pygame.draw.rect(self.image, GRAY, (15, 5, 30, 10))
        
        pygame.draw.rect(self.image, GRAY, (5, 55, 15, 5))
        pygame.draw.rect(self.image, GRAY, (40, 55, 15, 5))
    
    def update(self):
        if self.is_hurt:
            self.hurt_timer -= 16
            if self.hurt_timer <= 0:
                self.is_hurt = False
        
        self.rect.x += self.velocity.x
        
        if self.rect.x <= self.patrol_left:
            self.rect.x = self.patrol_left
            self.direction = 1
            self.velocity.x = self.speed
        elif self.rect.x >= self.patrol_right:
            self.rect.x = self.patrol_right
            self.direction = -1
            self.velocity.x = -self.speed
        
        self.velocity.y += GRAVITY
        self.rect.y += self.velocity.y
        
        if self.rect.y > SCREEN_HEIGHT - 50 - self.height:
            self.rect.y = SCREEN_HEIGHT - 50 - self.height
            self.velocity.y = 0
        
        self.animation_timer += 16
        if self.animation_timer >= 200:
            self.animation_timer = 0
            self.animation_frame = (self.animation_frame + 1) % 4
    
    def take_damage(self, amount):
        self.health -= amount
        self.is_hurt = True
        self.hurt_timer = 200
        
        if self.health <= 0:
            self.kill()
            return True
        return False
    
    def render(self, screen):
        if self.is_hurt and (pygame.time.get_ticks() // 50) % 2 == 0:
            temp_surface = self.image.copy()
            temp_surface.fill((*WHITE, 128), special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(temp_surface, self.rect.topleft)
        else:
            screen.blit(self.image, self.rect.topleft)
        
        if self.health < self.max_health:
            bar_width = self.width
            bar_height = 6
            bar_x = self.rect.x
            bar_y = self.rect.y - 10
            
            pygame.draw.rect(screen, RED, (bar_x, bar_y, bar_width, bar_height))
            health_percent = self.health / self.max_health
            pygame.draw.rect(screen, GREEN, (bar_x, bar_y, int(bar_width * health_percent), bar_height))
            pygame.draw.rect(screen, WHITE, (bar_x, bar_y, bar_width, bar_height), 1)
