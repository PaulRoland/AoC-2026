# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()

def sort_matrix(matrix,index):  
    matrix=sorted(matrix,key = lambda x: index[pivot(x,index)[0]])    
    return matrix

def pivot(row,index):
    min_element,value='ans',0
    for elem1 in row:
        val=row[elem1]
        if index[elem1]<=index[min_element]:
            min_element=elem1
            value=val
    return min_element,value
        
def multiply(a,n):
    return {elem:a[elem]*n for elem in a}

def substract(a,b):
    substracted=dict()
    unique_keys=set(a.keys()).union(set(b.keys()))
    for elem in list(unique_keys):
        if elem in a and elem in b:
            #antwoord mag wel 0 zijn, als a[elem]-b[elem] ongeveer 0 is, niet meer laten zien.
            if abs(a[elem]-b[elem])>0.00001 or elem=='ans':
                substracted[elem]=a[elem]-b[elem]
        if elem in a and elem not in b:
            substracted[elem]=a[elem]
        if elem not in a and elem in b:
            substracted[elem]=-b[elem]
         
    #print("Sub",substracted)
    return substracted

def echelon(matrix,index):
    #sorteer de matrix op basis van pivot. Volgorde van elementen staat in index.
    matrix=sort_matrix(matrix,index)
    while True:
        retry=False
        for n,row_n in enumerate(matrix):
            row_n=matrix[n]
            pivot_n,vn=pivot(row_n,index)
            for m,row_m in enumerate(matrix):
                #Niet kijken naar regels eerder dan regel n
                if m<=n:
                    continue
                
                #Bepaal pivot van m
                pivot_m,vm=pivot(row_m,index)
                #Als pivot_m <= pivot_n dan is de matrix niet in echelon form
                if index[pivot_m]<=index[pivot_n]:
                    retry=True
                    #Als twee rijen dezelfde pivot hebben, haal dan een rij van de andere af.
                    if pivot_m==pivot_n:
                        matrix[m]=substract(matrix[m],multiply(matrix[n],vm/vn))
                    #Verkeerde volgore van rijen wordt opgelost bij de volgende sortering

        if retry==True:
            #Als er iets is aangepast gaan we opnieuw kijken, maar eerst even sorteren
            matrix=sort_matrix(matrix,index)
        else:
            break
    return matrix
 
def calculate(matrix,key):
    if key not in matrix:
        return 0
    waarde=matrix[key]['ans']
    pivot_value=matrix[key][key]
    #Stuur waarde terug
    if len(matrix[key])==2:
        return waarde/pivot_value
    
    #Berekening
    for key2 in matrix[key]:
        if key2==key or key2=='ans':
            continue
        waarde-=calculate(matrix,key2)*matrix[key][key2]
    value=waarde/pivot_value
    
    return value

keys=set()

matrix=list()
f = open("input.txt", "r")
index=list()
for i,line in enumerate(f):
    inst=line.replace('\n','').split(' ')
    if 'between' in line:        #C tussen A en B, C=A+B / 2  2C=A+B  A+B-2C=0 of 2C-A-B
        a,b,c=inst[3],inst[5],inst[0]
        matrix.append({a:1,b:1,c:-2,'ans':0})
        index.extend([a,b,c])
    if 'is at' in line:
        a=inst[0]
        [x,y]=[int(d) for d in inst[3].split(',')]
        matrix.append({a:1,'ans':complex(x,y)})
        index.append(a)
    if 'from' in line:        #a is punt punt from b        #a is b+delta        #a-b=-delta
        [a,b]=[inst[0],inst[-1]]
        [x,y]=[int(d) for d in inst[2].split(',')]
        matrix.append({a:1,b:-1,'ans':complex(x,y)})
        index.extend([a,b])
f.close()

index={ind:n for n,ind in enumerate(list(set(index)))}
index['ans']=len(index) #Antwoorden staan achterin de matrix

matrix=echelon(matrix,index)

matrix={pivot(row,index)[0]:row for row in matrix}
p1=calculate(matrix, 'SHOVEL')
p2=calculate(matrix, 'X')

print("Part 1",str(int(p1.real))+','+str(int(p1.imag)),'SHOVEL')
print("Part 2",str(int(p2.real))+','+str(int(p2.imag)),'X')
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))