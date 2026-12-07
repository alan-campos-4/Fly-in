

def test_all(check) -> list[bool]:
    result = []
    for i in range(2):
        for j in range(2):
            for k in range(2):
                print(f"{i} {j} {k}: {check(i, j, k)}")
                result.append(check(i, j, k))


if __name__ == "__main__":
    first_check = lambda x, y, z: (x and y) or (z and y)
    second_check = lambda x, y, z: (y) and (x or z)
    print("First")
    result1 = test_all(first_check)
    print("Check")
    result2 = test_all(second_check)
    if result1 == result2:
        print("They are equivalent")
    
