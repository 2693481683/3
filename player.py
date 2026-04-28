import pygame
from pygame.math import Vector2
from settings import *


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((40, 50), pygame.SRCALPHA)
        self._draw_player()
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.velocity = Vector2(0, 0)
        self.health = 100
        self.on_ground = False
        self.facing_right = True
    
    def _draw_player(self):
        self.image.fill((0, 0, 0, 0))
        
        pygame.draw.rect(self.image, BLUE, (8, 20, 24, 30))
        
        pygame.draw.rect(self.image, (255, 220, 180), (8, 0, 24, 24))
        
        pygame.draw.rect(self.image, BLACK, (12, 8, 4, 4))
        pygame.draw.rect(self.image, BLACK, (24, 8, 4, 4))
        
        pygame.draw.rect(self.image, DARK_GREEN, (8, 0, 24, 8))
        
        pygame.draw.rect(self.image, GRAY, (8, 40, 8, 10))
        pygame.draw.rect(self.image, GRAY, (24, 40, 8, 10))
    
    def update(self, keys, platforms):
        self.velocity.x = 0
        if keys[pygame.K_LEFT]:
            self.velocity.x = -PLAYER_SPEED
            self.facing_right = False
        if keys[pygame.K_RIGHT]:
            self.velocity.x = PLAYER_SPEED
            self.facing_right = True
        
        if keys[pygame.K_UP] and self.on_ground:
            self.velocity.y = JUMP_FORCE
            self.on_ground = False
        
        self.velocity.y += GRAVITY
        
        self.rect.x += self.velocity.x
        self.check_horizontal_collision(platforms)
        
        self.rect.y += self.velocity.y
        self.check_vertical_collision(platforms)
        
        self.check_boundaries()
    
    def check_horizontal_collision(self, platforms):
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.velocity.x > 0:
                self.rect.right = platform.rect.left
            elif self.velocity.x < 0:
                self.rect.left = platform.rect.right
    
    def check_vertical_collision(self, platforms):
        self.on_ground = False
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for platform in hits:
            if self.velocity.y > 0:
                self.rect.bottom = platform.rect.top
                self.velocity.y = 0
                self.on_ground = True
            elif self.velocity.y < 0:
                self.rect.top = platform.rect.bottom
                self.velocity.y = 0
    
    def check_boundaries(self):
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.health = 0
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
