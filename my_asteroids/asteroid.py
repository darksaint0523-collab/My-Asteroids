import pygame
import random
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
               
    def draw(self, screen):
        pygame.draw.circle(screen,(255,255,255),self.position,self.radius,LINE_WIDTH)
            
        
    def update(self,dt):         
        self.position+=(self.velocity*dt)
       
    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rand=random.uniform(20,50)
            rot1=pygame.math.Vector2.rotate(self.velocity, rand)
            rot2=pygame.math.Vector2.rotate(self.velocity, -rand)
            new_rad=self.radius-ASTEROID_MIN_RADIUS
            new1=Asteroid(self.position[0],self.position[1], new_rad)
            new2=Asteroid(self.position[0],self.position[1], new_rad)
            new1.velocity=rot1*1.2
            new2.velocity=rot2*1.2
