
names = ['start', 'gate1', 'gate2', 'gate3', 'waiting_area1', 'waiting_area2', 'waiting_area3', 'restricted_tunnel1', 'restricted_tunnel2', 'restricted_tunnel3', 'priority_bypass1', 'priority_bypass2', 'convergence', 'final_bottleneck', 'goal']
colors = ['green', 'orange', 'orange', 'orange', 'blue', 'blue', 'blue', 'red', 'red', 'red', 'cyan', 'cyan', 'yellow', 'orange', 'green']

"""
from rich.console import Console

console = Console()
alias = {"orange": "dark_orange"}  # rich has no plain "orange"

for name, color in zip(names, colors):
    console.print(name, style=alias.get(color, color), markup=False)
"""



from blessed import Terminal


term = Terminal()
colored_str = getattr(term, colors[0])(names[0])
"""
for name, color in zip(names, colors):
    print(getattr(term, color)(name))
"""
print(colored_str)