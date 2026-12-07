from typing import List

def read_integers() -> List[int]:
    stdin = input().split(",")
    for i in range(len(stdin)):
        stdin[i] = int(stdin[i])

    return stdin

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
