import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Setting delta-time
    clock = pygame.time.Clock()
    delta_time = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    
    Player.containers = ( updatable, drawable )

    # Setting character
    player = Player( SCREEN_WIDTH/2, SCREEN_HEIGHT/2 )
    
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

        for element in drawable:
            element.draw(screen)

        pygame.display.flip()

        delta_time = clock.tick(60) / 1000

    # -----------------

if __name__ == "__main__":
    main()
