import pygame
import math


class DroneActor():
    """An actor that represents a drone that will traverse the Graph in Pygame.

    Variables:
        image:      The drone image.
        rect:       The rectangular area covered by the image.
        name:       The name of the represented drone.
        speed:      The speed at which the actor will travel.
        tracker:    The represented drone's recorded movements.
        coordinates:    The list of screen coordinates the actor will occupy.
        moving:     True if the actor is currently moving.
        start:      The actor's starting position during movement.
        dest:       The actor's destination position during movement.
        diff:       The distance between the start and destination.
    """
    start: tuple[int, int]
    dest: tuple[int, int]
    diff: tuple[int, int]

    def __init__(self, name: str, tracker: list[int]) -> None:
        self.image = pygame.image.load('assets/drone.svg')
        self.rect = self.image.get_rect()
        self.speed = 5
        self.name = name
        self.tracker = tracker
        self.coordinates: list[tuple[int, int]] = []
        self.moving = False

    def get_pos(self) -> tuple[int, int]:
        """Return the position of the actor."""
        return self.rect.center

    def set_pos(self, pos: tuple[int, int]) -> None:
        """Set the position of the actor."""
        self.rect.center = pos

    def start_moving(self, new_pos: tuple[int, int,]) -> None:
        """Signal the actor to start moving towards a new destination."""
        self.start = self.rect.center
        self.dest = new_pos
        self.diff = (self.dest[0] - self.start[0],
                     self.dest[1] - self.start[1])
        self.moving = True

    def movement(self) -> None:
        """While moving, change the actor's position gradually
        until it reaches its destination."""

        def advance_in_bounds(curr_pos: int, diff: int, destination: int
                              ) -> float:
            """
            Args:
                curr_pos:   The current position of the actor.
                diff:       The distance from the start to the destination.
                dest:       The destination point.

            Returns:
                the new position of the actor in the next frame, or
                    the destination if moving would pass over it.
            """
            step = diff * self.speed / 200
            next_pos = curr_pos + step
            if ((diff > 0 and (next_pos > destination)) or
                    (diff < 0 and (next_pos < destination))):
                return destination
            else:
                return next_pos

        if self.moving:
            ax, ay = self.rect.center
            bx, by = self.dest
            if bx == ax and by == ay:
                self.moving = False
            else:
                nx = advance_in_bounds(ax, self.diff[0], bx)
                ny = advance_in_bounds(ay, self.diff[1], by)
                self.rect.center = (math.ceil(nx), math.ceil(ny))
