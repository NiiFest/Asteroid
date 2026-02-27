import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, SCREEN_WIDTH, SCREEN_HEIGHT
class Shot(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x,y,radius)

	def draw(self, surface):
		pygame.draw.circle(surface, "blue", self.position, self.radius, LINE_WIDTH)

	def update(self, dt):
		self.position += self.velocity * dt
		if 0 < self.position.x > SCREEN_WIDTH or 0 < self.position.y > SCREEN_HEIGHT:
			self.kill()
