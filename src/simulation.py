from blessed import Terminal
import random
from .models import Graph, Node, Edge, Drone
from .errors import MovementError
from .output import apply_color


def find_edge_to_travel(edges: list[Edge],
                        curr_node: int, next_node: int) -> int:
    """Return the index of the edge that connects the two nodes given."""
    for ind, edge in enumerate(edges):
        na = edge.node_a
        nb = edge.node_b
        if curr_node == na and next_node == nb:
            return ind
        elif curr_node == nb and next_node == na:
            return ind
    raise MovementError("No edge found")


def is_node_available(nodes: list[Node], node: int) -> bool:
    """Return True is the node given has enough space to let another
    drone travel to it."""
    return nodes[node].max_drones - nodes[node].curr_drones > 0


def is_edge_traversable(edges: list[Edge], edge: int) -> bool:
    """Return True if the edge given has enough capacity to let another
    drone travel through it."""
    return edges[edge].max_link_capacity - edges[edge].occupancy > 0


def display_drones(term: Terminal, drones: list[Drone], names: list[str],
                   colors: list[str]) -> None:
    """Print the drones that moved in this turn with their current node.
    If the node is located in an edge, print its previous and next nodes.

    Args:
        term:       the initialized Terminal object.
        drones:     the drones that moved this turn.
        names:      the names of each node in the Graph.
        colors:     the colors of each node in the Graph.
    """
    for d in drones:
        print(f"{d}-", end='')
        if d.curr_node != -1:
            print(apply_color(term, names[d.curr_node],
                              colors[d.curr_node]), end='')
        else:
            print(apply_color(term, f"-{names[d.prev_node]}",
                              colors[d.prev_node]), end='')
            print(apply_color(term, f"-{names[d.next_node]}",
                              colors[d.next_node]), end='')
        print(" ", end='')
    print()


def build_path(d, path, nodes, edges) -> tuple[int, ...]:
	new_path = []
	new_path.append(path[0])
	for i in range(1, len(path) - 1):
		if is_node_available[i]:
			new_path.append(i)
	return new_path


def travel(g: Graph, verbose: bool, hide: bool, multipath: bool
           ) -> tuple[int, int, int]:
    """Make the drones travel through the Graph following their assigned paths.

    Create the list of drones from the list of drone paths, depending on
    the value of the multipath flag.

    The movement follows turn scheduling. In every turn, each drone tries
    to move to the next node in its path. The drones that successfully move
    are displayed in the output.

    Args:
        g:          the Graph object.
        verbose:    if True, display each drone's assigned path.
        hide:       if True, not display all the drones that move each turn.
        multipath:  if True, distribute drones across paths.

    Returns:
        the number of turns taken, the total amount movements made,
            and the amount of turns in which no drone moved.

    Raises:
        MovementError:  if the drones cannot move for several turns.
    """
    nodes = g.nodes
    edges = g.edges
    n_drones = g.nb_drones
    node_names = [n.name for n in nodes]
    node_colors = [n.color for n in nodes]

    # Set the start node with all drones in it.
    nodes[g.start].curr_drones = n_drones

    # Create the list of drones.
    drones = [Drone(ind=i, path=g.paths[0]) for i in range(n_drones)]

    for d in drones:
        build_path(d, g.paths[0], nodes, edges)
    # Set the end node as empty, after all drones have finished.
    nodes[g.end].curr_drones = 0
    return t, moved_total
