from colorist import ColorHex
import matplotlib.colors as mcolors
from typing import TypeAlias
from .models import Graph, Drone


# The type hint for the CSS4_COLORS instance.
ColorDict: TypeAlias = dict[str, tuple[float, float, float] | str | str |
                            tuple[float, float, float, float] |
                            tuple[tuple[float, float, float] | str, float] |
                            tuple[tuple[float, float, float, float], float]]


def get_color_hex_dictionary() -> ColorDict:
    """Return a dictionary that contains different names of colors,
    and the corresponding hexadecimal code for that color."""
    return mcolors.CSS4_COLORS


def apply_color(hexdict: ColorDict, text: str, color: str) -> str:
    """Access the hexadecimal color value in the dictionary, and applies
    the color found to a given string to be displayed in the output.

    Args:
        hexdict:    a dictionary with the available colors.
        text:       the string to apply the color to.
        color:      the color to apply.

    Returns:
        the string with the given color applied, if the color is valid.
    """

    def color_text(hexdict: ColorDict, text: str, color: str) -> str:
        """Return the string with its color applied."""
        c_hex = ColorHex(str(hexdict[color]))
        return f"{c_hex}{text}{c_hex.OFF}"

    def rainbow(hexdict: ColorDict, text: str) -> str:
        """Return the string with each letter in a different color."""
        colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
        result = []
        i = 0
        for letter in text:
            result.append(color_text(hexdict, letter, colors[i]))
            i += 1
            if i == 6:
                i = 0
        return (''.join(result))

    if color == 'rainbow':
        return rainbow(hexdict, text)
    else:
        try:
            return color_text(hexdict, text, color)
        except KeyError:
            return text


def display_drones(hexdict: ColorDict, drones: list[Drone], names: list[str],
                   colors: list[str]) -> None:
    """Print the drones that moved in this turn with their current node.
    If the node is located in an edge, print its previous and next nodes.

    Args:
        hexdict:    a dictionary with the available colors.
        drones:     the drones that moved this turn.
        names:      the names of each node in the Graph.
        colors:     the colors of each node in the Graph.
    """
    for d in drones:
        print(f"{d}-", end='')
        if d.curr_node != -1:
            print(apply_color(hexdict, names[d.curr_node],
                              colors[d.curr_node]), end='')
        else:
            print(apply_color(hexdict, f"-{names[d.prev_node]}",
                              colors[d.prev_node]), end='')
            print(apply_color(hexdict, f"-{names[d.next_node]}",
                              colors[d.next_node]), end='')
        print(" ", end='')
    print()


def evaluate_map(optinum: int, turns: int) -> tuple[str, bool]:
    """Check if the number of turns taken in a Graph passes the test.
    The test is passed if the number of turns is equal to the optimum,
    or within a 25% range above it. Any other result is considered a fail.

    Args:
        optimum:	the optimal amount of turns for a Graph.
        turns:		the amount of turns taken in a Graph.

    Returns:
        a colored string and a boolean, True if the turns pass the test.
    """
    hexdict = get_color_hex_dictionary()
    if turns < optinum:
        return apply_color(hexdict, "Below Optimum", 'orange'), False
    elif turns == optinum:
        return apply_color(hexdict, "Full Marks", 'green'), True
    elif turns > optinum and turns <= int(optinum * 1.25):
        return apply_color(hexdict, "Pass", 'blue'), True
    else:
        return apply_color(hexdict, "Fail", 'red'), False


def display_nodes(g: Graph) -> None:
    """Display all the nodes in the Graph in the output."""
    print("Nodes:")
    hexdict = get_color_hex_dictionary()
    for i, n in enumerate(g.nodes):
        print(f"  {i}: {apply_color(hexdict, n.name, n.color)}  "
              f"max: {n.max_drones}  zone: {n.zone.value}")


def display_paths(g: Graph) -> None:
    """Display the paths found in the output."""
    print("Paths:")
    for i in range(g.n_paths):
        print("  (", end='')
        print(' -> '.join([f"{p}" for p in g.paths[i]]), end='')
        print(f")  Cost: {g.costs[i]}  Space: {g.spaces[i]}")


def display_drone_paths(drones: list[Drone]) -> None:
    """Display the paths taken by each drone in the output."""
    drone_paths: dict[str, list[str]] = {}
    for d in drones:
        # Remove all instances of -1 and duplicates.
        d_path = list(filter(lambda a: a != -1, d.turn_tracker))
        d_path = list(dict.fromkeys(d_path))
        path_str = str(d_path)
        if path_str not in drone_paths:
            drone_paths.update({path_str: []})
        drone_paths[path_str].append(str(d))
    print("Paths followed:")
    if len(drone_paths) == 1:
        print(f"All : {list(drone_paths.keys())[0]}")
    else:
        for p, d_l in drone_paths.items():
            print("  ", ", ".join([d for d in d_l]), ":", p)
