class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        graph = [[] for _ in range(numCourses)]

        # Build adjacency list
        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)

        state = [0] * numCourses

        def dfs(course):

            # Currently visiting → cycle
            if state[course] == 1:
                return False

            # Already completely processed
            if state[course] == 2:
                return True

            # Mark as currently visiting
            state[course] = 1

            for neighbor in graph[course]:

                if not dfs(neighbor):
                    return False

            # Finished processing this course
            state[course] = 2

            return True

        for course in range(numCourses):

            if not dfs(course):
                return False

        return True