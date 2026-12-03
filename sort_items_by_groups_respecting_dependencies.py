class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Graphs and indegrees
        item_graph = [[] for _ in range(n)]
        group_graph = [[] for _ in range(m)]

        item_indegree = [0] * n
        group_indegree = [0] * m

        # Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort function
        def topo_sort(graph, indegree):
            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return result if len(result) == len(indegree) else []

        # Sort all items
        sorted_items = topo_sort(item_graph, item_indegree)

        if not sorted_items:
            return []

        # Sort all groups
        sorted_groups = topo_sort(group_graph, group_indegree)

        if not sorted_groups:
            return []

        # Collect items group-wise
        group_items = defaultdict(list)

        for item in sorted_items:
            group_items[group[item]].append(item)

        # Construct final answer
        ans = []

        for g in sorted_groups:
            ans.extend(group_items[g])

        return ans
