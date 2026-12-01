#!/usr/bin/python3

import argparse
import time
import traceback
from src import (
    Graph, ParserError, StageException,
    get_data_from_file, find_paths, create_drones, travel
)


def arguments() -> argparse.Namespace:
    """Parse the arguments received through the command line.

    - map_file:     select one map file by inputting its index.
    - all:          select all map files.
    - log:          display more information and the time taken
                        between operations.
    - multipath:    distribute the drones across paths, True by default.
    - show_drones:  display the movement of drones each turn, True by default.
    - compare:      compare a map file with multipath True and False.
    - visual:       display the graph. 
    """
    parser = argparse.ArgumentParser()
    command_group = parser.add_mutually_exclusive_group()
    command_group.add_argument('--map_file', nargs='?')
    command_group.add_argument('--all', action=argparse.BooleanOptionalAction)
    parser.add_argument("--multipath", action=argparse.BooleanOptionalAction,
                        default=True)
    parser.add_argument("--show_drones", action=argparse.BooleanOptionalAction,
                        default=True)
    parser.add_argument("--log", action=argparse.BooleanOptionalAction)
    parser.add_argument("--compare", action=argparse.BooleanOptionalAction)
    parser.add_argument("--visual", action=argparse.BooleanOptionalAction)
    return parser.parse_args()


def get_options() -> dict[int, str]:
    return {
        0: "easy/01_linear_path.txt",
        1: "easy/02_simple_fork.txt",
        2: "easy/03_basic_capacity.txt",
        3: "medium/01_dead_end_trap.txt",
        4: "medium/02_circular_loop.txt",
        5: "medium/03_priority_puzzle.txt",
        6: "hard/01_maze_nightmare.txt",
        7: "hard/02_capacity_hell.txt",
        8: "hard/03_ultimate_challenge.txt",
        9: "challenger/01_the_impossible_dream.txt",
        10: "test.txt"
    }


def option_menu(options: dict[int, str], map_file: int) -> str | None:
    """Return the selected map file. If not received by parameter,
    display all possibles files in the output.

    Args:
        options:    all the available map files.
        map_file:   the map file argument.

    Returns:
        the name of the selected file, or None.
    """
    opt: int
    try:
        if map_file:
            opt = int(map_file)
        else:
            for key, name in options.items():
                print(f" {key} - {name}")
            opt_str: str = input("Select an option: ")
            opt = int(opt_str)
    except ValueError:
        print("Invalid input.")
    else:
        if opt in options:
            return options[opt]
        else:
            print("Option not available.")
    return None


def get_path(map_file: str | None) -> str:
    """Turns the map filename into a usable path."""
    if not map_file:
        raise FileNotFoundError("No file was selected.")
    return './maps/' + map_file


def time_passed(msg: str, prev_time: float) -> float:
    """Return the time passed and display a message."""
    curr_time = time.time()
    print(f"{msg} done in {(curr_time - prev_time):.6f} seconds")
    return curr_time


def main(args: argparse.Namespace, filename: str) -> None:
    """The main function. Runs the program for a given file."""

    def drone_movement(g: Graph, args: argparse.Namespace, mp: bool) -> None:
        """Initiates the drone movement within the Graph.

        Args:
            g:      the Graph object.
            args:   the command line arguments.
            mo:     the multipath flag.
        """
        drones = create_drones(g, mp)
        turns, total, miss = travel(g, drones, args.show_drones)
        if args.log:
            print(f"Total turns: {turns}")
            print(f"Average moves per turn: {(total / turns):.4f}")
            print(f"Turns with no movement: {miss}")
        else:
            print(f"{turns} turns")

    try:
        if args.log:
            print(f"Map file: {filename}")
            curr_time = time.time()
        g: Graph = get_data_from_file(filename)
        if args.log:
            curr_time = time_passed("Graph creation", curr_time)
        find_paths(g)
        if args.log:
            curr_time = time_passed("Path finding", curr_time)
            g.print_paths()
        if args.compare:
            drone_movement(g, args, False)
            drone_movement(g, args, True)
        else:
            drone_movement(g, args, args.multipath)
        if args.log:
            curr_time = time_passed("Movement", curr_time)
        if args.visual:
            g.visualize()
    except (ParserError, StageException) as e:
        print(e.get_message())


if __name__ == "__main__":
    args = arguments()
    options = get_options()
    try:
        if args.all:
            for index, f in options.items():
                filename = get_path(f)
                print(f"\n\n===== Map {index} =====")
                main(args, filename)
        else:
            fi = option_menu(options, args.map_file)
            filename = get_path(fi)
            main(args, filename)
    except OSError as e:
        msg = str(e).split(':')[0].split(']')[1].strip()
        print(f"An error occured with the file '{filename}': {msg}.")
    except KeyboardInterrupt:
        print("\nProgram interrupted.")
    except Exception:
        print("An unknown error occured.")
        print(traceback.format_exc())
