import sys
from blessed import Terminal
from src import (
    Graph, Drone, get_options, get_data_from_file, find_paths,
    display_drones, apply_color
)


def display_drones_alt(term, drones, nodes) -> None:
    for d in drones:
        print(f"{d}-", end='')
        if d.curr_node != -1:
            print(apply_color(term, nodes[d.curr_node].name,
                              nodes[d.curr_node].color), end='')
        else:
            print(apply_color(term, nodes[d.prev_node].name,
                              nodes[d.prev_node].color), end='')
            print("--", end='')
            print(apply_color(term, nodes[d.next_node].name,
                              nodes[d.next_node].color), end='')
        print(" ", end='')
    print()


if __name__ == "__main__":
    t = Terminal()
    opts = get_options()
    g: Graph = get_data_from_file('maps/' + opts[9])
    find_paths(g, False)
    drones = [Drone(ind=i, path=g.paths[0]) for i in range(g.nb_drones)]

    if sys.argv[1] == "1":
        node_names = [n.name for n in g.nodes.values()]
        node_colors = [n.color for n in g.nodes.values()]
        display_drones(t, drones, node_names, node_colors)
    else:
        display_drones_alt(t, drones, g.nodes)
