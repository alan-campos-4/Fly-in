from blessed import Terminal
from typing import Any
from .models import Graph


def apply_color(term: Terminal, name: str, color: str) -> Any:
    """Apply color to a given string to be displayed in the output.

    The getattr function makes a custom call to the Terminal object,
    e.g.: if `color` is 'red', the call getattr(term, color)(name) will become
    term.red(name), and will return the `string` with red text.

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


def check_optimum(optinum: int, turns: int) -> Any:
    """Check if the number of turns taken in a Graph is optimal,
    or within the acceptable range.

    Args:
        optimum:	the optimal amount of turns for a Graph.
        turns:		the amount of turns taken in a Graph.

    Returns:
        a colored string comparing the turns with the optimum.
    """
    t = Terminal()
    if turns < optinum:
        res = t.red("Under Optimum")
    elif turns == optinum:
        res = t.green("Full Marks")
    elif turns > optinum and turns <= int(optinum * 1.25):
        res = t.blue("Pass")
    else:
        res = t.red("Fail")
    return res


def full_display(g: Graph) -> None:
    """Display all the nodes in the Graph, applying colors."""
    t = Terminal()
    for i, n in enumerate(g.nodes):
        print(f"{i}: {apply_color(t, n.name, n.color)}  max: {n.max_drones}  "
              f"zone: {n.zone.value}")
    print()
