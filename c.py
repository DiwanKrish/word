import heapq
def U_C_F(graph,start,goal):
    visited=set()
    queue=[(0,start,[start])]
    while queue:
        cost,node,path=heapq.heappop(queue)
        if node==goal:
            return path,cost
        if node not in visited:
            visited.add(node)
            for neighbour,edge_cost in graph[node].items():
                heapq.heappush(queue,(cost+edge_cost,neighbour,path+[neighbour]))
    return None,float('inf')
graph={
    'a':{'b':2,'c':3},
    'b':{'c':4,'d':4},
    'c':{'d':8},
    'd':{'e':2},
    'e':{}
}
path,cost=U_C_F(graph,'a','d')
print(path)
print(cost)
