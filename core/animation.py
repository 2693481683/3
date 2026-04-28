import pygame
from typing import List, Dict
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *


class Animation:
    def __init__(self, frames: List[pygame.Surface], frame_duration: int = 100, 
                 loop: bool = True, reverse: bool = False):
        self.frames = frames
        self.frame_duration = frame_duration
        self.loop = loop
        self.reverse = reverse
        self.current_frame = 0
        self.current_time = 0
        self.playing = True
        self.direction = 1 if not reverse else -1
        
    def update(self, dt: int) -> pygame.Surface:
        if not self.playing:
            return self.frames[self.current_frame]
        
        self.current_time += dt
        
        if self.current_time >= self.frame_duration:
            self.current_time = 0
            self.current_frame += self.direction
            
            if self.current_frame >= len(self.frames):
                if self.loop:
                    self.current_frame = 0 if not self.reverse else len(self.frames) - 1
                else:
                    self.current_frame = len(self.frames) - 1
                    self.playing = False
            elif self.current_frame < 0:
                if self.loop:
                    self.current_frame = len(self.frames) - 1
                else:
                    self.current_frame = 0
                    self.playing = False
        
        return self.frames[self.current_frame]
    
    def reset(self):
        self.current_frame = 0
        self.current_time = 0
        self.playing = True
        self.direction = 1 if not self.reverse else -1
    
    def pause(self):
        self.playing = False
    
    def resume(self):
        self.playing = True


class PixelArtGenerator:
    @staticmethod
    def create_character_frames(character_type: str, size: tuple = (48, 64)) -> Dict[str, Animation]:
        width, height = size
        animations = {}
        
        if character_type == "knight":
            animations["idle"] = Animation(PixelArtGenerator._create_knight_idle_frames(width, height), 200)
            animations["walk"] = Animation(PixelArtGenerator._create_knight_walk_frames(width, height), 150)
            animations["jump"] = Animation(PixelArtGenerator._create_knight_jump_frames(width, height), 100, loop=False)
            animations["attack"] = Animation(PixelArtGenerator._create_knight_attack_frames(width, height), 100, loop=False)
            animations["hurt"] = Animation(PixelArtGenerator._create_knight_hurt_frames(width, height), 150, loop=False)
        
        elif character_type == "archer":
            animations["idle"] = Animation(PixelArtGenerator._create_archer_idle_frames(width, height), 200)
            animations["walk"] = Animation(PixelArtGenerator._create_archer_walk_frames(width, height), 150)
            animations["jump"] = Animation(PixelArtGenerator._create_archer_jump_frames(width, height), 100, loop=False)
            animations["attack"] = Animation(PixelArtGenerator._create_archer_attack_frames(width, height), 100, loop=False)
            animations["hurt"] = Animation(PixelArtGenerator._create_archer_hurt_frames(width, height), 150, loop=False)
        
        elif character_type == "mage":
            animations["idle"] = Animation(PixelArtGenerator._create_mage_idle_frames(width, height), 200)
            animations["walk"] = Animation(PixelArtGenerator._create_mage_walk_frames(width, height), 150)
            animations["jump"] = Animation(PixelArtGenerator._create_mage_jump_frames(width, height), 100, loop=False)
            animations["attack"] = Animation(PixelArtGenerator._create_mage_attack_frames(width, height), 100, loop=False)
            animations["hurt"] = Animation(PixelArtGenerator._create_mage_hurt_frames(width, height), 150, loop=False)
        
        elif character_type == "ninja":
            animations["idle"] = Animation(PixelArtGenerator._create_ninja_idle_frames(width, height), 200)
            animations["walk"] = Animation(PixelArtGenerator._create_ninja_walk_frames(width, height), 120)
            animations["jump"] = Animation(PixelArtGenerator._create_ninja_jump_frames(width, height), 100, loop=False)
            animations["attack"] = Animation(PixelArtGenerator._create_ninja_attack_frames(width, height), 80, loop=False)
            animations["hurt"] = Animation(PixelArtGenerator._create_ninja_hurt_frames(width, height), 150, loop=False)
        
        return animations
    
    @staticmethod
    def _create_knight_idle_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, BLUE, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, DARK_GREEN, (14, 4, 20, 8))
            pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
            pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            if i % 2 == 0:
                pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
                pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            else:
                pygame.draw.rect(surface, BLACK, (18, 14, 3, 4))
                pygame.draw.rect(surface, BLACK, (27, 14, 3, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_knight_walk_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, BLUE, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, DARK_GREEN, (14, 4, 20, 8))
            
            if i == 0:
                pygame.draw.rect(surface, GRAY, (10, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (30, 52, 8, 12))
            elif i == 1:
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            elif i == 2:
                pygame.draw.rect(surface, GRAY, (18, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (22, 52, 8, 12))
            else:
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_knight_jump_frames(width, height):
        frames = []
        for i in range(3):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            if i == 0:
                pygame.draw.rect(surface, BLUE, (14, 20, 20, 28))
                pygame.draw.rect(surface, GRAY, (10, 48, 8, 10))
                pygame.draw.rect(surface, GRAY, (30, 48, 8, 10))
            elif i == 1:
                pygame.draw.rect(surface, BLUE, (14, 16, 20, 24))
                pygame.draw.rect(surface, GRAY, (8, 40, 8, 12))
                pygame.draw.rect(surface, GRAY, (32, 40, 8, 12))
            else:
                pygame.draw.rect(surface, BLUE, (14, 24, 20, 24))
                pygame.draw.rect(surface, GRAY, (14, 48, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 48, 8, 12))
            
            pygame.draw.rect(surface, (255, 220, 180), (14, 4, 20, 20))
            pygame.draw.rect(surface, DARK_GREEN, (14, 0, 20, 8))
            pygame.draw.rect(surface, BLACK, (18, 10, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 10, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_knight_attack_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, BLUE, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, DARK_GREEN, (14, 4, 20, 8))
            pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
            pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            if i == 0:
                pygame.draw.rect(surface, GRAY, (38, 30, 8, 4))
            elif i == 1:
                pygame.draw.rect(surface, GRAY, (42, 26, 12, 4))
            elif i == 2:
                pygame.draw.rect(surface, GRAY, (46, 22, 14, 4))
                pygame.draw.rect(surface, GRAY, (46, 18, 4, 16))
            else:
                pygame.draw.rect(surface, GRAY, (42, 30, 8, 4))
            
            pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_knight_hurt_frames(width, height):
        frames = []
        for i in range(3):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            if i % 2 == 0:
                pygame.draw.rect(surface, BLUE, (14, 28, 20, 24))
                pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
                pygame.draw.rect(surface, DARK_GREEN, (14, 4, 20, 8))
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
                pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
                pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_archer_idle_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, GREEN, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, BROWN, (10, 4, 28, 8))
            pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
            pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            pygame.draw.rect(surface, BROWN, (38, 16, 4, 32))
            pygame.draw.rect(surface, BROWN, (42, 16, 6, 4))
            pygame.draw.rect(surface, BROWN, (42, 44, 6, 4))
            
            if i % 2 == 0:
                pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
                pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            else:
                pygame.draw.rect(surface, BLACK, (18, 14, 3, 4))
                pygame.draw.rect(surface, BLACK, (27, 14, 3, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_archer_walk_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, GREEN, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, BROWN, (10, 4, 28, 8))
            
            if i == 0:
                pygame.draw.rect(surface, GRAY, (10, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (30, 52, 8, 12))
            elif i == 1:
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            elif i == 2:
                pygame.draw.rect(surface, GRAY, (18, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (22, 52, 8, 12))
            else:
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            pygame.draw.rect(surface, BROWN, (38, 16, 4, 32))
            pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_archer_jump_frames(width, height):
        frames = []
        for i in range(3):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            if i == 0:
                pygame.draw.rect(surface, GREEN, (14, 20, 20, 28))
                pygame.draw.rect(surface, GRAY, (10, 48, 8, 10))
                pygame.draw.rect(surface, GRAY, (30, 48, 8, 10))
            elif i == 1:
                pygame.draw.rect(surface, GREEN, (14, 16, 20, 24))
                pygame.draw.rect(surface, GRAY, (8, 40, 8, 12))
                pygame.draw.rect(surface, GRAY, (32, 40, 8, 12))
            else:
                pygame.draw.rect(surface, GREEN, (14, 24, 20, 24))
                pygame.draw.rect(surface, GRAY, (14, 48, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 48, 8, 12))
            
            pygame.draw.rect(surface, (255, 220, 180), (14, 4, 20, 20))
            pygame.draw.rect(surface, BROWN, (10, 0, 28, 8))
            pygame.draw.rect(surface, BROWN, (38, 12, 4, 28))
            pygame.draw.rect(surface, BLACK, (18, 10, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 10, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_archer_attack_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, GREEN, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, BROWN, (10, 4, 28, 8))
            pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
            pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            if i == 0:
                pygame.draw.rect(surface, BROWN, (38, 16, 4, 32))
                pygame.draw.rect(surface, BROWN, (42, 20, 8, 4))
            elif i == 1:
                pygame.draw.rect(surface, BROWN, (38, 16, 4, 32))
                pygame.draw.rect(surface, BROWN, (42, 20, 12, 4))
                pygame.draw.rect(surface, GRAY, (54, 20, 8, 4))
            elif i == 2:
                pygame.draw.rect(surface, BROWN, (38, 16, 4, 32))
                pygame.draw.rect(surface, BROWN, (42, 20, 8, 4))
                pygame.draw.rect(surface, GRAY, (48, 20, 16, 4))
            else:
                pygame.draw.rect(surface, BROWN, (38, 16, 4, 32))
            
            pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_archer_hurt_frames(width, height):
        frames = []
        for i in range(3):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            if i % 2 == 0:
                pygame.draw.rect(surface, GREEN, (14, 28, 20, 24))
                pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
                pygame.draw.rect(surface, BROWN, (10, 4, 28, 8))
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
                pygame.draw.rect(surface, BROWN, (38, 16, 4, 32))
                pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
                pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_mage_idle_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, PURPLE, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, PURPLE, (10, 0, 28, 12))
            pygame.draw.rect(surface, PURPLE, (18, -4, 12, 8))
            pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
            pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            pygame.draw.rect(surface, BROWN, (42, 20, 4, 28))
            pygame.draw.rect(surface, YELLOW, (38, 16, 12, 8))
            
            if i % 2 == 0:
                pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
                pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            else:
                pygame.draw.rect(surface, BLACK, (18, 14, 3, 4))
                pygame.draw.rect(surface, BLACK, (27, 14, 3, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_mage_walk_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, PURPLE, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, PURPLE, (10, 0, 28, 12))
            pygame.draw.rect(surface, PURPLE, (18, -4, 12, 8))
            
            if i == 0:
                pygame.draw.rect(surface, GRAY, (10, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (30, 52, 8, 12))
            elif i == 1:
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            elif i == 2:
                pygame.draw.rect(surface, GRAY, (18, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (22, 52, 8, 12))
            else:
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            pygame.draw.rect(surface, BROWN, (42, 20, 4, 28))
            pygame.draw.rect(surface, YELLOW, (38, 16, 12, 8))
            pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_mage_jump_frames(width, height):
        frames = []
        for i in range(3):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            if i == 0:
                pygame.draw.rect(surface, PURPLE, (14, 20, 20, 28))
                pygame.draw.rect(surface, GRAY, (10, 48, 8, 10))
                pygame.draw.rect(surface, GRAY, (30, 48, 8, 10))
            elif i == 1:
                pygame.draw.rect(surface, PURPLE, (14, 16, 20, 24))
                pygame.draw.rect(surface, GRAY, (8, 40, 8, 12))
                pygame.draw.rect(surface, GRAY, (32, 40, 8, 12))
            else:
                pygame.draw.rect(surface, PURPLE, (14, 24, 20, 24))
                pygame.draw.rect(surface, GRAY, (14, 48, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 48, 8, 12))
            
            pygame.draw.rect(surface, (255, 220, 180), (14, 4, 20, 20))
            pygame.draw.rect(surface, PURPLE, (10, -4, 28, 12))
            pygame.draw.rect(surface, PURPLE, (18, -8, 12, 8))
            pygame.draw.rect(surface, BROWN, (42, 16, 4, 24))
            pygame.draw.rect(surface, YELLOW, (38, 12, 12, 8))
            pygame.draw.rect(surface, BLACK, (18, 10, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 10, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_mage_attack_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, PURPLE, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
            pygame.draw.rect(surface, PURPLE, (10, 0, 28, 12))
            pygame.draw.rect(surface, PURPLE, (18, -4, 12, 8))
            pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
            pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            if i == 0:
                pygame.draw.rect(surface, BROWN, (42, 20, 4, 28))
                pygame.draw.rect(surface, YELLOW, (38, 16, 12, 8))
            elif i == 1:
                pygame.draw.rect(surface, BROWN, (42, 20, 4, 28))
                pygame.draw.rect(surface, YELLOW, (38, 16, 12, 8))
                pygame.draw.rect(surface, CYAN, (50, 18, 8, 6))
            elif i == 2:
                pygame.draw.rect(surface, BROWN, (42, 20, 4, 28))
                pygame.draw.rect(surface, YELLOW, (38, 16, 12, 8))
                pygame.draw.rect(surface, CYAN, (50, 18, 12, 6))
                pygame.draw.rect(surface, CYAN, (62, 18, 8, 6))
            else:
                pygame.draw.rect(surface, BROWN, (42, 20, 4, 28))
                pygame.draw.rect(surface, YELLOW, (38, 16, 12, 8))
                pygame.draw.rect(surface, CYAN, (50, 18, 6, 6))
            
            pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
            pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_mage_hurt_frames(width, height):
        frames = []
        for i in range(3):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            if i % 2 == 0:
                pygame.draw.rect(surface, PURPLE, (14, 28, 20, 24))
                pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 20))
                pygame.draw.rect(surface, PURPLE, (10, 0, 28, 12))
                pygame.draw.rect(surface, PURPLE, (18, -4, 12, 8))
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
                pygame.draw.rect(surface, BROWN, (42, 20, 4, 28))
                pygame.draw.rect(surface, YELLOW, (38, 16, 12, 8))
                pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
                pygame.draw.rect(surface, BLACK, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_ninja_idle_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, GRAY, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 16))
            pygame.draw.rect(surface, BLACK, (10, 4, 28, 12))
            pygame.draw.rect(surface, BLACK, (14, 12, 20, 4))
            pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
            pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            pygame.draw.rect(surface, DARK_GREEN, (40, 28, 8, 4))
            pygame.draw.rect(surface, DARK_GREEN, (44, 24, 4, 12))
            
            if i % 2 == 0:
                pygame.draw.rect(surface, RED, (18, 14, 4, 4))
                pygame.draw.rect(surface, RED, (26, 14, 4, 4))
            else:
                pygame.draw.rect(surface, RED, (18, 14, 3, 4))
                pygame.draw.rect(surface, RED, (27, 14, 3, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_ninja_walk_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, GRAY, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 16))
            pygame.draw.rect(surface, BLACK, (10, 4, 28, 12))
            pygame.draw.rect(surface, BLACK, (14, 12, 20, 4))
            
            if i == 0:
                pygame.draw.rect(surface, GRAY, (10, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (30, 52, 8, 12))
            elif i == 1:
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            elif i == 2:
                pygame.draw.rect(surface, GRAY, (18, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (22, 52, 8, 12))
            else:
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            pygame.draw.rect(surface, DARK_GREEN, (40, 28, 8, 4))
            pygame.draw.rect(surface, DARK_GREEN, (44, 24, 4, 12))
            pygame.draw.rect(surface, RED, (18, 14, 4, 4))
            pygame.draw.rect(surface, RED, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_ninja_jump_frames(width, height):
        frames = []
        for i in range(3):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            if i == 0:
                pygame.draw.rect(surface, GRAY, (14, 20, 20, 28))
                pygame.draw.rect(surface, GRAY, (10, 48, 8, 10))
                pygame.draw.rect(surface, GRAY, (30, 48, 8, 10))
            elif i == 1:
                pygame.draw.rect(surface, GRAY, (14, 16, 20, 24))
                pygame.draw.rect(surface, GRAY, (8, 40, 8, 12))
                pygame.draw.rect(surface, GRAY, (32, 40, 8, 12))
            else:
                pygame.draw.rect(surface, GRAY, (14, 24, 20, 24))
                pygame.draw.rect(surface, GRAY, (14, 48, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 48, 8, 12))
            
            pygame.draw.rect(surface, (255, 220, 180), (14, 4, 20, 16))
            pygame.draw.rect(surface, BLACK, (10, 0, 28, 12))
            pygame.draw.rect(surface, BLACK, (14, 8, 20, 4))
            pygame.draw.rect(surface, DARK_GREEN, (40, 20, 8, 4))
            pygame.draw.rect(surface, DARK_GREEN, (44, 16, 4, 12))
            pygame.draw.rect(surface, RED, (18, 10, 4, 4))
            pygame.draw.rect(surface, RED, (26, 10, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_ninja_attack_frames(width, height):
        frames = []
        for i in range(4):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, GRAY, (14, 28, 20, 24))
            pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 16))
            pygame.draw.rect(surface, BLACK, (10, 4, 28, 12))
            pygame.draw.rect(surface, BLACK, (14, 12, 20, 4))
            pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
            pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
            
            if i == 0:
                pygame.draw.rect(surface, DARK_GREEN, (40, 28, 8, 4))
                pygame.draw.rect(surface, DARK_GREEN, (44, 24, 4, 12))
            elif i == 1:
                pygame.draw.rect(surface, DARK_GREEN, (44, 28, 12, 4))
                pygame.draw.rect(surface, DARK_GREEN, (48, 24, 4, 12))
            elif i == 2:
                pygame.draw.rect(surface, DARK_GREEN, (48, 28, 16, 4))
                pygame.draw.rect(surface, DARK_GREEN, (52, 24, 4, 12))
            else:
                pygame.draw.rect(surface, DARK_GREEN, (40, 28, 8, 4))
                pygame.draw.rect(surface, DARK_GREEN, (44, 24, 4, 12))
            
            pygame.draw.rect(surface, RED, (18, 14, 4, 4))
            pygame.draw.rect(surface, RED, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames
    
    @staticmethod
    def _create_ninja_hurt_frames(width, height):
        frames = []
        for i in range(3):
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            if i % 2 == 0:
                pygame.draw.rect(surface, GRAY, (14, 28, 20, 24))
                pygame.draw.rect(surface, (255, 220, 180), (14, 8, 20, 16))
                pygame.draw.rect(surface, BLACK, (10, 4, 28, 12))
                pygame.draw.rect(surface, BLACK, (14, 12, 20, 4))
                pygame.draw.rect(surface, GRAY, (14, 52, 8, 12))
                pygame.draw.rect(surface, GRAY, (26, 52, 8, 12))
                pygame.draw.rect(surface, DARK_GREEN, (40, 28, 8, 4))
                pygame.draw.rect(surface, DARK_GREEN, (44, 24, 4, 12))
                pygame.draw.rect(surface, RED, (18, 14, 4, 4))
                pygame.draw.rect(surface, RED, (26, 14, 4, 4))
            
            frames.append(surface)
        return frames


class Projectile:
    def __init__(self, x, y, direction, projectile_type="arrow"):
        self.x = x
        self.y = y
        self.direction = direction
        self.type = projectile_type
        self.speed = 10
        self.active = True
        
        if projectile_type == "arrow":
            self.width = 20
            self.height = 6
            self.color = BROWN
            self.damage = 30
        elif projectile_type == "magic":
            self.width = 16
            self.height = 16
            self.color = CYAN
            self.damage = 40
        elif projectile_type == "shuriken":
            self.width = 16
            self.height = 16
            self.color = DARK_GREEN
            self.damage = 25
    
    def update(self):
        self.x += self.direction * self.speed
        
        if self.x < 0 or self.x > SCREEN_WIDTH:
            self.active = False
    
    def render(self, screen):
        if self.type == "arrow":
            pygame.draw.rect(screen, self.color, (int(self.x), int(self.y), self.width, self.height))
            pygame.draw.polygon(screen, GRAY, [
                (int(self.x) + self.width, int(self.y) + self.height // 2),
                (int(self.x) + self.width - 8, int(self.y)),
                (int(self.x) + self.width - 8, int(self.y) + self.height)
            ])
        elif self.type == "magic":
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.width // 2)
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.width // 4)
        elif self.type == "shuriken":
            center = (int(self.x), int(self.y))
            for i in range(4):
                angle = i * 3.14159 / 2
                end_x = center[0] + int(8 * (1 if i in [1, 3] else (1 if i == 0 else -1)))
                end_y = center[1] + int(8 * (1 if i in [0, 2] else (1 if i == 1 else -1)))
                pygame.draw.line(screen, self.color, center, (end_x, end_y), 3)
    
    def get_rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)
