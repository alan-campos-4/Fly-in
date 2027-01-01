from .color_all import find_all_colors
from blessed import Terminal
import matplotlib.colors as mcolors
from colorist import ColorHex


if __name__ == "__main__":
    colors = find_all_colors()
    colors.sort()

    print("With blessed:")
    t = Terminal()
    print(', '.join([getattr(t, color)(color) for color in colors ]))

    print("With matplotlib and colorist:")
    colors_m = mcolors.CSS4_COLORS
    for color in colors:
        c_hex = ColorHex(colors_m[color])
        print(f"{c_hex}{color}{c_hex.OFF}", end=', ')
    print()
