import numpy
from src.models import Node


def adjust_values(nodes: list[Node]) -> None:
    """Adjust the coordinates values in the nodes to ensure
    there are no negative values."""

    def change_direction(nodes: list[Node]) -> None:
        """In a Pygame surface, an increase in the y axis means downward,
        and viceversa. Changing the sign of the nodes' y values is necessary
        for accurate Graph representation.
        """
        for n in nodes:
            n.y = n.y * (-1)

    def adjust_dim(nodes: list[Node], p_values: list[int]) -> None:
        """If the minimum value found is lower than 0, apply the difference
        to all the coordinates."""

        min_val = min(p_values)
        if min_val < 0:
            diff = min_val * (-1)
            p_val_temp = [p + diff for p in p_values]
            for i in range(len(nodes)):
                nodes[i].y = p_val_temp[i]

    # Correct directions
    change_direction(nodes)
    # No negative values
    x_values = [n.x for n in nodes]
    y_values = [n.y for n in nodes]
    adjust_dim(nodes, x_values)
    adjust_dim(nodes, y_values)


def get_middle_point(p1: tuple[int, int], p2: tuple[int, int]
                     ) -> tuple[int, int]:
    """Find the middle point between two coordinates."""

    def difference(d: int) -> int:
        """Return middle point given the dimension."""
        return int(p1[d] + (p2[d] - p1[d])/2)

    return (difference(0), difference(1))


def get_node_positions(screen_size: int, grid_size: int) -> list[int]:
    """Create a list of coordinate positions where to place the nodes
    to be distributed across the screen.

    Args:
        screen_size:    the size of the screen in a dimension.
        grid_size:      the number of grid points to be placed
                            along the dimension.

    Returns:
        a list of equidistant positions across the dimension.
    """
    sep = 200
    center = int(screen_size / 2)
    # 2 node values will need 1 separation, 3 node values will need 2, etc.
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
