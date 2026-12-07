"""Reproduce the examples and minimum-order enumeration (Python 3.10+)."""
from itertools import combinations
from math import comb


def graph_data(n, edges):
    pairs = set(combinations(range(n), 2))
    edges = {tuple(sorted(e)) for e in edges}
    if not edges <= pairs:
        raise ValueError("Invalid edge")
    deg = [0] * n
    adj = [set() for _ in range(n)]
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
        adj[u].add(v)
        adj[v].add(u)
    capacity = [d if 0 < d < n - 1 else 0 for d in deg]
    seen = {0}
    frontier = [0]
    while frontier:
        for v in adj[frontier.pop()] - seen:
            seen.add(v)
            frontier.append(v)
    connected = len(seen) == n
    return edges, deg, capacity, pairs - edges, connected


def hypotheses(n, edges, deg, capacity, connected):
    return (connected and len(edges) < comb(n, 2)
            and deg.count(1) <= 1
            and len(edges) + sum(capacity) > comb(n, 2))


def obstruction(n, missing, capacity):
    """Return a violating subset, or None if the Hall criterion holds."""
    missing_masks = [(1 << u) | (1 << v) for u, v in missing]
    for mask in range(1, 1 << n):
        budget = sum(capacity[v] for v in range(n) if mask & (1 << v))
        needed = sum((edge & mask) == edge for edge in missing_masks)
        if needed > budget:
            return tuple(v for v in range(n) if mask & (1 << v))
    return None


def check_example(name, n, edges, witness, expected):
    edges, deg, cap, missing, connected = graph_data(n, edges)
    assert hypotheses(n, edges, deg, cap, connected), name
    subset = set(witness)
    needed = sum(u in subset and v in subset for u, v in missing)
    budget = sum(cap[v] for v in subset)
    observed = (len(edges), len(edges) + sum(cap), comb(n, 2), needed, budget)
    assert observed == expected, (name, observed)
    assert needed > budget and obstruction(n, missing, cap) is not None
    print(f"{name}: n={n}, m={len(edges)}, degrees={sorted(deg, reverse=True)}")
    print(f"  aggregate={observed[1]} > {observed[2]}; witness needs {needed}, capacity={budget}")


def examples():
    e7 = {(u, v) for u in range(2) for v in range(2, 7)} - {(1, 2)}
    check_example("K(2,5) minus one edge", 7, e7, range(2, 7), (9, 27, 21, 10, 9))
    e8 = {(u, v) for u in range(2) for v in range(2, 8)}
    check_example("K(2,6)", 8, e8, range(2, 8), (12, 36, 28, 15, 12))
    e9 = {(0, 1), (0, 2), (1, 2)}
    for (u, v), leaves in zip([(0, 1), (0, 2), (1, 2)], [(3, 4), (5, 6), (7, 8)]):
        for w in leaves:
            e9.update([(u, w), (v, w)])
    check_example("Triangle construction", 9, e9, range(3, 9), (15, 45, 36, 15, 12))


def exhaustive_small_orders():
    print("\nExhaustive labelled graph enumeration:")
    print("n | all graphs | satisfying hypotheses | counterexamples")
    expected = {3: 0, 4: 21, 5: 512, 6: 21207}
    for n in range(3, 7):
        pairs = list(combinations(range(n), 2))
        candidates = bad = 0
        for mask in range(1 << len(pairs)):
            # The aggregate capacity is at most 3m, so this is a safe filter.
            if 3 * mask.bit_count() <= len(pairs):
                continue
            edges = [p for i, p in enumerate(pairs) if mask & (1 << i)]
            edges, deg, cap, missing, connected = graph_data(n, edges)
            if not hypotheses(n, edges, deg, cap, connected):
                continue
            candidates += 1
            if obstruction(n, missing, cap) is not None:
                bad += 1
        assert candidates == expected[n] and bad == 0, (n, candidates, bad)
        print(f"{n} | {1 << len(pairs)} | {candidates} | {bad}")


if __name__ == "__main__":
    examples()
    exhaustive_small_orders()
    print("\nPASS: all examples and minimum-order checks verified.")
