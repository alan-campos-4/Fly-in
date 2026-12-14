from collections import deque
from typing import Deque
import random
from .models import Graph, Edge
from .errors import PathFindingError


def bfs(adj_list: list[set[int]], zone_values: list[str],
        start: int, size: int) -> tuple[list[int], list[float]]:
    """Iterate through the graph to find the distance between the nodes
    and the parent of each node applying the Breadth First Search algorithm.

    Args:
        adj_list:   the adjacency list of the graph.
        start:      the index of start node.
        size:       the number of nodes in the graph.

    Returns:
        parent: a list containing the parent of each node.
        dist:   a list containing the distance of each node to the start.
    """
    parent = [-1] * size
    dist = [1e9] * size
    dist[start] = 0
    q: Deque[int] = deque()
    q.append(start)
    # Iterate till the queue is not empty
    while q:
        # Pop the node at the front of the queue
        node = q.popleft()
        # Explore all the neighbors of the current node
        for neighbor in adj_list[node]:
            # Check if the neighboring node is not visited
            if (dist[neighbor] == 1e9):
                # Mark the current node as the parent of
                # the neighboring node
                parent[neighbor] = node
                # Mark the distance of the neighboring
                # node as distance of the current node + 1
                dist[neighbor] = dist[node] + 1
                # Insert the neighboring node to the queue
                q.append(neighbor)
            # If it has been visited,
            # check if the neighboring node is a priority node,
            # and is not already the parent of this node.
            elif (zone_values[neighbor] == 'priority'
                    and parent[neighbor] != node):
                # Set the neihboring node as the parent of the current node
                parent[node] = neighbor
    return parent, dist


def shortest_distance(adj_list: list[set[int]], zone_values: list[str],
                      start: int, end: int, size: int, verbose: bool
                      ) -> tuple[tuple[int, ...], int]:
    """Create a list of nodes indexes describing the shortest distance
    from start to the end nodes given.

    Args:
        adj_list:   the adjancency list of the graph.
        start:      the index of the start node.
        end:        the index of the destination node.
        size:       the number of nodes in the graph.

    Returns:
        all the nodes comprising the shortest path between the start
            end nodes, and its length.

    Raises:
        PathFindingError:   if end node could not be reached.
    """
    parent, dist = bfs(adj_list, zone_values, start, size)
    """
    if verbose:
        print("        ", end='')
        print('  '.join([f"{a:02}" for a in range(size)]))
        print("Parent: ", end='')
        print(', '.join([f"{a:02}" for a in parent]))
        print("dist:   ", end='')
        print(', '.join([f"{a:02}" for a in dist]))
    """
    if dist[end] == 1e9:
        raise PathFindingError(
            "The start and end nodes could not be connected to each other"
        )
    path = []
    current_node = end
    path.append(end)
    i = 1
    while parent[current_node] != -1 and i < size + 1:
        path.append(parent[current_node])
        current_node = parent[current_node]
        i += 1
    path.reverse()
    return tuple(path), i


def get_adjacency_list(edges: dict[int, Edge], size: int,
                       zone_values: list[str]) -> list[set[int]]:
    """Return the adjacency list based on the nodes and edges of the graph.
    The nodes marked as 'blocked' are ignored.

    Args:
        edges:          the graph's edges.
        size:           the number of node in the graph
        zone_values:    the zone types of every node in the graph.

    Return:
        the adjacency list of the graph, a list of sets where
            each element of the primary list represents a node,
            and each set is the neighbors of that node.
    """
    adl: list[set[int]] = [set() for _ in range(size)]
    for edge in edges.values():
        zone_a = zone_values[edge.node_a]
        zone_b = zone_values[edge.node_b]
        if zone_a != 'blocked' and zone_b != 'blocked':
            adl[edge.node_a].add(edge.node_b)
            adl[edge.node_b].add(edge.node_a)
    return adl


def check_edge_remove(adj_list: list[set[int]], zone_values: list[str],
                      start: int, end: int, size: int
                      ) -> set[tuple[int, int]]:
    """Find any node in the adjancency list with removable edges.

    In order for a path to be made between any two nodes, there must be
    a minimum amount of edges (1 for the start and end, and 2 for the rest).
    All other edges are considered to be removable.

    Args:
        adj_list:   the adjacency list of the Graph.
        start:      the Graph's start node.
        end:        the Graph's end node.
        size:       the number of nodes in the Graph.

    Returns:
        a set containing edges, as tuples of two integers, that can be removed.
    """
    removable = set()
    # For every node represented in the adjacency list
    for i in range(size):
        neighbors = adj_list[i]
        # if it is a regular node with more than 2 neighbors,
        # or it is the start or end node and has more than 3 neighbors,
        if (((i == start or i == end) and len(neighbors) > 1)
                or len(neighbors) > 2):
            # and the neighbor has more than one edge,
            for n in neighbors:
                if len(adj_list[n]) > 1:
                    # then the edge is considered removable.
                    removable.add((i, n))
    return removable


def find_paths(g: Graph, verbose: bool) -> None:
    """
    Find the shortest path between the start and end nodes. Then, it will try
    to find alternate paths. All the paths will be saved in the Graph.

    If a graph is found to have removable edges, then it will enter a loop.
    This loops temporarily removes an edge from the adjancency list,
    and tries to find a new path with the altered list. Then it starts
    again with a different edge.
    Once all possible removable edges have been tried, the loop ends.

    Raises:
        PathFindingError:   if the Graph is not solvable.
    """
    zone_values = [n.zone.value for n in g.nodes.values()]
    start = g.start
    end = g.end
    size = len(g.nodes)
    adj_list = get_adjacency_list(g.edges, size, zone_values)
    path, path_l = shortest_distance(adj_list, zone_values, start, end,
                                     size, verbose)
    g.add_path(path, path_l)

    removable_edges = check_edge_remove(adj_list, zone_values, start, end,
                                        size)
    if verbose:
        print(f"Removable: {removable_edges}")
    while removable_edges:
        # At the start of the loop, randomly select an edge as both
        # its nodes, and remove them from the adj_list.
        node_a, node_b = random.choice(list(removable_edges))
        adj_list[node_a].remove(node_b)
        adj_list[node_b].remove(node_a)
        # Try to find a new path with the reduced adj_list.
        # If the path is solvable and not redundant,
        # add it to the valid paths.
        try:
            new_path, npl = shortest_distance(adj_list, zone_values,
                                              start, end, size, False)
            if new_path not in g.paths and npl <= size:
                g.add_path(new_path, npl)
        except PathFindingError:
            pass
        # After checking if the new path is possible,
        # restore the adj_list to its previous state.
        adj_list[node_a].add(node_b)
        adj_list[node_b].add(node_a)
        # Remove the pair used.
        # If there are no more edges, the loop ends.
        removable_edges.remove((node_a, node_b))
    g.sort_paths()
    g.clean_paths()
