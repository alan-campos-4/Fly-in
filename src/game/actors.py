from pydantic import BaseModel, Field, model_validator, ConfigDict
from typing import Any
from typing_extensions import Self
import pygame
import math


class DroneActor(BaseModel):
    """An actor that represents a drone that will traverse the Graph in Pygame

    Variables:
        image:      The drone image.
        rect:       The rectangular area covered by the image.
        name:       The name of the represented drone.
        speed:      The speed at which the actor will travel.
        tracker:    The represented drone's recorded movements.
        moving:     True if the actor is currently moving.
        start:      The actor's starting position during movement.
        dest:       The actor's destination position during movement.
        diff:       The distance between the start and destination.
    """
    model_config = ConfigDict(arbitrary_types_allowed=True)
    image: pygame.Surface = pygame.image.load('assets/drone.svg')
    rect: Any = Field(default=None)
    name: str
    speed: int = Field(default=5)
    tracker: list[int]
    moving: bool = False
    start: tuple[int, int] = (0, 0)
    dest: tuple[int, int] = (0, 0)
    diff: tuple[int, int] = (0, 0)

    @model_validator(mode='after')
    def check_model(self) -> Self:
        """Set the rect as the the rect of the image"""
        self.rect = self.image.get_rect()
        return self

    def set_pos(self, x, y) -> None:
        """Set the position of the actor."""
        self.rect.center = (x, y)

    def start_moving(self, new_pos) -> None:
        """Signal the actor to start moving towards a new destination."""
        self.start = self.rect.center
        self.dest = new_pos
        self.diff = (self.dest[0] - self.start[0], self.dest[1] - self.start[1])
        self.moving = True

    def movement(self) -> None:
        """While moving, change the actor's position gradually
        until it reaches its destination."""

        def check_bounds(curr_pos, diff, destination) -> float:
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
                nx = check_bounds(ax, self.diff[0], bx)
                ny = check_bounds(ay, self.diff[1], by)
                self.rect.center = (math.ceil(nx), math.ceil(ny))
