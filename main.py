import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Setting delta-time
    clock = pygame.time.Clock()
    delta_time = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    asteroids = pygame.sprite.Group()

    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # Setting character
    player = Player( SCREEN_WIDTH/2, SCREEN_HEIGHT/2 )

    # Setting Asteroids
    asteroid_field = AsteroidField()
    
    # --- Game Loop ---
    while True:
        log_state()

        # Listens quit event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Drawing and updating
        screen.fill("black")

        for element in updatable:
            element.update(delta_time)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        for element in drawable:
            element.draw(screen)

        pygame.display.flip()

        delta_time = clock.tick(60) / 1000

    # -----------------

if __name__ == "__main__":
    main()
