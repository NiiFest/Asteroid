import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, SCREEN_WIDTH, SCREEN_HEIGHT
from powerup import Powerup
class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x,y,radius)
		self.powerup_list = ["none", "shield", "bullet+", "pulse_shot"]
		self.weights = [0.5, 0.25, 0.15, 0.1]

	def draw(self, surface):
		pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)
	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			choice = random.choices(self.powerup_list, weights = self.weights,k=1)[0]
			if choice == "none":
				return
			else:
				powerup = Powerup(self.position.x, self.position.y, choice)
				powerup.velocity = self.velocity.rotate(random.uniform(20,50)) * 1.2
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
