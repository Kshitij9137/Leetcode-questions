class Solution:
    def makeConnected(self, n: int, connections: List[List[int]]) -> int:
        # Not enough cables
        if len(connections) < n - 1:
            return -1

        parent = list(range(n))

        def find(x):

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        components = n

        for a, b in connections:

            rootA = find(a)
            rootB = find(b)

            # Different components
            if rootA != rootB:

                parent[rootB] = rootA
                components -= 1

        return components - 1