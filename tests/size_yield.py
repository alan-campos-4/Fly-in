"""
100-1, 1 -> 50
100-1, 2 -> 1, 100
100-1, 3 -> 1, 50, 100
100-1, 4 -> 1, 33, 66, 100
100-1, 5 -> 1, 25, 50, 75, 100
100-1, 7 -> 1, 16, 33, 50, 66, 83, 100
"""

import numpy


def getEquidistantPoints(p1, p2, parts):
	return zip(numpy.linspace(p1[0], p2[0], parts+1),
               numpy.linspace(p1[1], p2[1], parts+1))


def getEquidistantPoints1(p1, p2, parts):
	return numpy.linspace(p1, p2, parts)


if __name__ == "__main__":
	l = list(getEquidistantPoints((1,0), (100,0), 3))
	for point in l:
		print(f"  {point}")
	l1 = list(getEquidistantPoints1(1, 100, 4))
	for point in l1:
		print(f"  {point}")
