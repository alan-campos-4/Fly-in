from blessed import Terminal
from typing import Any
from .models import Graph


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


def full_display(g: Graph) -> None:
    """Display all the nodes in the Graph, applying colors."""
    t = Terminal()
    for i, n in enumerate(g.nodes):
        print(f"{i}: {apply_color(t, n.name, n.color)}  max: {n.max_drones}  "
              f"zone: {n.zone.value}")
    for edge in g.edges:
        node_a = g.nodes[edge.node_a]
        node_b = g.nodes[edge.node_b]
        print(f"  {apply_color(t, node_a.name, node_a.color)}-"
              f"{apply_color(t, node_b.name, node_b.color)}")
    print()
