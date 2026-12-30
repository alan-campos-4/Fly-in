from blessed import Terminal
from src import (Graph, apply_color, get_options, get_data_from_file)


def find_all_colors() -> list[str]:
    """..."""

    res = set()
    opts = get_options()
    for filename, _ in opts.values():
        try:
            g: Graph = get_data_from_file('maps/' + filename)
        except Exception as e:
            print(e)
        else:
            for n in g.nodes:
                res.add(n.color)
    print(f"{len(res)} colors found.")
    return list(res)


if __name__ == "__main__":
    t = Terminal()
    colors = find_all_colors()
    colors.sort()
    for n, c in zip(colors, colors):
        print(apply_color(t, n, c))
