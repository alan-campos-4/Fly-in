from pydantic import BaseModel, Field, model_validator
from typing_extensions import Self


class Drone(BaseModel):
    """A drone that will travel through the graph.

    Variables:
        ind:        the index of this drone.
        path:       the path this drone will is trying to go follow.
        path_ind:   the index of the path this drone is trying to follow.
        path_f:     the path followed by the drone during traversal.
        pos:        the position of this drone within its path.
        curr_node:  the index of the node this drone is located at.
        next_node:  the index of the node this drone will try to move
                        in the next turn.
        prev_node:  the index of the node this drone was located at
                        in the previous turn.
        prev_edge:  the index of the edge this drone went through
                        in the previous turn.
        delivered:  True if this drone has arrived at the end node.
        in_transit: True if this drone is traversing a restricted zone.
        on_track:   True if this drone is following its path.
        turn_tracker:   all the positions of this drone on each turn
                            during traversal.
    """
    ind: int
    path: tuple[int, ...]
    path_ind: int = Field(default=0)
    path_f: list[int] = []
    pos: int = Field(default=0)
    curr_node: int = Field(default=-1)
    next_node: int = Field(default=-1)
    prev_node: int = Field(default=-1)
    prev_edge: int = Field(default=-1)
    delivered: bool = Field(default=False)
    in_transit: bool = Field(default=False)
    on_track: bool = Field(default=False)
    turn_tracker: list[tuple[int, int]] = []

    def __str__(self) -> str:
        """Return the drone identifier string."""
        return f"D{self.ind + 1}"

    @model_validator(mode='after')
    def check_model(self) -> Self:
        """Obtain the current and next nodes from the path."""
        if len(self.path) < 2:
            raise ValueError("The path is too short")
        self.curr_node = self.path[self.pos]
        self.next_node = self.path[self.pos + 1]
        self.path_f.append(self.curr_node)
        self.update_turn_tracker(0)
        return self

    def move_to_next_node(self) -> None:
        """Move this drone to the next node and change its variables
        accordingly. Set the drone as delivered if necessary.
        """
        self.pos += 1
        # During transit, curr_node is set to -1, so prev_node is not updated.
        if not self.in_transit:
            self.prev_node = self.curr_node
        # Move to the next node.
        self.curr_node = self.next_node
        # If the node arrived is the end, mark as delivered.
        if self.curr_node == self.path[-1]:
            self.delivered = True
        # Set the next node in the path, or -1 if it has reached the end.
        if self.pos + 1 >= len(self.path):
            self.next_node = -1
        else:
            self.next_node = self.path[self.pos + 1]
        self.path_f.append(self.curr_node)

    def update_turn_tracker(self, turn: int) -> None:
        """Add the current state of the drone to the turn_tracker.
        This information may be displayed or used by Pygame."""
        self.turn_tracker.append((turn, self.curr_node))


def create_drones(path: tuple[int, ...], size: int) -> list[Drone]:
    """Create a list of drones based on the Graph's data."""
    return [Drone(ind=i, path=path) for i in range(size)]
