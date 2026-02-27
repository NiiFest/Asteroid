import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, SCREEN_WIDTH, SCREEN_HEIGHT
class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x,y,radius)

	def draw(self, surface):
		pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)
	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			angle = random.uniform(20, 50)
			new_velo1 = self.velocity.rotate(angle)
			new_velo2 = self.velocity.rotate(-angle)
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			new_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
			new_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
			new_asteroid1.velocity = new_velo1 * 1.2
			new_asteroid2.velocity = new_velo2 * 1.2
	def update(self, dt):
		self.position += self.velocity * dt
		if 0 < self.position.x > SCREEN_WIDTH or 0 < self.position.y > SCREEN_HEIGHT:
                        self.kill()
