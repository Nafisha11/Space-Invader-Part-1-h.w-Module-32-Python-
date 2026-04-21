import pygame
import random
import sys
WIDTH, HEIGHT = 600, 600
FPS = 60
PLAYER_SPEED = 7
BULLET_SPEED = -11
ENEMY_SPEED_X = 1.3
ENEMY_DROP = 30
ENEMY_ROWS = 4
ENEMY_COLS = 8
ENEMY_X_MARGIN = 60
ENEMY_Y_MARGIN = 60
ENEMY_X_SPACING = 55
ENEMY_Y_SPACING = 45
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Easy Space Invader")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 38)
big_font = pygame.font.SysFont(None, 72)
class Player:
    def __init__(self):
        self.w, self.h = 50, 20
        self.x = WIDTH // 2 - self.w // 2
        self.y = HEIGHT - 60
        self.rect = pygame.Rect(self.x, self.y, self.w, self.h)
    def move(self, dx):
        self.rect.x += dx
        self.rect.x = max(0, min(WIDTH - self.w, self.rect.x))
    def draw(self,surface):
        pygame.draw.polygon(surface,
                            (50, 203, 255),
                            [(self.rect.centerx, self.rect.top),
                            (self.rect.left, self.rect.bottom),
                            (self.rect.right, self.rect.bottom)])
class Bullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x - 3, y - 10, 6, 12)
    def update(self):
        self.rect.y += BULLET_SPEED
    def draw(self, surface):
        pygame.draw.rect(surface, (255, 255, 100), self.rect)
class Enemy:
    def __init__(self, x, y):
        self.w, self.h = 38, 24
        self.rect = pygame.Rect(x, y, self.w, self.h)
        self.alive = True
    def draw(self, surface):
        pygame.draw.rect(surface, (200, 80, 120), self.rect, border_radius = 4)
        eye_y = self.rect.y + 6
        pygame.draw.circle(surface, (255,255,255), (self.rect.x + 10, eye_y), 3)
        pygame.draw.circle(surface, (255,255,255), (self.rect.x + self.w - 10, eye_y), 3)
def make_enemies():
    enemies = []
    start_x = ENEMY_X_MARGIN
    start_y = ENEMY_Y_MARGIN
    for row in range(ENEMY_ROWS):
        for col in range(ENEMY_COLS):
            x = start_x + col * ENEMY_X_SPACING
            Y = start_y + row * ENEMY_Y_SPACING