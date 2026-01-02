import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state, log_event


def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f" Screen width: {SCREEN_WIDTH}")
    print(f" Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)

    player_obj = Player(x=SCREEN_WIDTH // 2, y=SCREEN_HEIGHT // 2)
    asteroid_field = AsteroidField()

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
        for asteroid in asteroids:
            if player_obj.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over.")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()

        for drawable_obj in drawable:
            drawable_obj.draw(screen)

        pygame.display.flip()
        clock.tick(60)
        dt = clock.get_time() / 1000  # Convert milliseconds to seconds


if __name__ == "__main__":
    main()
