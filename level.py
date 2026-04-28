import pygame
from settings import *


class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color=PLATFORM_COLOR):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self._draw_platform_details(width, height)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
    
    def _draw_platform_details(self, width, height):
        pygame.draw.rect(self.image, DARK_GREEN, (0, 0, width, 8))
        for x in range(0, width, 16):
            pygame.draw.rect(self.image, GRAY, (x + 4, 12, 8, 4))


class Level:
    def __init__(self, level_num):
        self.level_num = level_num
        self.platforms = pygame.sprite.Group()
        self.enemies = []
        self.items = []
        self.goal = pygame.Rect(0, 0, 50, 50)
        self._create_level()
    
    def _create_level(self):
        if self.level_num == 1:
            self._create_level_1()
        elif self.level_num == 2:
            self._create_level_2()
        elif self.level_num == 3:
            self._create_level_3()
        else:
            self._create_level_1()
    
    def _create_level_1(self):
        ground = Platform(0, SCREEN_HEIGHT - 50, SCREEN_WIDTH, 50)
        self.platforms.add(ground)
        
        platform1 = Platform(200, SCREEN_HEIGHT - 150, 150, 30)
        self.platforms.add(platform1)
        
        platform2 = Platform(450, SCREEN_HEIGHT - 250, 150, 30)
        self.platforms.add(platform2)
        
        platform3 = Platform(650, SCREEN_HEIGHT - 150, 150, 30)
        self.platforms.add(platform3)
        
        self.enemies.append({"x": 300, "y": SCREEN_HEIGHT - 100, "type": "basic"})
        
        self.items.append({"x": 250, "y": SCREEN_HEIGHT - 200, "type": "health"})
        self.items.append({"x": 500, "y": SCREEN_HEIGHT - 300, "type": "health"})
        
        self.goal = pygame.Rect(700, SCREEN_HEIGHT - 100, 50, 50)
    
    def _create_level_2(self):
        ground1 = Platform(0, SCREEN_HEIGHT - 50, 300, 50)
        self.platforms.add(ground1)
        
        ground2 = Platform(500, SCREEN_HEIGHT - 50, 300, 50)
        self.platforms.add(ground2)
        
        platform1 = Platform(150, SCREEN_HEIGHT - 150, 100, 30)
        self.platforms.add(platform1)
        
        platform2 = Platform(300, SCREEN_HEIGHT - 250, 100, 30)
        self.platforms.add(platform2)
        
        platform3 = Platform(450, SCREEN_HEIGHT - 200, 100, 30)
        self.platforms.add(platform3)
        
        platform4 = Platform(600, SCREEN_HEIGHT - 300, 100, 30)
        self.platforms.add(platform4)
        
        self.enemies.append({"x": 200, "y": SCREEN_HEIGHT - 100, "type": "basic"})
        self.enemies.append({"x": 600, "y": SCREEN_HEIGHT - 100, "type": "basic"})
        
        self.items.append({"x": 350, "y": SCREEN_HEIGHT - 300, "type": "health"})
        self.items.append({"x": 500, "y": SCREEN_HEIGHT - 250, "type": "health"})
        
        self.goal = pygame.Rect(650, SCREEN_HEIGHT - 100, 50, 50)
    
    def _create_level_3(self):
        ground1 = Platform(0, SCREEN_HEIGHT - 50, 200, 50)
        self.platforms.add(ground1)
        
        ground2 = Platform(350, SCREEN_HEIGHT - 50, 100, 50)
        self.platforms.add(ground2)
        
        ground3 = Platform(600, SCREEN_HEIGHT - 50, 200, 50)
        self.platforms.add(ground3)
        
        platform1 = Platform(100, SCREEN_HEIGHT - 150, 80, 30)
        self.platforms.add(platform1)
        
        platform2 = Platform(250, SCREEN_HEIGHT - 250, 80, 30)
        self.platforms.add(platform2)
        
        platform3 = Platform(350, SCREEN_HEIGHT - 350, 80, 30)
        self.platforms.add(platform3)
        
        platform4 = Platform(450, SCREEN_HEIGHT - 250, 80, 30)
        self.platforms.add(platform4)
        
        platform5 = Platform(550, SCREEN_HEIGHT - 150, 80, 30)
        self.platforms.add(platform5)
        
        platform6 = Platform(200, SCREEN_HEIGHT - 400, 80, 30)
        self.platforms.add(platform6)
        
        self.enemies.append({"x": 100, "y": SCREEN_HEIGHT - 100, "type": "basic"})
        self.enemies.append({"x": 400, "y": SCREEN_HEIGHT - 100, "type": "basic"})
        self.enemies.append({"x": 280, "y": SCREEN_HEIGHT - 300, "type": "basic"})
        
        self.items.append({"x": 300, "y": SCREEN_HEIGHT - 300, "type": "health"})
        self.items.append({"x": 400, "y": SCREEN_HEIGHT - 400, "type": "health"})
        self.items.append({"x": 230, "y": SCREEN_HEIGHT - 450, "type": "health"})
        
        self.goal = pygame.Rect(700, SCREEN_HEIGHT - 100, 50, 50)
    
    def draw(self, screen):
        self.platforms.draw(screen)
        
        goal_surface = pygame.Surface((50, 50), pygame.SRCALPHA)
        pygame.draw.rect(goal_surface, YELLOW, (0, 0, 50, 50))
        pygame.draw.rect(goal_surface, ORANGE, (10, 10, 30, 30))
        screen.blit(goal_surface, self.goal.topleft)
        
        flag_image = pygame.Surface((30, 40), pygame.SRCALPHA)
        pygame.draw.rect(flag_image, BROWN, (0, 0, 5, 40))
        pygame.draw.polygon(flag_image, RED, [(5, 0), (30, 10), (5, 20)])
        screen.blit(flag_image, (self.goal.x + 10, self.goal.y - 35))
