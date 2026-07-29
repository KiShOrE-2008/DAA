# Design and Analysis of Algorithms (DAA) Lab

Welcome to the **Design and Analysis of Algorithms (DAA)** laboratory program repository. This workspace contains Python implementations of core algorithms covering searching, string matching, greedy minimum spanning trees, single-source shortest paths, divide and conquer, dynamic programming, backtracking, exhaustive search, heuristics, and randomized sorting.

Each program features rigorous implementation along with comparative performance analysis (timing and operation/comparison counts) to demonstrate empirical time complexities.

---

## 📂 Repository Structure

| Experiment / Program | Description | Key Algorithms |
| :--- | :--- | :--- |
| **[1: interpolation_vs_binary_search.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/1:%20interpolation_vs_binary_search.py)** | Comparison of logarithmic searching techniques. | Binary Search, Interpolation Search |
| **[2: string_matching_comparison.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/2:%20string_matching_comparison.py)** | Evaluates pattern searching algorithms on comparison count. | Naive Search, KMP Search, Rabin-Karp |
| **[3: mst_kruskal_prim.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/3:%20mst_kruskal_prim.py)** | Finds Minimum Spanning Trees (MST) on undirected graphs. | Kruskal's (Union-Find), Prim's (Min-Heap) |
| **[4: dijkstra_shortest_path.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/4:%20dijkstra_shortest_path.py)** | Solves Single-Source Shortest Paths (SSSP) problems. | Dijkstra's Algorithm (Min-Heap) |
| **[5: min_max_divide_conquer.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/5:%20min_max_divide_conquer.py)** | Finds minimum and maximum elements in an array. | Divide and Conquer Min-Max, Naive Min-Max |
| **[6: matrix_chain_multiplication_dp.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/6:%20matrix_chain_multiplication_dp.py)** | Solves the Matrix Chain Multiplication problem. | Dynamic Programming |
| **[7: n_queens_backtracking.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/7:%20n_queens_backtracking.py)** | Solves the classical N-Queens placement problem. | Backtracking |
| **[8: tsp_branch_bound.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/8:%20tsp_branch_bound.py)** | Finds the optimal Traveling Salesperson tour. | Brute Force (Permutations) |
| **[9: bin_packing.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/9:%20bin_packing.py)** | Solves the 1D Bin Packing optimization problem. | First Fit (FF), First Fit Decreasing (FFD), Best Fit Decreasing (BFD) |
| **[10: randomized_quicksort.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/10:%20randomized_quicksort.py)** | Compares quicksort pivot strategies on various inputs. | Deterministic Quicksort, Randomized Quicksort |

---

## 🛠️ Program Details & Theoretical Analysis

### 1. Interpolation vs. Binary Search
Located in: [1: interpolation_vs_binary_search.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/1:%20interpolation_vs_binary_search.py)

This program compares two searching algorithms on sorted, uniformly distributed datasets of varying sizes ($10^3$ to $10^5$ items).
* **Binary Search**: Divides the search space by half. 
  * *Time Complexity*: $\mathcal{O}(\log n)$ (Best/Average/Worst Case)
  * *Space Complexity*: $\mathcal{O}(1)$
* **Interpolation Search**: Estimates the position of the target using a linear interpolation formula:
  $$\text{pos} = \text{low} + \left\lfloor \frac{(\text{target} - \text{arr}[\text{low}]) \cdot (\text{high} - \text{low})}{\text{arr}[\text{high}] - \text{arr}[\text{low}]} \right\rfloor$$
  * *Time Complexity*: $\mathcal{O}(\log \log n)$ average case (on uniformly distributed data), $\mathcal{O}(n)$ worst case.
  * *Space Complexity*: $\mathcal{O}(1)$

### 2. String Matching Comparison
Located in: [2: string_matching_comparison.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/2:%20string_matching_comparison.py)

Compares string matching paradigms on a large string text ($10^4$ characters) across various pattern lengths:
* **Naive Search**: Slides the pattern over the text and compares character-by-character.
  * *Time Complexity*: $\mathcal{O}((n-m+1) \cdot m)$ worst case.
* **Knuth-Morris-Pratt (KMP)**: Utilizes a pre-computed Longest Prefix Suffix (LPS) table to skip redundant character comparisons.
  * *Time Complexity*: $\mathcal{O}(n + m)$ preprocessing and matching time.
* **Rabin-Karp**: Computes hash values of the pattern and text substrings using rolling hash logic. On hash matches, it falls back to character comparisons.
  * *Time Complexity*: $\mathcal{O}(n + m)$ average/best case, $\mathcal{O}(n \cdot m)$ worst case.

### 3. Minimum Spanning Tree (MST)
Located in: [3: mst_kruskal_prim.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/3:%20mst_kruskal_prim.py)

Solves the Minimum Spanning Tree problem for connected, weighted undirected graphs using two greedy algorithms:
* **Kruskal's Algorithm**:
  * Employs an edge-centric greedy strategy. It sorts all edges and adds them to the tree unless it introduces a cycle.
  * Utilizes a [UnionFind](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/3:%20mst_kruskal_prim.py#L5) (Disjoint Set Union) class optimized with **Path Compression** and **Union by Rank**.
  * *Time Complexity*: $\mathcal{O}(E \log E)$ or $\mathcal{O}(E \log V)$
* **Prim's Algorithm**:
  * Employs a vertex-centric greedy strategy. Starts at a root vertex and grows the tree by adding the cheapest node connected to the existing MST.
  * Utilizes a priority queue via Python's `heapq` module.
  * *Time Complexity*: $\mathcal{O}(E \log V)$

### 4. Dijkstra's Shortest Path
Located in: [4: dijkstra_shortest_path.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/4:%20dijkstra_shortest_path.py)

Implements the single-source shortest path algorithm on a weighted directed graph where edges are non-negative.
* Uses an adjacency list representation of the graph.
* Employs a Min-Heap (`heapq` priority queue) to retrieve the node with the minimum distance at each step.
* Tracks parent linkages to reconstruct the actual path from the source node to any reachable node using the `reconstruct_path` function.
* *Time Complexity*: $\mathcal{O}((V + E) \log V)$
* *Space Complexity*: $\mathcal{O}(V)$ for structures (distances, visited set, priority queue).

### 5. Min-Max using Divide and Conquer
Located in: [5: min_max_divide_conquer.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/5:%20min_max_divide_conquer.py)

Finds the minimum and maximum elements of an array simultaneously.
* **Naive Min-Max**: Sequentially compares elements. Requires $2n - 2$ comparisons in the worst case.
* **Divide and Conquer**: Recursively divides the array into halves, finds their minimums and maximums, and merges them.
  * *Recurrence Relation*: 
    $$T(n) = 2T(n/2) + 2$$
    for $n > 2$ with base cases $T(2) = 1$, $T(1) = 0$.
  * *Total Comparisons*: $\frac{3n}{2} - 2$ comparisons (for $n$ as a power of 2), optimizing the naive comparison bounds by 25%.
  * *Time Complexity*: $\mathcal{O}(n)$
  * *Space Complexity*: $\mathcal{O}(\log n)$ stack depth.

### 6. Matrix Chain Multiplication
Located in: [6: matrix_chain_multiplication_dp.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/6:%20matrix_chain_multiplication_dp.py)

Finds the optimal parenthesization order of a chain of matrices that minimizes scalar multiplications.
* **Dynamic Programming**: Recursively breaks the chain into subproblems and stores intermediate minimum cost computations.
  * *Recurrence Relation*:
    $$m[i][j] = \min_{i \le k < j} \{m[i][k] + m[k+1][j] + p_{i-1}p_k p_j\}$$
  * *Time Complexity*: $\mathcal{O}(n^3)$
  * *Space Complexity*: $\mathcal{O}(n^2)$ for the DP tables `m` (costs) and `s` (split index).
* Fully reconstructs the parenthesization using `print_optimal_parens`.

### 7. N-Queens Backtracking
Located in: [7: n_queens_backtracking.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/7:%20n_queens_backtracking.py)

Solves the constraint satisfaction problem of placing $N$ non-attacking queens on an $N \times N$ chessboard.
* **Backtracking Approach**: Places queens sequentially column-by-column, traversing all rows. If a row is invalid, it rolls back (backtracks) and tests the next slot.
* **Conflict Checking**: Identifies conflicts in $\mathcal{O}(1)$ time per comparison:
  * Diagonal: `abs(prev_row - row) == abs(placed - col)`
  * Column: `placed == col`
* *Time Complexity*: $\mathcal{O}(N!)$
* *Space Complexity*: $\mathcal{O}(N)$ recursion depth.

### 8. Traveling Salesperson Problem (TSP)
Located in: [8: tsp_branch_bound.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/8:%20tsp_branch_bound.py)

Finds the optimal (shortest path) Hamiltonian cycle that visits every node exactly once and returns to the origin.
* **Exhaustive Search**: Utilizes `itertools.permutations` to generate all $(n-1)!$ possible paths starting at city 0, computing path costs directly from the distance matrix.
* *Time Complexity*: $\mathcal{O}(n!)$
* *Space Complexity*: $\mathcal{O}(n)$

### 9. Bin Packing Heuristics
Located in: [9: bin_packing.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/9:%20bin_packing.py)

Distributes floating-point items of weights $\le 1.0$ into minimum capacity-1.0 bins.
* **First Fit (FF)**: Places each item in the first bin that can hold it. Opens a new bin if none can.
  * *Time Complexity*: $\mathcal{O}(n^2)$
* **First Fit Decreasing (FFD)**: Sorts items descending, then applies First Fit. Improves packing packing layouts by targeting bulk items first.
  * *Time Complexity*: $\mathcal{O}(n^2)$
* **Best Fit Decreasing (BFD)**: Sorts items descending, then places each item in the bin that leaves the tightest remaining space.
  * *Time Complexity*: $\mathcal{O}(n^2)$
* *Space Complexity*: $\mathcal{O}(n)$

### 10. Randomized Quicksort vs. Deterministic Quicksort
Located in: [10: randomized_quicksort.py](file:///run/media/kishore/Data/SEM%20-%203/1lab/DAA/Program/10:%20randomized_quicksort.py)

Analyzes sorting efficiency and compares pivot selection strategies.
* **Deterministic Quicksort**: Uses a fixed partition (last element as pivot). Degrades to $\mathcal{O}(n^2)$ complexity on pre-sorted or reverse-sorted inputs due to unbalanced partitioning.
* **Randomized Quicksort**: Swaps a random index in range with the partition boundary, ensuring expected $\mathcal{O}(n \log n)$ performance across all data layouts.
* *Time Complexity*: Expected $\mathcal{O}(n \log n)$ average/worst-case.
* *Space Complexity*: $\mathcal{O}(\log n)$ average stack size.

---

## 🚀 How to Run the Programs

All scripts are written in standard Python 3 and require no external dependencies outside the standard library.

1. **Clone/Navigate** to your workspace folder:
   ```bash
   cd "/run/media/kishore/Data/SEM - 3/1lab/DAA/Program"
   ```

2. **Execute** any script using Python:
   * **Interpolation vs Binary Search**:
     ```bash
     python3 "1: interpolation_vs_binary_search.py"
     ```
   * **String Matching Comparison**:
     ```bash
     python3 "2: string_matching_comparison.py"
     ```
   * **MST (Kruskal & Prim)**:
     ```bash
     python3 "3: mst_kruskal_prim.py"
     ```
   * **Dijkstra's Shortest Path**:
     ```bash
     python3 "4: dijkstra_shortest_path.py"
     ```
   * **Min-Max (Divide & Conquer vs Naive)**:
     ```bash
     python3 "5: min_max_divide_conquer.py"
     ```
   * **Matrix Chain Multiplication (DP)**:
     ```bash
     python3 "6: matrix_chain_multiplication_dp.py"
     ```
   * **N-Queens (Backtracking)**:
     ```bash
     python3 "7: n_queens_backtracking.py"
     ```
   * **TSP (Permutations)**:
     ```bash
     python3 "8: tsp_branch_bound.py"
     ```
   * **Bin Packing (FF, FFD, BFD)**:
     ```bash
     python3 "9: bin_packing.py"
     ```
   * **Randomized Quicksort**:
     ```bash
     python3 "10: randomized_quicksort.py"
     ```

---

## 📈 Learning Takeaways
* **Algorithm Selection**: Choice of algorithms depends heavily on input distribution (e.g., Interpolation Search dominates Binary Search when inputs are sorted and uniformly distributed).
* **Data Structures**: Using efficient data structures such as Priority Queues (via `heapq`) and Union-Find disjoint sets transforms the asymptotic running times of graph algorithms from quadratic ($\mathcal{O}(V^2)$) to logarithmic-product scales ($\mathcal{O}(E \log V)$).
* **String Processing**: KMP and Rabin-Karp illustrate how mathematical insights (prefix analysis & modular hashes) prevent repetitive scan loops.
* **Divide & Conquer Optimization**: Recursion can optimize operation counts. In Min-Max, partition-and-merge yields a $\approx 25\%$ comparison savings compared to the naive sequential loop.
* **Dynamic Programming**: High-order subproblem overlapping is solved optimally by storing sub-state solutions. Matrix Chain DP avoids exponential configurations, achieving $\mathcal{O}(n^3)$ solution mapping.
* **Backtracking**: Systematic pruned search (N-Queens) allows searching combinatorial spaces by abandoning hopeless paths early, keeping space consumption linear.
* **Heuristics vs Exact Algorithms**: For NP-hard problems like Bin Packing, greedy heuristics (FF, FFD, BFD) run in polynomial time to find close-to-optimal packing, contrasting with exhaustive search (TSP) which quickly becomes intractable due to factorial complexity scaling.
* **Randomization**: Random pivot selection in Quicksort decouples running time from input order, guaranteeing expected $\mathcal{O}(n \log n)$ performance and eliminating the vulnerability of deterministic quicksort to pre-sorted arrays.
