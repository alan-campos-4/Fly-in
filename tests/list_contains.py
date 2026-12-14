

def check_all_found(path: tuple[int, ...], nodes: list[int]) -> bool:
    j = 0
    for i in range(len(path)):
        if path[i] in nodes:
            j += 1
        if j == len(nodes):
            return True
    return False


def check_all(a: tuple[int, ...], b: list[int]) -> bool:
    return all(e in a for e in b)


if __name__ == "__main__":
    l1 = (0, 3, 6, 12, 13, 14)
    l2 = (0, 2, 5, 11, 12, 13, 14)
    l3 = (0, 1, 2, 5, 11, 12, 13, 14)
    l4 = (0, 1, 4, 10, 11, 12, 13, 14)
    paths = [l1, l2, l3, l4]
    nodes = [10, 11]
    for path in paths:
        print(check_all_found(path, nodes), check_all(path, nodes))
    print()
