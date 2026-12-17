import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, LINE_WIDTH
from logger import log_state
from logger import log_event

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen=pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock=pygame.time.Clock()
    dt=0.0
    
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    shots=pygame.sprite.Group()

    from player import Player
    from asteroid import Asteroid
    from asteroidfield import AsteroidField
    from shot import Shot

    Player.containers=(updatable, drawable)
    player=Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers=(updatable)
    Asteroidfield=AsteroidField()
    Shot.containers=(shots, updatable, drawable)

    while True:
        log_state()
        #print(clock,"   ", dt)
        for event in pygame.event.get():
            pass
        pygame.Surface.fill(screen,(0,0,0))

        for sprite in drawable:
            sprite.draw(screen)
        for obj in updatable:
            updatable.update(dt)
            dt=clock.tick(120)/1000
            for asteroid in asteroids:
                if asteroid.collides_with(player) ==True:
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
            for asteroid in asteroids:
                for shot in shots:
                    if asteroid.collides_with(shot) ==True:
                        log_event("asteroid_shot")
                        asteroid.split()
                        shot.kill()
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                return

if __name__ == "__main__":
    main()


