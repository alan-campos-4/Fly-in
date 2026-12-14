#!/usr/bin/python3

import argparse
import time
import traceback
from src import (
    Graph, ParserError, StageException,
    get_options, check_optimum, get_data_from_file, find_paths,
    travel, full_display
)


def arguments() -> argparse.Namespace:
    """Parse the arguments received through the command line.

    - map_file:     select one map file by inputting its index.
    - all:          select all map files.
    - verbose:      display more information and the time taken
                        between operations.
    - multipath:    distribute the drones across paths, True by default.
    - hide_drones:  hide the movement of drones each turn.
    - compare:      compare a map file with multipath True and False.
    - visual:       display the graph.
    """
    parser = argparse.ArgumentParser()
    map_group = parser.add_mutually_exclusive_group()
    map_group.add_argument("-m", "--map-file", nargs='?')
    map_group.add_argument("-a", "--all", action='store_true')
    output_group = parser.add_mutually_exclusive_group()
    output_group.add_argument("-v", "--verbose", action='store_true')
    output_group.add_argument("--show-paths", action='store_true')
    parser.add_argument("-g", "--full-graph", action='store_true')
    path_group = parser.add_mutually_exclusive_group()
    path_group.add_argument("--multipath", action='store_false')
    path_group.add_argument("-c", "--compare", action='store_true')
    parser.add_argument("--hide-drones", action='store_true')
    parser.add_argument("-e", "--evaluate", action='store_true')
    parser.add_argument("--visual", action='store_true')
    return parser.parse_args()


def option_menu(options: dict[int, str], map_file: str) -> str | None:
    """Return the selected map file. If not received by parameter,
    display all possibles files in the output.

    Args:
        options:    all the available map files.
        map_file:   the map_file command line argument.

    Returns:
        the name of the selected file, or None.
    """
    opt: int = -1
    if map_file:
        try:
            opt = int(map_file)
        except ValueError:
            return map_file
    else:
        for key, name in options.items():
            print(f" {key} - {name}")
        opt_str: str = input("Select an option: ")
        try:
            opt = int(opt_str)
        except ValueError:
            pass
    if opt in options:
        return options[opt]
    else:
        print("Option not available.")
    return None


def time_passed(msg: str, prev_time: float) -> float:
    """Return the time passed and display a message."""
    curr_time = time.time()
    print(f"{msg} done in {(curr_time - prev_time):.6f} seconds")
    return curr_time


def main(args: argparse.Namespace, map_file: str) -> None:
    """The main function. Runs the program for a given file."""

    def drone_movement(g: Graph, verbose: bool,
                       args, mp: bool) -> None:
        """Initiates the drone movement within the Graph.

        Args:
            g:          the Graph object.
            verbose:    the verbose flag.
            hide:       the hide_drones flag.
            mp:         the multipath flag.
            eval:       the evaluate flag.
        """
        turns, total, miss = travel(g, verbose, args.hide_drones, mp)
        if verbose:
            print(f"Total turns: {turns}")
            print(f"Average moves per turn: {(total / turns):.4f}")
            print(f"Turns with no movement: {miss}")
        else:
            print(f"{turns} turns")
        if args.evaluate:
            check_optimum(optimum, turns)

    filename: str = './maps/' + map_file
    verbose: bool = args.verbose
    try:
        if verbose:
            print(f"Map file: {filename}")
            curr_time = time.time()
        g: Graph = get_data_from_file(filename)
        if args.full_graph:
            full_display(g)
        if verbose:
            curr_time = time_passed("Graph creation", curr_time)
        find_paths(g, verbose)
        if args.show_paths:
            g.print_paths()
        elif verbose:
            curr_time = time_passed("Path finding", curr_time)
            g.print_paths()
        if args.compare:
            print("Single path:")
            drone_movement(g, verbose, args, False)
            print("Multiple paths:")
            drone_movement(g, verbose, args, True)
        else:
            drone_movement(g, verbose, args, args.multipath)
        if verbose:
            curr_time = time_passed("Movement", curr_time)
        if args.visual:
            g.visualize()
    except (ParserError, StageException) as e:
        print(e)
    except OSError as e:
        msg = str(e).split(']')[1].strip()
        print(f"An error occured: {msg}.")


if __name__ == "__main__":
    options = get_options()
    args = arguments()
    try:
        if args.all:
            for map_file, optimum in options.values():
                print(f"====== Map {map_file} ======")
                main(args, map_file)
                print()
        else:
            mapfile_opt = option_menu(options, args.map_file)
            if mapfile_opt:
                main(args, mapfile_opt)
    except KeyboardInterrupt:
        print("\nProgram interrupted.")
    except Exception:
        print("An unknown error occured.")
        print(traceback.format_exc())
