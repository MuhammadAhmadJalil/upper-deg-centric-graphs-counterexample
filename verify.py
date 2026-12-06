"""Verify the explicit counterexample using only Python's standard library."""
from collections import deque
from itertools import combinations


def graph(vertices, edges):
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        assert a != b and a in adjacency and b in adjacency
        assert b not in adjacency[a], "Duplicate edge"
        adjacency[a].add(b)
        adjacency[b].add(a)
    return adjacency


def distances(g, source):
    distance = {source: 0}
    queue = deque([source])
    while queue:
        v = queue.popleft()
        for w in sorted(g[v]):
            if w not in distance:
                distance[w] = distance[v] + 1
                queue.append(w)
    assert len(distance) == len(g), "Graph is disconnected"
    return distance


def outgoing(g, source):
    d = distances(g, source)
    return {w for w in g if w != source and len(g[source]) <= d[w] < len(g[w])}


def describe(g, source):
    d = distances(g, source)
    n = outgoing(g, source)
    print(f"Vertex {source}: degree {len(g[source])}")
    for w in sorted(g):
        if w != source:
            print(f"  {w}: distance={d[w]}, degree={len(g[w])}, qualifies={w in n}")
    print(f"  Outgoing neighbourhood: {sorted(n)}; size={len(n)}")
    return n


def main():
    G = graph("vabcd", [("v", "a"), ("a", "b"), ("b", "c"), ("c", "d")])
    H = graph("upqrs", list(combinations("pqrs", 2)) + [("u", "p"), ("u", "q")])
    N_G = describe(G, "v")
    N_H = describe(H, "u")
    assert len(G) == len(H) == 5
    assert len(G["v"]) == 1 < len(H["u"]) == 2
    assert N_G == {"a"} and N_H == {"r", "s"}
    assert len(N_G) < len(N_H)
    print("Verified: the hypothesis holds, but the proposed conclusion fails.")


if __name__ == "__main__":
    main()
