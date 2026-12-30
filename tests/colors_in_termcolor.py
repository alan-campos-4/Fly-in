from .color_all import find_all_colors
from termcolor import colored


if __name__ == "__main__":
    colors = find_all_colors()
    colors.sort()
    colors.remove('rainbow')
    found = []
    not_found = []
    for c in colors:
        try:
            found.append(colored(c, c))
        except KeyError:
            not_found.append(c)
    print("Available: ", end='')
    print(', '.join(found))
    if not_found:
        print("Not available: ", end='')
        print(', '.join(not_found))
