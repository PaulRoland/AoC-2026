# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()

def has_fake_loop(grid,goal_length,changed):
    visited=set()
    for (r,c) in changed:       
        if (r,c) in visited:
            continue
        if grid[(r,c)]=='.' or grid[(r,c)]=='#':
            continue
    
        loop_length,closed,_,_,_,new_visit=get_loop_length(grid,r,c)
        
        #Voeg alle bezochte plekken toe om niet nog een keer te controleren
        for elem in new_visit:
            visited.add(elem)
            
        if closed==True and loop_length==goal_length:
            return 0
        if closed==True and loop_length<goal_length:
            return 1
    return 0
        
def get_loop_length(grid,rstart,cstart):
    #Dag10 2023
    allowed_dirs={
        '-':[[0,-1],[0,1]],
        '|':[[1,0],[-1,0]],
        'J':[[0,-1],[-1,0]],
        'F':[[1,0],[0,1]],
        'L':[[-1,0],[0,1]],
        '7':[[0,-1],[1,0]]}
    
    r,c=rstart,cstart
    visited=set()
    cur_dir=allowed_dirs[grid[(r,c)]][0]
    length=0

    while True:
        if length>0 and r==rstart and c==cstart:
            return length,1,r,c,cur_dir,visited
        
        length+=1
        s=grid[(r,c)]
        visited.add((r,c))
        if s=='.':
            return length,0,r,c,cur_dir,visited
        
        for [dr,dc] in allowed_dirs[s]:
            #Ga niet in dezelfde richting terug
            if dr==-cur_dir[0] and dc==-cur_dir[1]:
                continue 
            cur_dir=[dr,dc]
            break
  
        r+=cur_dir[0]
        c+=cur_dir[1]
        continue

def get_directions(grid,r,c,):
    ##Get options for current location
    up,down,left,right=True,True,True,True
    cup,cdown,cleft,cright=False,False,False,False
    
    if (r-1,c) in grid:
        val=grid[(r-1,c)]
        if val=='#' or val=='-' or val=='J' or val=='L':
            up=False
        if val=='F' or val=='7' or val=='|':
            cup=True
    else:
        up=False
    if (r+1,c) in grid:
        val=grid[(r+1,c)]
        if val=='#' or val=='-' or val=='F' or val=='7':
            down=False
        if val=='J' or val=='L' or val=='|':
            cdown=True
    else:
        down=False
    
    if (r,c-1) in grid:
        val=grid[(r,c-1)]
        if val=='#' or val=='|' or val=='7' or val=='J':
            left=False
        if val=='F' or val=='L' or val=='-':
            cleft=True
    else:
        left=False
    
    if (r,c+1) in grid:
        val=grid[(r,c+1)]
        if val=='#' or val=='|' or val=='F' or val=='L':
            right=False
        if val=='J' or val=='7' or val=='-':
            cright=True
    else:
        right=False
    return [up,down,left,right,cup,cdown,cleft,cright]

def get_options(up,down,left,right,cup,cdown,cleft,cright):
    options=list()
    #print(up,down,left,right,cup,cdown,cleft,cright)
    if cup:
        if down:
            options.append('|')
        if left:
            options.append('J')
        if right:
            options.append('L')
        return options
    
    if cdown:
        if up:
            options.append('|')
        if left:
            options.append('7')
        if right:
            options.append('F')
        return options   
    
    if cleft:
        if right:
            options.append('-')
        if up:
            options.append('J')
        if down:
            options.append('7')            
        return options
    
    if cright:
        if left:
            options.append('-')
        if up:
            options.append('L')
        if down:
            options.append('F')
        #print("connected options",options)
        return options
    
    options=list()
    if up and down:
        options.append('|')
    if up and right:
        options.append('L')
    if up and left:
        options.append('J')
    if right and left:
        options.append('-')
    if down and right:
        options.append('F')
    if down and left:
        options.append('7')
    return options


def try_grid(grid,goal_length,depth):
    count_dot=0
    for r in range(0,140):
        for c in range(0,140):
            if grid[(r,c)]=='.':
                count_dot+=1
    
    #Niets meer op te lossen
    if count_dot==0:
        return grid,1
    
    for r in range(0,140):
        for c in range(0,140):
            #print(r,c)
            if grid[(r,c)]!='.':
                continue
            
            [up,down,left,right,cup,cdown,cleft,cright]=get_directions(grid,r,c)
            options=get_options(up,down,left,right,cup,cdown,cleft,cright)
    
            real_opt=list()
            for opt in options:
                new_grid=grid.copy()
                new_grid[(r,c)]=opt
                #Redeneer zover mogelijk door zonder aannames
                new_grid,valid=deduce_grid(new_grid)
                if valid==0: #Als een ongeldig plekje is gevonden
                    #print("Invalid")
                    continue
                
                #Kijk of er een kleine loop zit in een van de gededuceerde vakjes
                #dan heeft het geen zin om door te gaan met deze wijziging
                changed={(r,c)}
                if has_fake_loop(new_grid,goal_length,changed):
                #if has_fake_loop(new_grid,goal_length,{(r,c)}):
                    #print("hier eruit",depth)
                    continue
                real_opt.append([opt,r,c])
            
            #Kijk of er vakje is met exact 1 oplossing die zorgt voor iets zonder loops, dan is dit degene om mee door te gaan
            if len(real_opt)==1:
                print("Found",r,c,count_dot)
                [opt,r,c]=real_opt[0]
                new_grid=grid.copy()
                new_grid[(r,c)]=opt
                new_grid,valid=deduce_grid(new_grid)
                grid_end,succes = try_grid(new_grid,goal_length,depth+1)            
    
                #print("Succes:",succes)
                if succes==1:
                    #print("Succes")
                    return grid_end,1
                #print("Closed",r,c,opt)
    
    return grid,1

def get_points(grid):
    total=0
    points={'|':2,'-':3,'F':5,'7':7,'L':11,'J':13,'.':0,'#':0}
    for (r,c) in grid:
        total+=(1+r+c*1000)*points[grid[(r,c)]]
    return total

def draw_grid(grid):
    damaged=0
    for r in range(0,int(len(grid)**0.5)):
        string=''
        for c in range(0,int(len(grid)**0.5)):
            string+=grid[(r,c)]
            if s=='.':
                damaged+=1
        print(string)
    #print(damaged)    
   
def deduce_grid(grid):
    determined=1
    while determined>0:
        determined=0
        for r,c in grid:
            if grid[(r,c)]!='.':
                continue
            
            up,down,left,right=True,True,True,True
            cup,cdown,cleft,cright=False,False,False,False
            
            if (r-1,c) in grid:
                val=grid[(r-1,c)]
                if val=='#' or val=='-' or val=='J' or val=='L':
                    up=False
                if val=='F' or val=='7' or val=='|':
                    cup=True
            else:
                up=False
            if (r+1,c) in grid:
                val=grid[(r+1,c)]
                if val=='#' or val=='-' or val=='F' or val=='7':
                    down=False
                if val=='J' or val=='L' or val=='|':
                    cdown=True
            else:
                down=False
    
            if (r,c-1) in grid:
                val=grid[(r,c-1)]
                if val=='#' or val=='|' or val=='7' or val=='J':
                    left=False
                if val=='F' or val=='L' or val=='-':
                    cleft=True
            else:
                left=False
    
            if (r,c+1) in grid:
                val=grid[(r,c+1)]
                if val=='#' or val=='|' or val=='F' or val=='L':
                    right=False
                if val=='J' or val=='7' or val=='-':
                    cright=True
            else:
                right=False
            
            if sum([cup,cdown,cleft,cright])>2:
                return grid,0
            
            if sum([cup,cdown,cleft,cright])==2:
                #print("determined from connections")
                determined+=1
                if cup and cdown:
                    grid[(r,c)]='|'
                if cleft and cright:
                    grid[(r,c)]='-'
                if cup and cleft:
                    grid[(r,c)]='J'            
                if cup and cright:
                    grid[(r,c)]='L'        
                if cdown and cleft:
                    grid[(r,c)]='7'
                if cdown and cright:
                    grid[(r,c)]='F'
                continue
            
            if sum([up,down,left,right])==2:
                #print("determined")
                determined+=1
                if up and down:
                    grid[(r,c)]='|'
                if left and right:
                    grid[(r,c)]='-'
                if up and left:
                    grid[(r,c)]='J'            
                if up and right:
                    grid[(r,c)]='L'        
                if down and left:
                    grid[(r,c)]='7'
                if down and right:
                    grid[(r,c)]='F'
                continue    
    return grid,1

       
p1=0
p2=0
f = open("input.txt", "r")
grid=dict()
for r,line in enumerate(f):
    line=line.replace('\n','')
    for c, s in enumerate(line):
        grid[(r,c)]=s
f.close()

grid,valid = deduce_grid(grid)
p1 = get_points(grid)
#draw_grid(grid)


blocked=0
for (r,c) in grid:
    if grid[(r,c)]=='#':
        blocked+=1 
goal_length=len(grid)-blocked

grid,succes=try_grid(grid,goal_length,0)

#draw_grid(grid)
p2= get_points(grid)

print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))