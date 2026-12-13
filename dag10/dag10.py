# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import heapq
from collections import deque
start_time = time.time_ns()

def draw_grid(grid):
    rmax=0
    cmax=0
    for r,c in grid:
        rmax=max(r,rmax)
        cmax=max(c,cmax)
    for r in range(0,rmax+1):
        string='' 
        for c in range(0,cmax+1):
            if (r,c) in grid:
                string+=grid[(r,c)]
            else:
                string+=' '
        print(string)

def draw_grid_bots_ends(grid,bots,end):
    rmax=0
    cmax=0
    for r,c in grid:
        rmax=max(r,rmax)
        cmax=max(c,cmax)
    for r in range(0,rmax+1):
        string='' 
        for c in range(0,cmax+1):
            if (r,c) in bots:
                string+='@'
            elif (r,c) in ends:
                string+='S'
            elif (r,c) in grid:
                string+=grid[(r,c)]
            else:
                string+=' '
        print(string)            
        

def states(bots):
    state=list()
    for (r,c) in bots:
        state.append(r)
        state.append(c)
    return tuple(state)
            
def shortest(start,ends,walls):
    [r,c]=start
    stack=deque([[r,c,0]])
    visited=set([start])
    while stack:
        (r,c,l)=stack.popleft()
        for dr,dc,direction in [(-1,0,'U'),(1,0,'D'),(0,1,'R'),(0,-1,'L')]:
            if (r+dr,c+dc) in walls:
                continue
            if (r+dr,c+dc) in visited:
                continue
            if (r+dr,c+dc) in ends:
                return l+1
            stack.append((r+dr,c+dc,l+1))
            visited.add((r+dr,c+dc))
    return -1

def distances_directions_blocked(ends,walls):
    inverse={'U':'D','D':'U','L':'R','R':'L'}
    visited=set()
    distances=dict()
    directions=dict()
    blocked=dict()
    bad=dict()
    for end in ends:
        (r,c)=end
        stack=deque([[r,c,0]])
        distances[(r,c)]=0
        visited.add((r,c))
        for dr,dc,direction in [(-1,0,'U'),(1,0,'D'),(0,1,'R'),(0,-1,'L')]:
            if (r+dr,c+dc) in walls:
                continue
            
        while stack:
            (r,c,l)=stack.popleft()
            
            for dr,dc,direction in [(-1,0,'U'),(1,0,'D'),(0,1,'R'),(0,-1,'L')]:
                if (r+dr,c+dc) in walls:
                    continue
                if (r+dr,c+dc) in visited:
                    continue
                stack.append((r+dr,c+dc,l+1))
                visited.add((r+dr,c+dc))
                distances[(r+dr,c+dc)]=l+1
                directions[(r+dr,c+dc)]=inverse[direction]
    for (r,c) in visited:
        blocked[(r,c)]=[]
        bad[(r,c)]=[]
        for dr,dc,direction in [(-1,0,'U'),(1,0,'D'),(0,1,'R'),(0,-1,'L')]:
            if (r+dr,c+dc) in walls:
                blocked[(r,c)].append(direction)
                continue
            if (r,c) in directions:
                if direction == directions[(r,c)]:
                    continue
            bad[(r,c)].append(direction)
    return distances,directions,blocked,bad   
    #Return distance to shelter, direction towards shelter
    

    return distances,intersections

def distances(ends,walls):
    visited=set([start])
    distances=set()
    intersections=set()
    for end in ends:
        [r,c]=end
        stack=deque([[r,c,0]])
        distances.add((r,c,0))
        while stack:
            (r,c,l)=stack.popleft()
            options=0
            for dr,dc in [(-1,0),(1,0),(0,1),(0,-1)]:
                if (r+dr,c+dc) in walls:
                    continue
                options+=1
                if (r+dr,c+dc) in visited:
                    continue
                stack.append((r+dr,c+dc,l+1))
                distances.add((r+dr,c+dc,l+1))
                visited.add((r+dr,c+dc))
                
            if options>2:
                intersections.add((r,c))
            elif options==2:
                #Kijk of het geen rechte gangen zijn
                if (r+1,c) in walls and (r-1,c) in walls:
                    continue
                if (r,c+1) in walls and (r,c-1) in walls:
                    continue
                intersections.add((r,c))
    return distances,intersections


p1=0
p2=0
f = open("input.txt", "r")
mazes=list()
maze=list()
for i,line in enumerate(f):
    if line=='\n':
        mazes.append(maze)
        maze=list()
        continue
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    maze.append(line)
    
f.close()
mazes.append(maze)

p1=1
p2=1
for maze in mazes:
    starts=list()
    ends=list()
    walls=set()
    for r,line in enumerate(maze):
        for c,s in enumerate(line):
            if s=='@':
                starts.append((r,c))
            if s=='S':
                ends.append((r,c))
            if s=='#':
                walls.add((r,c))
    
    maze_instructions=0
    for start in starts:
        maze_instructions+=shortest(start,ends,walls)
    p1*=maze_instructions
    
    m_distances,m_directions,m_blocked,m_bad=distances_directions_blocked(ends, walls)
    #draw_grid(m_directions)
    
    bots=starts
    inverse={'U':'D','D':'U','L':'R','R':'L'}
    move={'U':(-1,0),'D':(1,0),'L':(0,-1),'R':(0,1)}
    
    heap=[]
    heapq.heappush(heap,[0,'D',0,bots])

    states_reached=dict()
    states_reached[states(bots)]=0
    end_sate=tuple(ends)
    bad_score_count=0
    heap_count=0
    while heap:
        heap_count+=1

        distance_to_go,instr,l,bots=heapq.heappop(heap)
        
        #Verzamel gegevens van de bots
        finished=True
        #dir_pref=list()
        #dir_blocked=list()
        #dir_bad=list()
        for bot in bots:
            #dir_blocked.extend(m_blocked[bot])
            #dir_bad.extend(m_bad[bot])
            if bot not in ends:
                #dir_pref.append(m_directions[bot])
                finished=False
                
        if finished==True:
            #print("Finished:",l)
            min_l=l
            break
         
        for n,new_instr in enumerate(['D','U','L','R']):
            #Ga niet terug op dezelfde manier
            if new_instr==inverse[instr]:
                continue
            
            #Perform the moves
            dr,dc=move[new_instr]
            new_locs=list()
            for n,(r,c) in enumerate(bots):
                #Als het geen muur is kan je bewegen
                if (r+dr,c+dc) not in walls:
                    (r,c)=(r+dr,c+dc)
                new_locs.append((r,c))
                
            #Kijk of we de verkregen state niet al eens sneller hebben bereikt
            if states(new_locs) in states_reached:
                if states_reached[states(new_locs)]<=l+1:
                    continue
            states_reached[states(new_locs)]=l+1

            distance_to_go=0
            for bot in new_locs:
                distance_to_go=max(m_distances[bot],distance_to_go)

            #Nieuwe wegen doorzoeken
            heapq.heappush(heap,[distance_to_go+l+1,new_instr,l+1,new_locs])

    print("Nodes:",heap_count,"--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
    p2*=min_l             


print("Part 1",p1)
print("Part 2",p2,heap_count)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000)) 