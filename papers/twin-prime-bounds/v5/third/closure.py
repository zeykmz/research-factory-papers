"""Maximum closure per block. Only the cut and its direct value are needed."""
from collections import deque
def choose(reward,costs):
    # positive node reward, single charge on first contact with a negative node
    pos={k:v for k,v in reward.items() if v>0}
    ids={k:i for i,k in enumerate(pos)}
    source=len(pos)
    sink=source+1
    graph=[[] for i in range(sink+1)]
    inf=sum(pos.values())+1
    def link(a,b,w):
        i,j=len(graph[a]),len(graph[b])
        graph[a].append([b,w,j])
        graph[b].append([a,0,i])
    for k,v in pos.items():link(source,ids[k],v)
    for group,val in costs.items():
        group=[k for k in group if k in ids]
        if not group:continue
        if len(group)==1:
            link(ids[group[0]],sink,val)
        else:
            t=len(graph)
            graph.append([])
            link(t,sink,val)
            for k in group:link(ids[k],t,inf)
    flow=0
    while True:
        height=[-1]*len(graph)
        height[source]=0
        q=deque([source])
        while q:
            a=q.popleft()
            for b,w,j in graph[a]:
                if w>0 and height[b]==-1:
                    height[b]=height[a]+1
                    q.append(b)
        if height[sink]<0:break
        which=[0]*len(graph)
        def send(a,v):
            if a==sink:return v
            while which[a]<len(graph[a]):
                ed=graph[a][which[a]]
                b,w,j=ed
                if w and height[b]==height[a]+1:
                    sent=send(b,min(v,w))
                    if sent:
                        ed[1]-=sent
                        graph[b][j][1]+=sent
                        return sent
                which[a]+=1
            return 0
        while True:
            part=send(source,inf)
            if not part:break
            flow+=part
    out={k for k,i in ids.items() if height[i]>=0}
    direct=sum(pos[k] for k in out)-sum(v for group,v in costs.items() if not out.isdisjoint(group))
    assert direct==sum(pos.values())-flow>=0
    return out
