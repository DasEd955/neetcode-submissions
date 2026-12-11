class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        outdegree = defaultdict(list)
        indegree = defaultdict(int)

        for dst, src in prerequisites:
            outdegree[src].append(dst)
            indegree[dst] += 1
        
        initialIndegreeZero = []
        for course in range(numCourses):
            if course not in indegree:
                initialIndegreeZero.append(course)
        
        def findIndegreeZero() -> list[int]:
            indegreesZero = []
            for node in indegree:
                if indegree[node] == 0:
                    indegreesZero.append(node)
            return indegreesZero

        #print(indegree)
        #print(f"outdegree: {outdegree}")
        
        coursesTaken = []
        indegreeZeroList = initialIndegreeZero
        while True:
            #indegreeZeroList = findIndegreeZero()
            #print(indegreeZeroList)
            for course in indegreeZeroList:
                coursesTaken.append(course)
                if course in indegree:
                    del indegree[course]
                #print(indegree)
                dependent = outdegree[course]
                for j in dependent:
                    indegree[j] -= 1
            indegreeZeroList = findIndegreeZero()
            if not indegreeZeroList:
                break
        
        return True if len(coursesTaken) == numCourses else False