import pygame
from settings import *


class Item(pygame.sprite.Sprite):
    def __init__(self, x, y, item_type="health"):
        super().__init__()
        self.type = item_type
        self.image = pygame.Surface((30, 30), pygame.SRCALPHA)
        self._draw_item()
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.float_offset = 0
        self.float_direction = 1
    
    def _draw_item(self):
        self.image.fill((0, 0, 0, 0))
        
        if self.type == "health":
            pygame.draw.rect(self.image, RED, (8, 0, 14, 22))
            pygame.draw.rect(self.image, RED, (0, 8, 30, 14))
            pygame.draw.rect(self.image, PINK, (10, 2, 10, 8))
            pygame.draw.rect(self.image, PINK, (2, 10, 8, 10))
    
    def update(self):
        self.float_offset += self.float_direction * 0.5
        if abs(self.float_offset) > 5:
            self.float_direction *= -1
        
        self.rect.y += int(self.float_offset)
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
