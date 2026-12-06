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
def dist1(loc,id_locs,goals):
    #Je hebt een locatie met een bepaalde afstand tot ID1,2,3 
    x=loc[0]
    y=loc[1]
    dist0=abs(id_locs[0]-x)+abs(id_locs[1]-y)
    #Geef het totale verchil tussen de huidige distance en de gewenste distances
    return abs(goals-dist0)
def distance(loc,id_locs,goals):
    #Je hebt een locatie met een bepaalde afstand tot ID1,2,3 
    x=loc[0]
    y=loc[1]
    dist0=abs(id_locs[0]-x)+abs(id_locs[1]-y)
    dist1=abs(id_locs[2]-x)+abs(id_locs[3]-y)
    dist2=abs(id_locs[4]-x)+abs(id_locs[5]-y)
    #Geef het totale verchil tussen de huidige distance en de gewenste distances
    return abs(goals[0]-dist0)+abs(goals[1]-dist1)+abs(goals[2]-dist2)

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

#Vind de afstanden van 2026 naar ID1,ID2 en ID3
stack=deque([[2026,0]])
visited={2026}
found=[0,0,0]
while stack:
    loc,n=stack.popleft()
    for new_loc in conn[loc]:
        if new_loc in visited:
            continue
        visited.add(new_loc)
        stack.append([new_loc,n+1])
        if new_loc<4:
            found[new_loc-1]=n+1
            if found[0]*found[1]*found[2]>0:
                stack=deque([])
                break 

#Zoek de locatie van 2026
loc_known=[47,30,29,59,56,35] ##id1 x,y id2 x,y id3 x,y
#Startpunt is het midden van deze 3 punten
loc=[sum(loc_known[::2])//3,sum(loc_known[1::2])//3+1]
found_distances=found

#Optimaliseer voor een zo klein mogelijk verschil in huidige distance en goal distance
min_dist=1000
while min_dist>0:
    step=[0,0]
    #Kijk in 4 richtingen, welke kant is het gunstige om op te stappen?
    #Welke brengt ons het dichtst bij 3 kloppende totale afstanden
    for dr,dc in [[-1,0],[1,0],[0,1],[0,-1]]:
        new_loc=[loc[0]+dr,loc[1]+dc]
        new_dist=distance(new_loc,loc_known,found_distances)
        if new_dist<min_dist:
            step=[dr,dc]
            min_dist=new_dist
    loc=[loc[0]+step[0],loc[1]+step[1]]

#Checken of het niet toevallig de wel niet goede locatie is
grid=np.zeros((4,100,100))
for x in range(0,100):
    for y in range(0,100):
        grid[0][x][y]=distance([x,y],loc_known,found_distances)
        grid[1][x][y]=dist1([x,y],loc_known[0:2],found_distances[0])        
        grid[2][x][y]=dist1([x,y],loc_known[2:4],found_distances[1]) 
        grid[3][x][y]=dist1([x,y],loc_known[4:],found_distances[2]) 
        if distance([x,y],loc_known,found_distances)==0:
            print("Geen unieke oplossing met deze methode, score 0 ook op locatie:",x,y)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))