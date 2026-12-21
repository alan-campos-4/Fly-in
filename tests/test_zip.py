
drones = ["D1", "D2", "D3", "D4", "D5", "D6"]
paths = [
	(0, 3, 6, 12, 13, 14),
	(0, 2, 5, 11, 12, 13, 14),
	(0, 3, 6, 12, 13, 14),
	(0, 1, 2, 5, 11, 12, 13, 14),
	(0, 1, 2, 5, 11, 12, 13, 14),
	(0, 3, 6, 12, 13, 14),
]

if __name__ == "__main__":
	join = {}
	for i in range(len(paths)):
		if paths[i] not in join:
			join.update({str(paths[i]): []})
	for i in range(len(drones)):
		join[str(paths[i])].append(drones[i])
	print(join)
