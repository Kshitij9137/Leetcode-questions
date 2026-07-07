from collections import deque

class RecentCounter:

    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:

        # Add current request
        self.q.append(t)

        # Remove outdated requests
        while self.q[0] < t - 3000:
            self.q.popleft()

        # Number of recent requests
        return len(self.q)

# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)