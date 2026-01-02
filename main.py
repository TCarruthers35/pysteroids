import pygame
import constants
import player
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f" Screen width: {constants.SCREEN_WIDTH}")
    print(f" Screen height: {constants.SCREEN_HEIGHT}")
    player_obj = player.Player(
        x=constants.SCREEN_WIDTH // 2, y=constants.SCREEN_HEIGHT // 2
    )
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0  # Delta time between frames

    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        player_obj.update(dt)
        player_obj.draw(screen)
        pygame.display.flip()
        clock.tick(60)
        dt = clock.get_time() / 1000  # Convert milliseconds to seconds


if __name__ == "__main__":
    main()
