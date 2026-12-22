from blessed import Terminal
from typing import Any
from .models import Graph, Drone


def apply_color(term: Terminal, name: str, color: str) -> Any:
    """Apply color to a given string to be displayed in the output.

    Args:
        term:   the initialized Terminal object.
        name:   the string to apply the color to.
        color:  the color to apply.

    Returns:
        the name string with the given color applied, if it is not empty.
    """

    def rainbow(term: Terminal, name: str) -> Any:
        """Return the string with each letter in a different color."""
        colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
        result = []
        i = 0
        for letter in name:
            result.append(getattr(term, colors[i])(letter))
            i += 1
            if i == 6:
                i = 0
        return (''.join(result))

    if color == 'rainbow':
        return rainbow(term, name)
    else:
        try:
            return getattr(term, color)(name)
        except TypeError:
            return name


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


def display_drone_paths(drones: list[Drone]) -> None:
    """Display the path taken by each drone in the output."""
    drone_paths: dict[str, list[str]] = {}
    for d in drones:
        drone_paths.update({str(d.path_f): []})
    for d in drones:
        drone_paths[str(d.path_f)].append(str(d))
    print("Paths followed:")
    if len(drone_paths) == 1:
        print(f"All : {list(drone_paths.keys())[0]}")
    else:
        for p, d_l in drone_paths.items():
            print(", ".join([d for d in d_l]), ":", p)


def evaluate_map(optinum: int, turns: int) -> tuple[Any, bool]:
    """Check if the number of turns taken in a Graph passes the test.
    The test is passed if the number of turns is equal to the optimum,
    or within a 25% range above it. Any other result is considered a fail.

    Args:
        optimum:	the optimal amount of turns for a Graph.
        turns:		the amount of turns taken in a Graph.

    Returns:
        a colored string and a boolean, True if the turns pass the test.
    """
    t = Terminal()
    if turns < optinum:
        return t.orange("Below Optimum"), False
    elif turns == optinum:
        return t.green("Full Marks"), True
    elif turns > optinum and turns <= int(optinum * 1.25):
        return t.blue("Pass"), True
    else:
        return t.red("Fail"), False


def display_graph(g: Graph) -> None:
    """Display all the nodes and edges in the Graph, applying colors."""
    t = Terminal()
    for i, n in enumerate(g.nodes):
        print(f"{i}: {apply_color(t, n.name, n.color)}  "
              f"max: {n.max_drones}  zone: {n.zone.value}")
    for edge in g.edges:
        node_a = g.nodes[edge.node_a]
        node_b = g.nodes[edge.node_b]
        print(f"  {apply_color(t, node_a.name, node_a.color)} - "
              f"{apply_color(t, node_b.name, node_b.color)}")
    print()


def display_paths(g: Graph) -> None:
    """Display the paths in the output."""
    print("Paths: ")
    for i in range(g.n_paths):
        print("(", end='')
        print(' -> '.join([f"{g.nodes[p].name} "
                           f"[{g.nodes[p].max_drones}]"
                           for p in g.paths[i]]), end='')
        print(")")
        print(f"  Len: {len(g.paths[i])}  "
              f"Cost: {g.costs[i]}  Space: {g.spaces[i]}")
