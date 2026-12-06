# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()
from collections import deque
import numpy as np
p1=0
p2=0
f = open("input.txt", "r")
conn=dict()

def flip_rotate(flip_r,flip_c,rot,loc):
    if flip_r==True: #spiegel de rows
        loc[0]=-loc[0]

    if flip_c==True: #spiegel de columns
        loc[1]=-loc[1]
    
    if rotation==1: #Draai de ene kant op
        loc=loc[::-1]
        loc[1]=-loc[1]
  
    if rotation==-1: #Draai de andere kant op
        loc=loc[::-1]
        loc[0]=-loc[0]

    return loc
    

for i,line in enumerate(f):
    line=line.replace('-',',').replace(')','').replace('=','').replace('\n','')
    ids=[int(d) for d in line.split(',')]
    ida=ids[0]
    for idb in ids[1:]: 
        if ida in conn:
            conn[ida].append(idb)
        else:
            conn[ida]=[idb]
        if idb in conn:
            conn[idb].append(ida)
        else:
            conn[idb]=[ida]              
    
f.close()

starts=list()
for ida in conn:
    if len(conn[ida])==2:
        starts.append(ida)

max_length=int((len(conn)**0.5)) #Data is een vierkant, bereken lengte zijden
max_dist=max_length-1 #Je hoeft nooit verder dan de lengte zijden -1 te lopen naar het centrum

reachables=list()
for n,ida in enumerate(starts):
    visited={ida}
    stack=deque([[ida,0]])
    
    while stack:
        cur_id,dist=stack.popleft()
        #Nieuwe vertakkingen
        for new_id in conn[cur_id]:
            if new_id in visited: #Bezoek geen bezochte plekken
                continue

            if dist+1<=max_dist:
                visited.add(new_id)
                stack.append([new_id,dist+1])
    reachables.append(visited)
r=reachables

#midden is enige punt wat je binnen n stappen kan bereiken vanaf alle hoeken
print("Part 1",list(r[0].intersection(r[1]).intersection(r[2]).intersection(r[3]))[0])


#Vul de grid van lampjes in een willekeurige orientatie
grid = np.zeros((max_length,max_length))
grid[0,0]=starts[0]
grid[0,1]=conn[starts[0]][0]
grid[1,0]=conn[starts[0]][1]

#Vul een rand op een manier
stack=deque([grid[0,1]])
dc=1
visited={starts[0],grid[0,1],grid[1,0]}

while stack:
    cur_id=stack.popleft()
    grid[0,dc]=cur_id
    for new_id in conn[cur_id]:
        if new_id in visited:
            continue
        if len(conn[new_id])==3:
            visited.add(new_id)
            stack.append(new_id)
            dc+=1
        if len(conn[new_id])==2:
            visited.add(new_id)
            grid[0,dc+1]=new_id
            
#Vul de andere rand op bijbehorende manier
stack=deque([grid[1,0]])
dr=1
while stack:
    cur_id=stack.popleft()
    grid[dr,0]=cur_id
    for new_id in conn[cur_id]:
        if new_id in visited:
            continue
        
        if len(conn[new_id])==3:
            visited.add(new_id)
            stack.append(new_id)
            dr+=1
        if len(conn[new_id])==2:
            visited.add(new_id)
            grid[dr+1,0]=new_id

#Vul de vlakken, je weet links en boven en welke je al gehad hebt
for rr in range(1,max_length):
    for cc in range(1,max_length):
        if grid[rr,cc]!=0:
            continue

        options_a=conn[grid[rr-1][cc]]
        options_b=conn[grid[rr][cc-1]]

        for option in set(options_a).intersection(set(options_b)):
            if option in visited:
                continue
            grid[rr][cc]=option
            visited.add(option)
            break

#Vind locaties van a (ID1) b(ID2), c(ID3) en D[2026] in grid
a=[int(dd) for dd in np.where(grid==1)]
b=[int(dd) for dd in np.where(grid==2)]
c=[int(dd) for dd in np.where(grid==3)]
d=[int(dd) for dd in np.where(grid==2026)]

#targets per ID
a_goal=[47,30]
b_goal=[29,59]
c_goal=[56,35]


#Bepaal flip/rotatie op basis van afstanden A-B (afstanden goal x en y moeten niet hetzelfde zijn hiervoor)
flip_r,flip_c,rotation=[False,False,0]

if a[0]-b[0]==b_goal[0]-a_goal[0]: #rij afstand klopt, maar is negatief
    flip_r=True
if a[1]-b[1]==b_goal[1]-a_goal[1]: #kolom afstand klopt, maar is negatief
    flip_c=True
elif a[1]-b[1]==a_goal[0]-b_goal[0]: #rij afstand is kolom afstand ->  rotatie
    rotation=1
elif a[1]-b[1]==b_goal[0]-a_goal[0]:
    rotation=-1 

#Flip en roteer datapunten
a=flip_rotate(flip_r,flip_c,rotation,a)
b=flip_rotate(flip_r,flip_c,rotation,b)
c=flip_rotate(flip_r,flip_c,rotation,c)
d=flip_rotate(flip_r,flip_c,rotation,d)
#print(flip_r,flip_c,rotation)

#Niet 100% zeker of dit nog een keer nodig is, op mijn input niet
#Bepaal flip/rotatie op basis van afstanden B-C (afstanden goal x en y moeten niet hetzelfde zijn hiervoor)
flip_r,flip_c,rotation=[False,False,0]

if b[0]-c[0]==c_goal[0]-b_goal[0]: #rij afstand klopt, maar is negatief
    flip_r=True
if b[1]-c[1]==c_goal[1]-b_goal[1]: #kolom afstand klopt, maar is negatief
    flip_c=True
elif b[1]-c[1]==b_goal[0]-c_goal[0]: #rij afstand is kolom afstand ->  rotatie
    rotation=1
elif b[1]-c[1]==c_goal[0]-b_goal[0]:
    rotation=-1 

#Flip en roteer datapunten
a=flip_rotate(flip_r,flip_c,rotation,a)
b=flip_rotate(flip_r,flip_c,rotation,b)
c=flip_rotate(flip_r,flip_c,rotation,c)
d=flip_rotate(flip_r,flip_c,rotation,d)
#print(flip_r,flip_c,rotation)


#Rotatie en flip kloppen nu, verschuif grid terug zodat a matched met a_goal
offset_r=a_goal[0]-a[0]
offset_c=a_goal[1]-a[1]

print("Part 2",str(offset_r+d[0])+','+str(offset_c+d[1]))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))