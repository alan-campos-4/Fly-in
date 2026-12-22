from blessed import Terminal
from pydantic import ValidationError
from .models import Graph, Node, Edge, Drone
from .errors import MovementError, ErrorMessage
from .output import display_drone_paths, display_drones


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

    Args:
        d:  the Drone that will try to change course.
        g:  the Graph object.

    Returns:
        True, if the drone was able to change course.
    """
    new_path_ind = d.path_ind + 1
    if new_path_ind == g.n_paths:
        new_path_ind = 0
    new_path = g.paths[new_path_ind]
    # If the node is the same at the current position in both paths
    # and the next node in the new path is available
    if (new_path[d.pos] == d.path[d.pos] and
            is_node_available(g.nodes, new_path[d.pos + 1])):
        # Update the drone's atrributes accordingly
        d.path = new_path
        d.path_ind = new_path_ind
        d.next_node = new_path[d.pos + 1]
        return True
    return False


def travel(g: Graph, drones: list[Drone], hide: bool) -> int:
    """Make the drones travel through the Graph.

    In every turn, each drone checks if can move of can switch paths and
    tries to move to the next node in its path.
    The drones that successfully move are displayed in the output.

    Args:
        g:      the Graph object.
        drones: the Drones that will travel through the Graph.     
        hide:   if True, not display all the drones that move each turn.

    Returns:
        the number of turns taken and the total amount movements made.

    Raises:
        MovementError:  if the drones cannot move, or occupy the wrong zones.
    """
    nodes = g.nodes
    edges = g.edges
    n_drones = g.nb_drones
    node_names = [n.name for n in nodes]
    node_colors = [n.color for n in nodes]
    room_to_change = g.n_paths > 1

    if not hide:
        term = Terminal()
    turn: int = 0
    delivered_count: int = 0

    # Set the start node with all drones in it.
    nodes[g.start].curr_drones = n_drones

    while delivered_count < n_drones:
        turn += 1
        moved = []
        for d in drones:
            drone_moved = False
            if not d.delivered:
                if try_to_move(d, nodes, edges):
                    drone_moved = True
                elif room_to_change and change_course(d, g):
                    if try_to_move(d, nodes, edges):
                        drone_moved = True
                if drone_moved:
                    moved.append(d)
                    if d.delivered:
                        delivered_count += 1
            d.update_turn_tracker(turn)
        if moved:
            if not hide:
                display_drones(term, moved, node_names, node_colors)
        else:
            raise MovementError("The drones are unable to move")
        for n in nodes:
            if n.curr_drones > n.max_drones:
                raise MovementError("The occupancy rules have been broken")

    return turn
