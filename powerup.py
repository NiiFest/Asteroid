import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, SCREEN_WIDTH, SCREEN_HEIGHT
class Powerup(CircleShape):
	def __init__(self, x, y, name):
		super().__init__(x, y, name)
		self.name = name
		self.radius = ASTEROID_MIN_RADIUS * 0.5
		self.colors = {"shield" : "blue", "bullet+" : "red", "pulse_shot" : "purple"}
		self.color = self.colors.get(self.name)
	def draw(self, surface):
		pygame.draw.circle(surface, self.color, self.position, self.radius, 
			LINE_WIDTH)
	def update(self, dt):
		self.position += self.velocity * dt
		if 0 < self.position.x > SCREEN_WIDTH or 0 < self.position.y > SCREEN_HEIGHT:
			 self.kill()
