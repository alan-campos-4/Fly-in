from .color_all import find_all_colors
from blessed import Terminal


if __name__ == "__main__":
    colors = find_all_colors()
    colors.sort()
    colors.remove('rainbow')
    found = []
    not_found = []
    t = Terminal()
    for c in colors:
        try:
            found.append(getattr(t, c)(c))
        except TypeError:
            not_found.append(c)
    print("Available: ", end='')
    print(', '.join(found))
    if not_found:
        print("Not available: ", end='')
        print(', '.join(not_found))