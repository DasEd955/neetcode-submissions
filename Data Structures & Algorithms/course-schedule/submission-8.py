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
            #for node in list(indegree.keys()):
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
            #for node in indegreeZeroList:
                #del indegree[node]
            if not indegreeZeroList:
                break
        
        return True if len(coursesTaken) == numCourses else False

        """
        Algo:
            1. Build the indegree & outdegree maps to model the graph
            2. Find all nodes w/ indegree 0 -> mark them as taken
            3. Then, use them to unblock the next round of courses 
                3a. For each node i, find all the dependent courses J using the outdegree map 
                3b. Subtract 1 from each dependent node j in J; this signifies that this particular course i is no longer a blocker
        """    