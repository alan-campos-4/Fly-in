
colors = ['green', 'orange', 'blue', 'red', 'cyan', 'yellow', 'purple', 'black']

"""
from rich.console import Console

console = Console()
alias = {"orange": "dark_orange"}  # rich has no plain "orange"

for name, color in zip(names, colors):
    console.print(name, style=alias.get(color, color), markup=False)
"""


"""
from blessed import Terminal

term = Terminal()
colored_str = getattr(term, colors[0])(names[0])

for name, color in zip(names, colors):
    print(getattr(term, color)(name))
"""

def apply_color(name, color, col_dict) -> str:
    if color in col_dict:
        return f"\033[{col_dict[color]}m{name}\033[0m"
    else:
        return name

if __name__ == "__main__":
    color_dict = {
        'brown': '',
        'maroon': '',
        'red':  '31',
        'orange': '',
        'yellow':  '',
        'green': '32',
        'cyan':  '',
        'blue':  '',
        'purple': '37',
        'black': '30',
    }
    colors = list(color_dict.keys())
    for n, c in zip(colors, colors):
        print(apply_color(n, c, color_dict))