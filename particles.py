import pygame
import random

from settings import GREEN, CYAN, PINK, YELLOW


class Particle:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.velocity_x = random.uniform(-250, 250)
        self.velocity_y = random.uniform(-300, -80)

        self.life = 0.6

        self.radius = random.randint(3, 7)

        self.color = random.choice([
            GREEN,
            CYAN,
            PINK,
            YELLOW
        ])

    def update(self, dt):

        self.x += self.velocity_x * dt
        self.y += self.velocity_y * dt

        self.velocity_y += 500 * dt

        self.life -= dt

    def draw(self, surface):

        if self.life <= 0:
            return

        pygame.draw.circle(
            surface,
            self.color,
            (int(self.x), int(self.y)),
            self.radius
        )
