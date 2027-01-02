class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = defaultdict(list)
        for a,b in prerequisites:
            adj_list[a].append(b)

        UNVISITED = 0
        VISITING = 1
        VISITED = 2

        courses = [UNVISITED] * numCourses

        def dfs(course):
            if courses[course] == VISITED:
                return True
            elif courses[course] == VISITING:
                return False

            courses[course] = VISITING

            for nei in adj_list[course]:
                if not dfs(nei):
                    return False
            
            courses[course] = VISITED
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True


