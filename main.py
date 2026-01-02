import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from logger import log_state


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f" Screen width: {SCREEN_WIDTH}")
    print(f" Screen height: {SCREEN_HEIGHT}")
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player_obj = Player(x=SCREEN_WIDTH // 2, y=SCREEN_HEIGHT // 2)
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0  # Delta time between frames
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for drawable_obj in drawable:
            drawable_obj.draw(screen)
        pygame.display.flip()
        clock.tick(60)
        dt = clock.get_time() / 1000  # Convert milliseconds to seconds


if __name__ == "__main__":
    main()
