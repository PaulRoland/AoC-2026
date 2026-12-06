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

def flip_rotate(flip_r,flip_c,rot,locations):
    locations_fr=list()
    for loc in locations:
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
        locations_fr.append(loc)
    return locations_fr

def get_flip_rotate(a,b,a_goal,b_goal):
    flip_r,flip_c,rotation=[False,False,0]    
    if a[0]-b[0]==b_goal[0]-a_goal[0]: #rij afstand klopt, maar is negatief
        flip_r=True
    if a[1]-b[1]==b_goal[1]-a_goal[1]: #kolom afstand klopt, maar is negatief
        flip_c=True
    if a[1]-b[1]==a_goal[0]-b_goal[0]: #rij afstand is kolom afstand richting 1 ->  rotatie
        rotation=1
    elif a[1]-b[1]==b_goal[0]-a_goal[0]: #rij afstand is kolom afstand richting 2 ->  rotatie
        rotation=-1 
    return flip_r,flip_c,rotation
    

for i,line in enumerate(f):
    line=line.replace('-',',').replace(')','').replace('=','').replace('\n','')
    ids=[int(d) for d in line.split(',')]
    ida=ids[0]

    #Maak de complete verbindingen in een dictionary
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

#Zoek een willekeurig hoekpunt, (2 verbindingen)
start=0
for ida in conn:
    if len(conn[ida])==2:
        start=ida
        break

#Vul de grid van lampjes in een willekeurige orientatie
max_length=int((len(conn)**0.5)) #Data is een vierkant, bereken lengte zijden
grid = np.zeros((max_length,max_length))
grid[0,0]=start
grid[0,1]=conn[start][0]
grid[1,0]=conn[start][1]

#Vul de linkerrand en bovenrand op een willekeurige manier, 'echte' orientatie is nog onbekend
visited={start,grid[0,1],grid[1,0]}
for drc in [[0,1],[1,0]]:
    stack=deque([grid[drc[0]][drc[1]]])
    [dr,dc]=drc            
    while stack:
        cur_id=stack.popleft()
        grid[dr,dc]=cur_id
        for new_id in conn[cur_id]:
            if new_id in visited:
                continue
            if len(conn[new_id])==3: #Ander punt op rand
                visited.add(new_id)
                stack.append(new_id)
                dc+=drc[1]
                dr+=drc[0]
            if len(conn[new_id])==2: #Hoekpunt
                visited.add(new_id)
                grid[dr+drc[0],dc+drc[1]]=new_id

#Vul de vlakken, je weet links en boven en welke je al gehad hebt. Randen zijn al gedaan hierboven
for rr in range(1,max_length):
    for cc in range(1,max_length):
        options_a=conn[grid[rr-1][cc]]
        options_b=conn[grid[rr][cc-1]]

        #Optie alleen toegestaan als zowel in A als B maar niet in visited
        #(Al geprobeerd in pure set notatie, maar dat was veel trager)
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
flip_r,flip_c,rotation=get_flip_rotate(a, b, a_goal, b_goal)
#Flip en roteer datapunten
a,b,c,d=flip_rotate(flip_r,flip_c,rotation,[a,b,c,d])

#Niet 100% zeker of dit nog een keer nodig is, op mijn input niet
#Bepaal flip/rotatie op basis van afstanden B-C (afstanden goal x en y moeten niet hetzelfde zijn hiervoor)
flip_r,flip_c,rotation=get_flip_rotate(b, c, b_goal, c_goal)
#Flip en roteer datapunten
a,b,c,d=flip_rotate(flip_r,flip_c,rotation,[a,b,c,d])

#Rotatie en flip kloppen nu, verschuif grid terug zodat a matched met a_goal
offset_r=a_goal[0]-a[0]
offset_c=a_goal[1]-a[1]
print("Part 1",int(grid[20][20])) #Midden hangt niet af van orientatie, dus altijd 20,20
print("Part 2",str(offset_r+d[0])+','+str(offset_c+d[1]))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
