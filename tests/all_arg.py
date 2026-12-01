import argparse


def arguments(keys: set[int]) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    command_group = parser.add_mutually_exclusive_group()
    command_group.add_argument('--run', help='run it', nargs='?')
    command_group.add_argument('--stop', help='stop it', nargs='?')
    return parser.parse_args()


def get_options() -> dict[int, str]:
    return {
        '0': "easy/01_linear_path.txt",
        '1': "easy/02_simple_fork.txt",
        '2': "easy/03_basic_capacity.txt",
        '3': "medium/01_dead_end_trap.txt",
        '4': "medium/02_circular_loop.txt",
        '5': "medium/03_priority_puzzle.txt",
        '6': "hard/01_maze_nightmare.txt",
        '7': "hard/02_capacity_hell.txt",
        '8': "hard/03_ultimate_challenge.txt",
        '9': "challenger/01_the_impossible_dream.txt",
        '10': "test.txt"
    }


if __name__ == "__main__":
    options = get_options()
    args = arguments(options.keys())

