import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from palyer import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event, log_state
from circleshape import CircleShape
from shot import Shot
from score import Score
def main():
	pygame.init()
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	shots = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	asteroids = pygame.sprite.Group()
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	Shot.containers =(shots, drawable, updatable)
	clock = pygame.time.Clock()
	dt = 0 
		
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print ("Screen width: 1280")
	print("Screen height: 720")
	Game_asteroidfield = AsteroidField()
	player1= Player(x= SCREEN_WIDTH /2, y = SCREEN_HEIGHT/2)
	game_score = Score()
	game_over = False
	button_rect= pygame.Rect(SCREEN_WIDTH/2 - 60, SCREEN_HEIGHT/2 + 70, 120, 40)
	while True:	
		log_state()
		
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
			if event.type == pygame.MOUSEBUTTONDOWN:
				if game_over and button_rect.collidepoint(event.pos):
					game_over = False
					game_score.total = 0
					updatable.empty()
					drawable.empty()
					shots.empty()
					asteroids.empty()
					player1= Player(x= SCREEN_WIDTH /2, y = SCREEN_HEIGHT/2)
					Game_asteroidfield = AsteroidField()
		screen.fill("black")
		if game_over:
			overplay = pygame.Surface((400,300))
			overplay.set_alpha(180)
			overplay.fill((50, 50, 50))
			screen.blit(overplay, (SCREEN_WIDTH/2 - 200, SCREEN_HEIGHT/2 - 150))
			game_over_text = game_score.font_set.render("Game Over!", True, (255, 0, 0))
			game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 - 50))
			score_text = game_score.font.render(f"Final Score: {round(game_score.total)}", True, (255, 255, 255))
			score_rect = score_text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 20))
			screen.blit(game_over_text, game_over_rect)
			screen.blit(score_text, score_rect)
			button_rect = pygame.Rect(SCREEN_WIDTH/2 - 60, SCREEN_HEIGHT/2 + 70, 120, 40)
			pygame.draw.rect(screen, (0, 200, 0), button_rect)
			button_text = game_score.font.render("Restart", True, (255, 255, 255))
			button_text_rect = button_text.get_rect(center=button_rect.center)
			screen.blit(button_text, button_text_rect)
		else:
			updatable.update(dt)
			game_score.update(dt)
			for astro in asteroids:
				if astro.collides_with(player1):
					log_event("player_hit")
					print("Game over!")
					game_over = True
				for bullet in shots:
					if astro.collides_with(bullet):
						log_event("asteroid_shot")
						pygame.sprite.Sprite.kill(bullet)
						game_score.add_points(astro.radius)
						astro.split()
			for drawing in drawable:
				drawing.draw(screen)
			game_score.draw(screen)
		pygame.display.flip()
		dt = clock.tick(60) /1000			

if __name__ == "__main__":
	main()
