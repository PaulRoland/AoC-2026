# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
from collections import deque
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
rooms=dict()
grid=list()
prev_line=''
size=19

def find_paths_rec(room_grid,paths_information):
    directions=('U','D','L','R')   
    inverse={'U':'D','D':'U','L':'R','R':'L'}
    
    s=len(room_grid)-1
    starts=((0,s//2),(s,s//2),(s//2,0),(s//2,s))
    
    #Bepaal voor elk richting, de lengte om in een andere richting eruit te komen
    path_lengths=dict()
    for (r,c),direc in zip(starts,directions):

        stack=deque([[r,c,0,inverse[direc]]])
        visited=set()
        visited.add((r,c))

        U,D,L,R=[-1,-1,-1,-1]
        while stack:

            (r,c,l,prev_dir)=stack.popleft()
            room=room_grid[r][c]

            for dr,dc,direction in [(-1,0,'U'),(1,0,'D'),(0,-1,'L'),(0,1,'R')]:
                
                length=paths_information[room][inverse[prev_dir]][direction]
                #Geen geldige richting of al geweest
                if length<0 or (r+dr,c+dc) in visited:
                    continue

                #Zodra we uit de cellen stappen vinden we UDLR
                if r+dr>s or r+dr<0 or c+dc>s or c+dc<0:
                    #Controleren of hij exact op het midden
                    #eruit komt. (Overigens niet nodig door hoe de input is)
                    if r+dr>s and c==s/2:
                        D=l+length
                    elif r+dr<0 and c==s/2:
                        U=l+length
                    elif c+dc>s and r==s/2:
                        R=l+length
                    elif c+dc<0 and r==s/2:
                        L=l+length
                    continue

                stack.append((r+dr,c+dc,l+length,direction))
                visited.add((r+dr,c+dc))
                
        path_lengths[direc]={'U':U,'D':D,'L':L,'R':R}
    return path_lengths


def find_paths_mun(room_grid):
    #UDLR
    s=len(room_grid)-1
    starts=((0,s//2),(s,s//2),(s//2,0),(s//2,s))
    min_paths=dict()
    directions=('U','D','L','R')
    for (r,c),direc in zip(starts,directions):
        
        min_dist=dict()
        for re,ce in starts:
            min_dist[(re,ce)]=-1
            
        stack=deque([[r,c,1]])
        visited=set()
        visited.add((r,c))

        while stack:

            (r,c,l)=stack.popleft()

            for dr,dc,direction in [(-1,0,'U'),(1,0,'D'),(0,1,'R'),(0,-1,'L')]:
                if r+dr>s or r+dr<0 or c+dc>s or c+dc<0:
                    continue
                if (r+dr,c+dc) in visited:
                    continue
                if room_grid[r+dr][c+dc]=='#':
                    continue
                stack.append((r+dr,c+dc,l+1))
                visited.add((r+dr,c+dc))
                min_dist[(r+dr,c+dc)]=l+1
        cur_paths=dict()
        for (re,ce),direc2 in zip(starts,directions):
            cur_paths[direc2]=(min_dist[(re,ce)])
        min_paths[direc]=cur_paths
    return min_paths
    

for i,line in enumerate(f):
    prev_line=line
    if i%(2*size+5)==0:
        cur_room=line[-4]
        #print(cur_room)
        continue
    if line=='\n':
        continue
    line=line.replace('(','').replace(')','').replace('=','').replace('\n','')
    grid.append(line)
    if i%(2*size+5)==(1+size):
        rooms[cur_room]=[grid]
        grid=list()
    if i%(2*size+5)==(2+2*size):
        rooms[cur_room].append(grid)
        grid=list()        
f.close()




#Bepaal voor elke mundane room U->L,R,D etc etc
path_info=dict()
for room in rooms:
    paths=find_paths_mun(rooms[room][1])
    path_info[room]=paths

#Bepaal voor elke recursive room U->L,R,D
rec_paths=dict()
for room in rooms:
    rec_paths[room]=find_paths_rec(rooms[room][0],path_info)

    
#Itereer om steeds meer ruimte te maken
for recursive in range(0,8):
    old_paths=rec_paths.copy()
    rec_paths=dict()
    for room in rooms:
        rec_paths[room]=find_paths_rec(rooms[room][0],old_paths)
        

print("Part 1",rec_paths['T']['L']['R']-1)
print("Part 2")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))