from itertools import permutations

INF = float('inf')


def tsp_brute_force(cost, n):
    cities = list(range(1, n))
    best_cost = INF
    best_path = None

    for perm in permutations(cities):
        path = [0] + list(perm) + [0]

        total = 0
        for i in range(n):
            total += cost[path[i]][path[i + 1]]

        if total < best_cost:
            best_cost = total
            best_path = path

    return best_path, best_cost


cost = [
    [INF, 10, 8, 9, 7],
    [10, INF, 10, 5, 6],
    [8, 10, INF, 8, 9],
    [9, 5, 8, INF, 6],
    [7, 6, 9, 6, INF]
]

cities = ["A", "B", "C", "D", "E"]
n = 5

best_path, best_cost = tsp_brute_force(cost, n)

print("5-City TSP - Cost Matrix\n")

print("    ", end="")
for c in cities:
    print(f"{c:>5}", end="")
print()

for i, row in enumerate(cost):
    print(f"{cities[i]:>3}", end=" ")
    for val in row:
        print(f"{'INF' if val == INF else val:>5}", end="")
    print()

print("\nOptimal Tour:")
print(" -> ".join(cities[i] for i in best_path))

print("\nMinimum Cost:", best_cost)

print("\nPath Verification:")

for i in range(n):
    u = best_path[i]
    v = best_path[i + 1]
    print(f"{cities[u]} -> {cities[v]} = {cost[u][v]}")