import os, sys
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
have = set(int(f[2:6]) for f in os.listdir(d)) if os.path.isdir(d) else set()
todo = [f for f in range(a, b + 1, 2) if f not in have]
print(todo[0] if todo else -1)
