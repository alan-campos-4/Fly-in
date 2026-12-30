from .color_all import find_all_colors
from rich.console import Console
from rich.text import Text


if __name__ == "__main__":
    colors = find_all_colors()
    colors.sort()
    colors.remove('rainbow')
    found = []
    not_found = []

    console = Console()
    text = Text()
    for c in colors:
        try:
            text.append(f"{c}, ", style=c)
        except Exception:
            not_found.append(c)
    print("Available: ", end='')
    console.print(text)
    if not_found:
        print("Not available: ", end='')
        print(', '.join(not_found))