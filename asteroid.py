import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH
from logger import log_event
from player import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt:float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20, 50)
        first_move = self.velocity.rotate(new_angle)
        second_move = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        first_new = Asteroid(self.position.x, self.position.y, new_radius)
        second_new = Asteroid(self.position.x, self.position.y, new_radius)
        first_new.velocity = first_move * 1.2
        second_new.velocity = second_move * 1.2