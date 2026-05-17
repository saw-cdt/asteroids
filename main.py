import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Setting delta-time
    clock = pygame.time.Clock()
    delta_time = 0
    
    while True:
        log_state()
        
        # Listens quit event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Draw and updates screen
        screen.fill("black")
        pygame.display.flip()

        delta_time = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
