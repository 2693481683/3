import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *


class Item(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type="health", hidden=False):
        super().__init__()
        
        self.type = item_type
        self.hidden = hidden
        self.discovered = False
        
        self.width = 32
        self.height = 32
        
        self.image = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        self._draw_item()
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        
        self.float_offset = 0
        self.float_direction = 1
        self.float_speed = 0.5
        self.float_max = 8
        
        self.rotation_angle = 0
        self.pulse_timer = 0
        self.pulse_phase = 0
    
    def _draw_item(self):
        self.image.fill((0, 0, 0, 0))
        
        if self.type == "health":
            self._draw_health_pack()
        elif self.type == "coin":
            self._draw_coin()
        elif self.type == "double_score":
            self._draw_double_score()
        elif self.type == "invincible":
            self._draw_invincible()
        elif self.type == "projectile":
            self._draw_projectile()
        elif self.type == "easter_egg":
            self._draw_easter_egg()
        else:
            self._draw_health_pack()
    
    def _draw_health_pack(self):
        pygame.draw.rect(self.image, RED, (8, 0, 16, 28))
        pygame.draw.rect(self.image, RED, (0, 8, 32, 14))
        pygame.draw.rect(self.image, PINK, (10, 2, 12, 10))
        pygame.draw.rect(self.image, PINK, (2, 10, 10, 10))
        
        pygame.draw.rect(self.image, WHITE, (8, 0, 16, 28), 2)
        pygame.draw.rect(self.image, WHITE, (0, 8, 32, 14), 2)
    
    def _draw_coin(self):
        pygame.draw.circle(self.image, GOLD, (16, 16), 14)
        pygame.draw.circle(self.image, YELLOW, (16, 16), 10)
        pygame.draw.circle(self.image, GOLD, (16, 16), 8)
        
        font = pygame.font.Font(None, 20)
        text_surface = font.render("$", True, WHITE)
        text_rect = text_surface.get_rect(center=(16, 16))
        self.image.blit(text_surface, text_rect)
    
    def _draw_double_score(self):
        pygame.draw.rect(self.image, PURPLE, (4, 4, 24, 24))
        pygame.draw.rect(self.image, PINK, (6, 6, 20, 20))
        
        font = pygame.font.Font(None, 20)
        text_surface = font.render("2x", True, WHITE)
        text_rect = text_surface.get_rect(center=(16, 16))
        self.image.blit(text_surface, text_rect)
    
    def _draw_invincible(self):
        pygame.draw.polygon(self.image, CYAN, [(16, 2), (4, 10), (4, 24), (16, 30), (28, 24), (28, 10)])
        pygame.draw.polygon(self.image, LIGHT_BLUE, [(16, 6), (8, 12), (8, 22), (16, 26), (24, 22), (24, 12)])
        
        font = pygame.font.Font(None, 16)
        text_surface = font.render("★", True, WHITE)
        text_rect = text_surface.get_rect(center=(16, 16))
        self.image.blit(text_surface, text_rect)
    
    def _draw_projectile(self):
        pygame.draw.rect(self.image, BROWN, (6, 12, 20, 8))
        pygame.draw.polygon(self.image, GRAY, [(26, 12), (32, 16), (26, 20)])
        
        pygame.draw.rect(self.image, RED, (4, 10, 4, 12))
        pygame.draw.rect(self.image, WHITE, (5, 12, 2, 8))
    
    def _draw_easter_egg(self):
        pygame.draw.ellipse(self.image, GOLD, (2, 2, 28, 28))
        pygame.draw.ellipse(self.image, WHITE, (6, 6, 20, 20))
        pygame.draw.ellipse(self.image, GOLD, (10, 10, 12, 12))
        
        pygame.draw.arc(self.image, PINK, (6, 6, 20, 20), 0, 3.14, 2)
        pygame.draw.arc(self.image, CYAN, (8, 8, 16, 16), 3.14, 6.28, 2)
    
    def update(self, dt):
        self.float_offset += self.float_direction * self.float_speed
        if abs(self.float_offset) >= self.float_max:
            self.float_direction *= -1
        
        self.rect.y += int(self.float_offset)
        
        self.pulse_timer += dt
        if self.pulse_timer >= 100:
            self.pulse_timer = 0
            self.pulse_phase = (self.pulse_phase + 1) % 4
    
    def render(self, screen):
        if self.hidden and not self.discovered:
            return
        
        screen.blit(self.image, self.rect.topleft)
        
        if self.type == "coin" and self.pulse_phase % 2 == 0:
            glow_surface = pygame.Surface((self.width + 8, self.height + 8), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (*YELLOW, 50), (self.width // 2 + 4, self.height // 2 + 4), self.width // 2 + 4)
            screen.blit(glow_surface, (self.rect.x - 4, self.rect.y - 4))
    
    def get_effect(self):
        effects = {
            "health": {"type": "heal", "value": 30, "duration": 0},
            "coin": {"type": "score", "value": 50, "duration": 0},
            "double_score": {"type": "double_score", "value": 2, "duration": 10000},
            "invincible": {"type": "invincible", "value": 1, "duration": 5000},
            "projectile": {"type": "projectile", "value": 3, "duration": 0},
            "easter_egg": {"type": "easter_egg", "value": 1000, "duration": 0}
        }
        return effects.get(self.type, {"type": "none", "value": 0, "duration": 0})
