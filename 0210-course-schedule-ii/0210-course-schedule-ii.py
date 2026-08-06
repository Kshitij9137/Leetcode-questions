from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        # Build graph and indegree
        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)
            indegree[course] += 1

        queue = deque()

        # Courses with no prerequisites
        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)

        order = []

        # BFS / Topological Sort
        while queue:

            course = queue.popleft()
            order.append(course)

            for neighbor in graph[course]:

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Cycle exists
        if len(order) != numCourses:
            return []

        return order