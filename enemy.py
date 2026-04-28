import pygame
from pygame.math import Vector2
from settings import *


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, width=50, height=50, enemy_type="basic"):
        super().__init__()
        self.type = enemy_type
        self.width = width
        self.height = height
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        self._draw_enemy()
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.velocity = Vector2(1, 0)
        self.direction = 1
        self.speed = 2
    
    def _draw_enemy(self):
        self.image.fill((0, 0, 0, 0))
        
        pygame.draw.rect(self.image, RED, (0, 10, self.width, self.height - 10))
        
        pygame.draw.rect(self.image, WHITE, (5, 15, 10, 10))
        pygame.draw.rect(self.image, WHITE, (self.width - 15, 15, 10, 10))
        pygame.draw.rect(self.image, BLACK, (8, 18, 5, 5))
        pygame.draw.rect(self.image, BLACK, (self.width - 12, 18, 5, 5))
        
        pygame.draw.rect(self.image, GRAY, (0, 0, 10, 10))
        pygame.draw.rect(self.image, GRAY, (self.width - 10, 0, 10, 10))
        
        pygame.draw.rect(self.image, BLACK, (10, 30, self.width - 20, 5))
        for x in range(15, self.width - 15, 8):
            pygame.draw.rect(self.image, WHITE, (x, 30, 5, 5))
    
    def update(self):
        self.velocity.x = self.direction * self.speed
        self.rect.x += self.velocity.x
        
        if self.rect.left < 0:
            self.rect.left = 0
            self.direction = 1
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.direction = -1
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
