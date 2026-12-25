from src.game.actors import DroneActor
from src.game.draw import draw_drone
import pygame
import random
import math


class Images:
    def __init__(self):
        self.monster = self.create_monster()

    def create_monster(self):
        surface = pygame.Surface((15, 15), pygame.SRCALPHA)
        surface.fill("dodgerblue")
        return surface


class Monster(pygame.sprite.Sprite):
    def __init__(self, image, position):
        super().__init__()
        poss = [(100, -250), (200, -250), (500, -400)]
        self.destination = random.choice(poss)
        angle = self.angle_between(position, self.destination)
        self.image = pygame.transform.rotate(image, angle)
        self.rect = image.get_rect(center = position)

        # Use to hold floats. Since Rects are only integers.
        self.center = pygame.Vector2(self.rect.center)
        self.vector = pygame.Vector2()
        self.vector.from_polar((1, angle))
        self.speed = 50

    def angle_between(self, a, b):
        angle = math.degrees(math.atan2(a[1] - b[1], b[0] - a[0]))
        if angle < 0:
            angle += 360
        return angle

    def update(self, delta, area):
        self.center += self.vector * delta * self.speed
        self.rect.center = self.center

        if not self.rect.colliderect(area):
            self.kill()
        if self.rect.center == self.destination or self.center == self.destination:
            self.kill()


class QuickWindow:
    def __init__(self, caption, size, fps=60, flags=0):
        # Basic Pygame Setup
        pygame.display.set_caption(caption)
        self.surface = pygame.display.set_mode(size, flags)
        self.rect = self.surface.get_rect()
        self.clock = pygame.time.Clock()
        self.running = False
        self.delta = 0
        self.fps = fps

        # Variables
        self.images = Images()
        self.monsters = pygame.sprite.Group()

    def on_draw(self):
        self.surface.fill('black')
        self.monsters.draw(self.surface)
        self.monsters.update(self.delta, self.rect)

    def on_event(self, event):
        if event.type == pygame.QUIT:
            self.running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                self.running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Left Mouse Button
            if event.button == 1:
                self.monsters.add(Monster(self.images.monster, (100, 100)))

    def main_loop(self):
        self.running = True
        while self.running:

            for event in pygame.event.get():
                self.on_event(event)

            self.on_draw()
            pygame.display.flip()
            # Smooth Movement
            self.delta = self.clock.tick(self.fps) * 0.001


if __name__ == "__main__":
    pygame.init()
    window = QuickWindow("Monster Drops", (800, 600))
    window.main_loop()
    pygame.quit()
