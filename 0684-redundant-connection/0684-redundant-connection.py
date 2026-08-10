class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        n = len(edges)
        parent = [i for i in range(n + 1)]

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        for a, b in edges:
            rootA = find(a)
            rootB = find(b)
            # Already connected → cycle
            if rootA == rootB:
                return [a, b]
            # Connect the two components
            parent[rootB] = rootA
        return []