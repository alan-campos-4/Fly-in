from .color_all import find_all_colors
import matplotlib.colors as mcolors


if __name__ == "__main__":
    colors = find_all_colors()
    colors.sort()
    colors.remove('rainbow')
    
    colors_m = mcolors.CSS4_COLORS
    for color, hex_ in colors_m.items():
        print(color, hex_)
    """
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
    """
