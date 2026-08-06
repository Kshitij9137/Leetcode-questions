class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        preMap = {i:[] for i in range(numCourses)}

        # Build adjacency list
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visitSet = set()

        def dfs(crs):

            # Currently visiting → cycle
            if crs in visitSet:
                return False

            # Already completely processed
            if preMap[crs] == []:
                return True

            # Mark as currently visiting
            visitSet.add(crs)

            for pre in preMap[crs]:

                if not dfs(pre):
                    return False

            # Finished processing this course
            visitSet.remove(crs)
            preMap[crs] = []

            return True

        for crs in range(numCourses):

            if not dfs(crs):
                return False

        return True