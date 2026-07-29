def first_fit(items, capacity=1.0):
    bins = []
    contents = []

    for item in items:
        placed = False

        for i in range(len(bins)):
            if bins[i] >= item:
                bins[i] -= item
                contents[i].append(item)
                placed = True
                break

        if not placed:
            bins.append(capacity - item)
            contents.append([item])

    return contents


def first_fit_decreasing(items, capacity=1.0):
    return first_fit(sorted(items, reverse=True), capacity)


def best_fit_decreasing(items, capacity=1.0):
    items = sorted(items, reverse=True)

    bins = []
    contents = []

    for item in items:
        best = -1
        best_space = float("inf")

        for i in range(len(bins)):
            if bins[i] >= item and bins[i] - item < best_space:
                best = i
                best_space = bins[i] - item

        if best == -1:
            bins.append(capacity - item)
            contents.append([item])
        else:
            bins[best] -= item
            contents[best].append(item)

    return contents


def display(name, bins):
    print(f"\n{name}: {len(bins)} bins")

    for i, b in enumerate(bins, 1):
        print(f"Bin {i}: {b}  Used = {sum(b):.1f}")


items = [0.5, 0.7, 0.3, 0.9, 0.2, 0.6, 0.8, 0.4, 0.1, 0.5]

ff = first_fit(items)
ffd = first_fit_decreasing(items)
bfd = best_fit_decreasing(items)

display("First Fit", ff)
display("First Fit Decreasing", ffd)
display("Best Fit Decreasing", bfd)

print("\nSummary")
print("FF :", len(ff))
print("FFD:", len(ffd))
print("BFD:", len(bfd))