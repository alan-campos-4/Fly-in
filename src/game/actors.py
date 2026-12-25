from pydantic import BaseModel, Field, model_validator, ConfigDict
from typing import Any
from typing_extensions import Self
import pygame
import math


class DroneActor(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    image: pygame.Surface = pygame.image.load('assets/drone.svg')
    rect: Any = Field(default=None)
    name: str
    speed: int = Field(default=5)
    tracker: list[int]
    moving: bool = False
    destination: tuple[int, int] = (0, 0)

    @model_validator(mode='after')
    def check_model(self) -> Self:
        """Set the rect as the the rect of the image"""
        self.rect = self.image.get_rect()
        return self

    def set_pos(self, x, y) -> None:
        """Set the position of the actor."""
        self.rect.center = (x, y)

    def start_moving(self, new_pos) -> None:
        """Signal the actor to start moving, and give it a new destination."""
        self.destination = new_pos
        self.moving = True

    def movement(self) -> None:
        """While moving, change the actor's position gradually
        until it reaches its destination."""
        if self.moving:
            multiplier = self.speed / 20
            ax, ay = self.rect.center
            bx, by = self.destination
            if bx != ax or by != ay:
                dx, dy = (bx - ax, by - ay)
                stepx = dx * multiplier
                if (dx > 0 and stepx < 1) or (dx < 0 and stepx > -1):
                    stepx = dx
                stepy = dy * multiplier
                if (dy > 0 and stepy < 1) or (dy < 0 and stepy > -1):
                    stepy = dy
                self.rect.center = (ax + stepx, ay + stepy)
                print(f"Steps taken {(stepx, stepy)}")
            else:
                self.moving = False
