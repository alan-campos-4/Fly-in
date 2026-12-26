import numpy
from src.models import Node
from .parameters import Parameters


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


def get_middle_point(p1: tuple[int, int], p2: tuple[int, int]
                     ) -> tuple[int, int]:
    """Find the middle point between two coordinates."""

    def difference(d: int):
        """Return middle point given the dimension."""
        return (p1[d] + (p2[d] - p1[d])/2)

    return int(difference(0)), int(difference(1))


def get_node_positions(screen_size: int, grid_size: int) -> list[int]:
    """Create a list of coordinate positions where to place the nodes
    to be distributed across the screen.

    Args:
        p:          the Parameters object.
        dimension:  the dimension being measured (0 for x, 1 for y).

    Returns:
        a list of equidistant positions across the dimension.
    """

    # 2 node values will need 1 separation, 3 node values will need 2, etc.
    sep = 200
    center = int(screen_size / 2)
    sep_count = grid_size - 1
    draw_space = sep * sep_count
    while draw_space > screen_size:
        sep -= 10
        draw_space = sep * sep_count
    start = int(center - (draw_space / 2))
    end = int(center + (draw_space / 2))

    return list(numpy.linspace(start, end, grid_size))


def transform_radius(range_x: int, range_y: int) -> int:
    """..."""
    if range_x > 15 or range_y > 15:
        return 20
    else:
        return 50
