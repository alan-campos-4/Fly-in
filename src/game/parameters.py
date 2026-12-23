from pydantic import BaseModel, Field, model_validator
from typing_extensions import Self


class Parameters(BaseModel):
    """A series of parameters used in Pygame.

    Variables:
        screen_size:    the total size of the screen the game occurs in.
        screen_center:  the coordinates of the center of the screen.
        grid_size:      the size of the grid where nodes are placed.
        node_font_size: the size of the font used for node names.
        node_separator: the default space separating every node in the grid.
    """

    screen_size: tuple[int, int]
    screen_center: tuple[int, int] = Field(default=(0, 0))
    grid_size: tuple[int, int]
    node_font_size: int = Field(default=25)
    node_separator: int = Field(default=200)

    @model_validator(mode='after')
    def check_model(self) -> Self:
        self.screen_center = (int(self.screen_size[0] / 2),
                              int(self.screen_size[1] / 2))
        return self
