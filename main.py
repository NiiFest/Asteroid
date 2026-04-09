import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from powerup import Powerup
from shot import Shot

def main():
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0
	x = SCREEN_WIDTH/2
	y = SCREEN_HEIGHT/2
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()
	powerups = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	Asteroid.containers = (updatable, drawable, asteroids)
	AsteroidField.container = (updatable)
	Shot.containers = (updatable, drawable, shots)
	Powerup.containers = (updatable, drawable, powerups)
	asteroidfield = AsteroidField()
	player = Player(x,y)

	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		dt = clock.tick(60)/1000
		updatable.update(dt)
		for i in asteroids:
			if i.collides_with(player):
				print("GAME OVER!")
				sys.exit()
			for j in  shots:
				if  i.collides_with(j):
					j.kill()
					i.split()
		screen.fill ('black')
		for item in drawable:
			item.draw(screen)
		pygame.display.flip()
		
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
