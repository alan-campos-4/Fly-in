from pydantic import BaseModel, Field, model_validator, ConfigDict
from typing import Any
from typing_extensions import Self
import pygame


class DroneActor(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    image: pygame.Surface = pygame.image.load('assets/drone.svg')
    rect: Any = Field(default=None)
    text: str
    speed: int = Field(default=5)
    tracker: list[int]
    moving: bool = False
    destination: tuple[int, int] = (0, 0)

    @model_validator(mode='after')
    def check_model(self) -> Self:
        self.rect = self.image.get_rect()
        return self
    
    def set_pos(self, x, y) -> None:
        self.rect.center = (x, y)

    def start_moving(self, new_pos) -> None:
        self.moving = True
        self.destination = new_pos

    def movement(self) -> None:
        if self.moving:
            x, y = self.rect.center
            dest_x, dest_y = self.destination
            if dest_x != x or dest_y != y:
                if dest_x > x:
                    x += self.speed
                elif dest_x < x:
                    x -= self.speed
                if dest_y > y:
                    y += self.speed
                elif dest_y < y:
                    y -= self.speed
            self.rect.center = (x, y)
            if x == dest_x and y == dest_y:
                self.moving = False
