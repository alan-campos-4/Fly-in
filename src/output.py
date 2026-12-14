from blessed import Terminal
from typing import Any
from .models import Graph, Node, Edge


def apply_color(term: Terminal, name: str, color: str) -> Any:
    """Apply the corresponding color to the name of a node.

    Args:
        term:   the initialized Terminal class.
        name:   the string to apply the color to.
        color:  the color to apply.

    Returns:
        the name string with its corresponding color applied, or
            the name alone, if the node has no color.
    """

    def rainbow(term: Terminal, name: str) -> Any:
        """..."""

        colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
        result = []
        i = 0
        for letter in name:
            result.append(getattr(term, colors[i])(letter))
            i += 1
            if i == 6:
                i = 0
        return (''.join(result))

    if color == '':
        return name
    elif color == 'rainbow':
        return rainbow(term, name)
    else:
        try:
            return getattr(term, color)(name)
        except TypeError:
            return name


def full_display(g: Graph) -> None:

    t = Terminal()
    print("\nNodes")
    for i, n in g.nodes.items():
        print(f"{i}: {apply_color(t, n.name, n.color)} | max: {n.max_drones}")
    for i, e in g.edges.items():
        print(f"   {e.node_a}--{e.node_b} ({e.max_link_capacity})")
