import pygame

def draw_text( screen, text, x, y):
	font = pygame.font.SysFont("sans-serif", 60)
	color = "white"
	img = font.render(text, True, color)
	screen.blit(img, (x, y))
