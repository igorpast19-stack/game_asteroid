from constants import ASTEROID_MIN_RADIUS
import pygame
class Score():
    def __init__(self):
        self.total = 0
        self.font = pygame.font.SysFont(None, 36)
        self.font_set = pygame.font.SysFont(None, 48)

    def update(self, dt):
        self.total += dt

    def add_points(self, radius):
        base= 150 
        multiplier = (ASTEROID_MIN_RADIUS/ radius) +1 
        self.total += round(base * multiplier)
        
    def draw(self, screen):
        score_text = self.font.render(f"Score: {round(self.total)}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))