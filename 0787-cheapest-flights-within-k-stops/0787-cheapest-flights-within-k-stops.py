class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = [[] for _ in range(n)]

        for u, v, price in flights:
            graph[u].append((v, price))

        # (cost, city, flights_taken)
        heap = [(0, src, 0)]

        # best[(city, flights_taken)] = minimum cost
        best = {(src, 0): 0}

        while heap:

            cost, city, flights_taken = heapq.heappop(heap)

            if city == dst:
                return cost

            # Can't take another flight
            if flights_taken > k:
                continue

            for nei, price in graph[city]:

                new_cost = cost + price
                new_flights = flights_taken + 1

                if best.get((nei, new_flights), float("inf")) > new_cost:
                    best[(nei, new_flights)] = new_cost
                    heapq.heappush(heap, (new_cost, nei, new_flights))

        return -1