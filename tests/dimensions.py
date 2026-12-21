
x_values = [0, 1, 2, 2, 3]
y_values = [0, 0, 1, -1, 0]

x_space = 800
y_space = 600

x_center = int(x_space / 2)
y_center = int(y_space / 2)

max_x = max(x_values)
max_y = max(y_values)

"""
0 0		0	150		600*0/3
1 0 ->	200 150 ->	600*1/3
2 0		400 150		600*2/3
3 0		600 150		600*3/3
	   (600)(400)

0 0		50	0
1 0		150	0
2 0 ->	250	0
3 0		550	0
"""


def transform_positions(p_values, p_space, p_center):
	"""
	"""
	while not all(p >= 0 for p in p_values):
		p_val_temp = [p + 1 for p in p_values]
		p_values = p_val_temp
	size = len(set(p_values))
	if size > 1:
		separate = 100
		space = separate * (size - 1)
		while space > p_space:
			separate -= 20
			space = separate * (size - 1)
		start = p_center - (space / 2)
		end = p_center + (space / 2)
		print(f"  {p_space} | center {p_center} start {start} end {end}")
		return [start + (v) * separate for v in p_values]
	else:
		return [p_center for _ in range(len(p_values))]


x_values_grid = transform_positions(x_values, x_space, x_center)
y_values_grid = transform_positions(y_values, y_space, y_center)


if __name__ == "__main__":
	for x, y in zip(x_values_grid, y_values_grid):
		print((x, y))
