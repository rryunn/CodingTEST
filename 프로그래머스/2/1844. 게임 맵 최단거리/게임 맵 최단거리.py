from collections import deque
def solution(maps):
    n = len(maps)
    m = len(maps[0])
    q = deque()
    dist = [[0]*m for _ in range(n)]
    q.append((0,0))
    dist[0][0]= 1
    dx = [0,1,0,-1]
    dy = [1,0,-1,0]
    
    while q:
        x,y= q.popleft()
        if x==n-1 and y==m-1:
            return dist[x][y]
        
        for i in range(4):
            nx = dx[i]+x
            ny = dy[i]+y
            
            if 0<=nx<n and 0<=ny<m and dist[nx][ny] ==0 and maps[nx][ny]==1:
                dist[nx][ny] = dist[x][y]+1
                q.append((nx,ny))
                
    return -1