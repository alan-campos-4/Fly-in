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


def try_to_move(d: Drone, nodes: list[Node], edges: list[Edge]) -> bool:
    """
    Make a drone attempt to move to the next node in its path.

    Check if the next node has enough space, and if the edge that it will
    travel through has enough capacity for it. If so, then change the node's
    current position, and use previous_node and previous_edge to make the
    corresponding changes to the graph.

    The current and next nodes' occupancy changes within the turn.
    The edges are occupied by a drone for the duration of its turn, then freed
    when they move through a different one.

    Args:
        d:      the drone that will try to travel.
        nodes:  the graph's nodes.
        edges:  the graph's edges.

    Returns:
        True, if the drone has successfuly moved to the next node.

    Raises:
        MovementError:  if the drone cannot traverse through a restricted
            zone in 2 turns.
    """
    # print(f"  {d} will try to travel from {d.curr_node} to {d.next_node}")
    moved = False
    next_node_av = is_node_available(nodes, d.next_node)
    # If the drone is set to arrive to a restricted node this turn,
    # change the current node, occupy it and free the edge traversed.
    if d.in_transit:
        if not next_node_av:
            raise MovementError(f"{d} has been stuck in transit")
        d.move_to_next_node()
        nodes[d.curr_node].curr_drones += 1
        d.in_transit = False
        moved = True
    else:
        edge_to_travel = find_edge_to_travel(edges, d.curr_node, d.next_node)
        edge_to_travel_av = is_edge_traversable(edges, edge_to_travel)
        next_node_restricted = nodes[d.next_node].zone.value == 'restricted'
        # If the next node and the edge to travel are free,
        # or if the next node is restriced and the edge to travel has room,
        if (next_node_av and edge_to_travel_av) or (next_node_restricted
                                                    and edge_to_travel_av):
            # Occupy the new edge, and set it as the previous edge.
            edges[edge_to_travel].occupancy += 1
            d.prev_edge = edge_to_travel
            if next_node_restricted:
                # If the next node is a resctricted one,
                # set current node to -1, leave the previous node,
                # and mark the drone as in transit.
                d.prev_node = d.curr_node
                d.curr_node = -1
                nodes[d.prev_node].curr_drones -= 1
                d.in_transit = True
            else:
                # If the next node is not resctricted,
                # move to it, and occupy it.
                d.move_to_next_node()
                nodes[d.prev_node].curr_drones -= 1
                nodes[d.curr_node].curr_drones += 1
            moved = True
    # If the drone has sucessfully moved, return True
    if moved:
        # If the drone is not in transit, leave the occupied edge.
        if not d.in_transit:
            edges[d.prev_edge].occupancy -= 1
        return True
    return False


def change_course(d: Drone, g: Graph) -> bool:
    """Make a drone try to change course, i.e.: switch to a different path
    with more space for it.
    Randomly select an available path and check if the drone can switch
    to it in its current position.

    Args:
        d:  the Drone that will try to change course.
        g:  the Graph object.

    Returns:
        True, if the drone was able to change course.
    """
    alt_paths = [i for i in range(g.n_paths)]
    alt_paths.remove(d.path_ind)
    new_path_ind = random.choice(alt_paths)
    new_path = g.paths[new_path_ind]
    if (new_path[d.pos] == d.path[d.pos] and
            is_node_available(g.nodes, new_path[d.pos + 1])):
        # Update the drone's atrributes accordingly
        d.path = new_path
        d.path_ind = new_path_ind
        d.next_node = new_path[d.pos + 1]
        return True
    return False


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


def travel(g: Graph, hide: bool, verbose: bool) -> tuple[int, int, int]:
    """Make the drones travel through the Graph following their assigned paths.

    Create the list of drones from the list of drone paths, depending on
    the value of the multipath flag.

    The movement follows turn scheduling. In every turn, each drone tries
    to move to the next node in its path. The drones that successfully move
    are displayed in the output.

    Args:
        g:          the Graph object.
        hide:       if True, not display all the drones that move each turn.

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
    room_to_change = len(edges) >= len(nodes)

    # Set the start node with all drones in it.
    nodes[g.start].curr_drones = n_drones

    # Create the list of drones.
    drones = [Drone(ind=i, path=g.paths[0]) for i in range(n_drones)]

    if not hide:
        term = Terminal()
    t: int = 1
    moved_total: int = 0
    delivered_count: int = 0

    while 1:
        if verbose:
            print(f"Turn {t}")
        moved = []
        for d in drones:
            if not d.delivered:
                if try_to_move(d, nodes, edges):
                    moved.append(d)
                    moved_total += 1
                    if d.delivered:
                        delivered_count += 1
                elif room_to_change and change_course(d, g):
                    if verbose:
                        print(f"{d} changed course to path {d.path_ind}")
                    if try_to_move(d, nodes, edges):
                        moved.append(d)
                        moved_total += 1
                        if d.delivered:
                            delivered_count += 1
        if moved:
            if not hide:
                display_drones(term, moved, node_names, node_colors)
        else:
            raise MovementError("The drones are unable to move")
        if delivered_count == n_drones:
            break
        t += 1

    if verbose:
        followed = []
        for d in drones:
            followed.append(f"{d}: {d.path_ind}")
        print("Paths followed:", ", ".join(followed))
    return t, moved_total
