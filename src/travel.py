from blessed import Terminal
from typing import Any
from .models import Graph, Node, Edge, Drone
from .errors import MovementError


def get_paths_id(g: Graph, n_paths: int, n_drones: int) -> list[int]:
    """Obtain a list of paths that will be assigned to the drones.
    The method will depend on the number of drones that need to travel
    the number of paths available.

    Args:
        g:          the Graph.
        paths:      the list of paths.
        n_paths:    the number of paths.
        n_drones:   the number of drones.

    Returns:
        a list of the index of which path will be for every drone.
    """

    def path_fill(paths_id: list[int],
                  spaces: list[int],
                  n_drones: int, n_paths: int) -> None:
        """Iterate through every drone and assign to it a path.
        The path to assign will change if it has its capacity filled,
        or if too many drones have been given it.

        An inital limit is established to ensure that drones do not
        clutter a small number of paths.

        Args:
            paths_id:     the ids of the paths that will be
                assigned to each drone.
        """
        assigned = [0] * n_paths
        total_space = sum(spaces)
        # rule of threes
        limit = [int(n_drones * s / total_space) for s in spaces]

        p_i = 0
        for d_i in range(n_drones):
            if assigned[p_i] >= limit[p_i]:
                p_i += 1
            if p_i < n_paths:
                paths_id[d_i] = p_i
                assigned[p_i] += 1
            else:
                p_i = 0
        # If after the first assignment loop there are drones without paths,
        # repeat the loop without a limit.
        p_i = 0
        for d_i in [i for i in range(n_drones) if paths_id[i] == -1]:
            if assigned[p_i] >= spaces[p_i]:
                p_i += 1
            if p_i < n_paths:
                paths_id[d_i] = p_i
                assigned[p_i] += 1
            else:
                p_i = 0

    paths_id = [-1] * n_drones
    if n_paths == 1:
        for i in range(n_drones):
            paths_id[i] = 0
    elif n_paths >= n_drones:
        for i in range(n_drones):
            paths_id[i] = i
    else:
        path_fill(paths_id, g.spaces, n_drones, n_paths)
    return paths_id


def find_edge_to_travel(edges: dict[int, Edge],
                        curr_node: int, next_node: int) -> int:
    """Return the index of the edge that connects the two nodes given."""
    for edge_ind, edge in edges.items():
        na = edge.node_a
        nb = edge.node_b
        if curr_node == na and next_node == nb:
            return edge_ind
        elif curr_node == nb and next_node == na:
            return edge_ind
    raise MovementError("No edge found")


def is_node_available(nodes: dict[int, Node], node: int) -> bool:
    """Return True is the node given has enough space to let another
    drone travel to it."""
    return nodes[node].max_drones - nodes[node].curr_drones > 0


def is_edge_traversable(edges: dict[int, Edge], edge: int) -> bool:
    """Return True if the edge given has enough capacity to let another
    drone travel through it."""
    return edges[edge].max_link_capacity - edges[edge].occupancy > 0


def try_to_move(d: Drone, nodes: dict[int, Node],
                edges: dict[int, Edge]) -> bool:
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


def display_drones(term: Terminal, drones: list[Drone], names: list[str],
                   colors: list[str]) -> None:
    """Print the drones that moved in this turn with their current node.
    If the node is located in an edge, print its previous and next nodes.

    Args:
        term:       the Terminal object.
        drones:     the drones that moved this turn.
        names:      the names of each node in the Graph.
        colors:     the colors of each node in the Graph.
    """

    def apply_color(term: Terminal, names: list[str], colors: list[str],
                    node: int) -> Any:
        """Apply the corresponding color to the name of a node.

        Args:
            node:   the index of the node to print with color.

        Returns:
            the name string with its corresponding color applied, or
                the name alone, if the node has no color.
        """
        try:
            return getattr(term, colors[node])(names[node])
        except Exception:
            return names[node]

    for d in drones:
        print(f"{d}-", end='')
        if d.curr_node != -1:
            print(apply_color(term, names, colors, d.curr_node), end='')
        else:
            print(apply_color(term, names, colors, d.prev_node), end='')
            print("--", end='')
            print(apply_color(term, names, colors, d.next_node), end='')
        print(" ", end='')
    print()


def travel(g: Graph, verbose: bool, hide: bool, multipath: bool
           ) -> tuple[int, int, int]:
    """Make the drones travel through the Graph following their assigned paths.

    Create the list of drones from the list of drone paths, depending on
    the value of the multipath flag.

    The movement follows turn scheduling. In every turn, each drone tries
    to move to its next node in its path. The drones that successfully move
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
    node_names = [n.name for n in nodes.values()]
    node_colors = [n.color for n in nodes.values()]

    # Set the start node with all drones in it.
    nodes[g.start].curr_drones = n_drones

    # Create the list of drones.
    if multipath:
        dp = get_paths_id(g, g.n_paths, n_drones)
    else:
        dp = [0] * n_drones
    drones = [Drone(ind=i, path=g.paths[dp[i]]) for i in range(n_drones)]
    if verbose:
        for i in range(n_drones):
            print(f"{drones[i]} will follow path {dp[i]}")
        print()

    if not hide:
        term = Terminal()
    t: int = 1
    moved_total: int = 0
    no_moves_count: int = 0
    delivered_count: int = 0
    while 1:
        moved = []
        for d in drones:
            if not d.delivered and try_to_move(d, nodes, edges):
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
    # Set the end node as empty, after all drones have finished.
    nodes[g.end].curr_drones = 0
    return t, moved_total, no_moves_count
