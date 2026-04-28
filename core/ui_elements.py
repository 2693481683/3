import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.settings import *


class Button:
    def __init__(self, x, y, width, height, text, color=GRAY, hover_color=LIGHT_GREEN, 
                 text_color=WHITE, font_size=36):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.current_color = color
        self.text_color = text_color
        
        self.font = pygame.font.Font(None, font_size)
        self.text_surface = self.font.render(text, True, text_color)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)
        
        self.hovered = False
        self.clicked = False
    
    def update(self, mouse_pos, mouse_click):
        self.hovered = self.rect.collidepoint(mouse_pos)
        
        if self.hovered:
            self.current_color = self.hover_color
        else:
            self.current_color = self.color
        
        if self.hovered and mouse_click:
            self.clicked = True
            return True
        
        return False
    
    def render(self, screen):
        pygame.draw.rect(screen, self.current_color, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 2)
        screen.blit(self.text_surface, self.text_rect)
    
    def set_text(self, text):
        self.text = text
        self.text_surface = self.font.render(text, True, self.text_color)
        self.text_rect = self.text_surface.get_rect(center=self.rect.center)


class Slider:
    def __init__(self, x, y, width, height, min_value=0, max_value=100, initial_value=50):
        self.rect = pygame.Rect(x, y, width, height)
        self.min_value = min_value
        self.max_value = max_value
        self.value = initial_value
        self.value_ratio = (initial_value - min_value) / (max_value - min_value)
        
        self.knob_rect = pygame.Rect(
            x + int(self.value_ratio * (width - 20)),
            y - 5,
            20,
            height + 10
        )
        
        self.dragging = False
        self.hovered = False
    
    def update(self, mouse_pos, mouse_click, mouse_release):
        self.hovered = self.rect.collidepoint(mouse_pos) or self.knob_rect.collidepoint(mouse_pos)
        
        if mouse_click and self.hovered:
            self.dragging = True
        
        if mouse_release:
            self.dragging = False
        
        if self.dragging:
            relative_x = mouse_pos[0] - self.rect.x
            self.value_ratio = max(0, min(1, relative_x / self.rect.width))
            self.value = self.min_value + self.value_ratio * (self.max_value - self.min_value)
            
            self.knob_rect.x = self.rect.x + int(self.value_ratio * (self.rect.width - self.knob_rect.width))
        
        return self.value
    
    def render(self, screen):
        pygame.draw.rect(screen, GRAY, self.rect)
        pygame.draw.rect(screen, LIGHT_GREEN, (self.rect.x, self.rect.y, 
                                                 int(self.value_ratio * self.rect.width), self.rect.height))
        pygame.draw.rect(screen, WHITE, self.knob_rect)
        pygame.draw.rect(screen, LIGHT_GREEN, self.knob_rect, 2)


class TextInput:
    def __init__(self, x, y, width, height, default_text="", font_size=36, max_length=15):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = default_text
        self.max_length = max_length
        
        self.font = pygame.font.Font(None, font_size)
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
        
        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                self.active = False
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                if len(self.text) < self.max_length and event.unicode.isalnum():
                    self.text += event.unicode
    
    def update(self, dt):
        if self.active:
            self.cursor_timer += dt
            if self.cursor_timer > 500:
                self.cursor_timer = 0
                self.cursor_visible = not self.cursor_visible
    
    def render(self, screen):
        color = LIGHT_GREEN if self.active else GRAY
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 2)
        
        text_surface = self.font.render(self.text, True, WHITE)
        screen.blit(text_surface, (self.rect.x + 10, self.rect.y + 5))
        
        if self.active and self.cursor_visible:
            cursor_x = self.rect.x + 10 + text_surface.get_width()
            pygame.draw.line(screen, WHITE, (cursor_x, self.rect.y + 5), 
                           (cursor_x, self.rect.y + self.rect.height - 5))


class ProgressBar:
    def __init__(self, x, y, width, height, max_value=100, current_value=100, 
                 color=GREEN, background_color=RED):
        self.rect = pygame.Rect(x, y, width, height)
        self.max_value = max_value
        self.current_value = current_value
        self.color = color
        self.background_color = background_color
    
    def set_value(self, value):
        self.current_value = max(0, min(self.max_value, value))
    
    def get_percentage(self):
        return self.current_value / self.max_value
    
    def render(self, screen):
        pygame.draw.rect(screen, self.background_color, self.rect)
        
        fill_width = int(self.get_percentage() * self.rect.width)
        fill_rect = pygame.Rect(self.rect.x, self.rect.y, fill_width, self.rect.height)
        pygame.draw.rect(screen, self.color, fill_rect)
        
        pygame.draw.rect(screen, WHITE, self.rect, 2)


class Label:
    def __init__(self, x, y, text, color=WHITE, font_size=36, centered=False):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.font_size = font_size
        self.centered = centered
        
        self.font = pygame.font.Font(None, font_size)
        self._update_surface()
    
    def _update_surface(self):
        self.text_surface = self.font.render(self.text, True, self.color)
        if self.centered:
            self.rect = self.text_surface.get_rect(center=(self.x, self.y))
        else:
            self.rect = self.text_surface.get_rect(topleft=(self.x, self.y))
    
    def set_text(self, text):
        self.text = text
        self._update_surface()
    
    def set_color(self, color):
        self.color = color
        self._update_surface()
    
    def render(self, screen):
        screen.blit(self.text_surface, self.rect)


class Panel:
    def __init__(self, x, y, width, height, color=GRAY, alpha=200):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.alpha = alpha
        
        self.surface = pygame.Surface((width, height), pygame.SRCALPHA)
        self.surface.fill((*color, alpha))
        
        self.elements = []
    
    def add_element(self, element):
        self.elements.append(element)
    
    def render(self, screen):
        screen.blit(self.surface, self.rect.topleft)
        pygame.draw.rect(screen, WHITE, self.rect, 2)
        
        for element in self.elements:
            if hasattr(element, 'render'):
                element.render(screen)
