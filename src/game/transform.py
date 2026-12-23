import numpy
from src import Node


def adjust_values(nodes: list[Node]):
    """Adjust the coordinates values in the nodes to ensure
    there are no negative values."""

    def adjust_dim(nodes: list[Node], p_values: list[int]):
        """If the minimum value found is lower than 0, apply the difference
        to all the coordinates."""

        min_val = min(p_values)
        if min_val < 0:
            diff = min_val * (-1)
            p_val_temp = [p + diff for p in p_values]
            for i in range(len(nodes)):
                nodes[i].y = p_val_temp[i]  

    x_values = [n.x for n in nodes]
    y_values = [n.y for n in nodes]
    adjust_dim(nodes, x_values) 
    adjust_dim(nodes, y_values) 


def transform_positions(screen_size: int, center_pos: int,
                        set_size: int) -> list[int]:
    """Transform the position values for nodes to match the sep_size of
    a dimension (x or y), i.e.: to distribute them across the screen.

    Args:
        screen_size:    the sep_size of the dimension.
        center_pos:	    the center position of the dimension.
        set_size:       the range of unique position values.

    Returns:
        the positions values updated to be equally distributed
            across the dimension.
    """

    def get_equidistant_pos(p1: int, p2: int, parts: int):
        """Return a series of equidistant positions between two points,
        divided in parts.

        Args:
            p1:     the starting position.
            p2:     the final position.
            parts:  the parts the distance is divided into.
        """
        return list(numpy.linspace(p1, p2, parts))

    # 2 node values will need 1 separation, 3 node values will need 2, etc.
    sep_size = set_size - 1

    separate = 200
    draw_space = separate * sep_size
    start = int(center_pos - (draw_space / 2))
    end = int(center_pos + (draw_space / 2))
    while start < 0 or end > screen_size:
        separate -= 10
        draw_space = separate * sep_size
        start = int(center_pos - (draw_space / 2))
        end = int(center_pos + (draw_space / 2))

    return get_equidistant_pos(start, end, set_size)


def transform_radius(range_x: int, range_y: int) -> int:
    """..."""
    if range_x > 15 or range_y > 15:
        return 20
    else:
        return 50
