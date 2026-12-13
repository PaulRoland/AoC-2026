# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()
p1=0
p2=0

def print_matrix(matrix):
    print("Matrix nu")
    for line in matrix[:10]:
        string='' 
        for value in line[:10]:
            if value>=0:
                string+=' '
            string+=str(int(value))
            string+=' '
        string+=str(line[-1].real)
        print(string)

def sort_matrix(matrix):
    for n,mline in enumerate(matrix):
        #als eerste element kleiner is dan *-1
        reverse=False
        for val in mline:
            if val==0:
                continue
            if val<0:
                reverse=True
            break
        if reverse==True:
            mline=[val*-1 for val in mline]
            matrix[n]=mline
    matrix.sort(reverse=True)
    return matrix

def pivot(row):
    #print("pivot")
    #print(row)
    for n,value in enumerate(row):
        if value!=0:
            return n,value
    print(row)
    return 999999,0
        
def multiply(row,n):
    return [v1*n for v1 in row]

def substract(a,b):
    return [v1-v2 for v1,v2 in zip(a,b)]

def echelon(matrix):
    echelon_form=False
    matrix=sort_matrix(matrix)
    
    while True:
        #matrix=sort_matrix(matrix)
        print("going again")
        good_from=0
        retry=False
        for n in range(good_from,len(matrix)):
            row_n=matrix[n]
            echelon_form=True
            pivot_n,vn=pivot(row_n)
            for m,row_m in enumerate(matrix):
                #print(row_m)
                if m<=n:
                    continue
                pivot_m,vm=pivot(row_m)
                if pivot_m<=pivot_n:
                    good_from=m-1
                    echelon_form=False
                    break
            if echelon_form==False:
                retry=True
                print("Rij",n,"is niet goed door rij",m)
                #print_matrix(matrix)
                #print_matrix(matrix)
                #print(multiply(matrix[m],vn//vm))
                if pivot_m==pivot_n:
                    if pivot_m==999999:
                        break
                    #print("Substracting",m,n)
                    #print("Before substract")
                    #print_matrix(matrix)
                    #print(n,m,pivot_n,pivot_m)
                    #print(row_m)
                    #print(row_n)
                    matrix[m]=substract(matrix[m],multiply(matrix[n],vm/vn))
                    #
                    #print("After substract")
                    #print_matrix(matrix)
                new_pivot_m,_= pivot(matrix[m])
                for l,row_l in enumerate(matrix):
                    pivot_l,vl=pivot(row_l)
                    if new_pivot_m<pivot_l:
                        #print("swap",m,"to before",l,new_pivot_m,pivot_l)
                        #print(matrix[:m])
                        #print(matrix[m+1:l])
                        #print(matrix[l:])
                        new_matrix=matrix[:m]
                        new_matrix.extend(matrix[m+1:l])
                        new_matrix.append(matrix[m])
                        new_matrix.extend(matrix[l:])
                        matrix=new_matrix
                        #print("After swap")
                        #print_matrix(matrix)
                        #print(matrix)
                        break
                
                

        if retry==True:
            print("Resorting")
            matrix=sort_matrix(matrix)
        else:
            break
    #print_matrix(matrix)
    return matrix
        #print(matrix)
 
def calculate(matrix,index_list,key):
    if key not in index_list:
        return 0
        
    index=index_list[key]
    
    values=[0 for v in matrix[0]]
    #print(values)
    
    for row_n in range(0,len(matrix))[::-1]:
        #print(row_n)
        row=matrix[row_n]
        #Rechtstreekse waarde, makkelijk

        #Berekening
        pivot_col,pivot_value=pivot(row)
        waarde=row[-1]
        for m,waarde_m in enumerate(row[:-1]):
            if m<=pivot_col:
                continue
            waarde-=waarde_m*values[m]
        values[pivot_col]=waarde/pivot_value
        
        if pivot_col==index:

            return values[pivot_col]
    
    return values

keys=set()
f = open("input.txt", "r")
for i, line in enumerate(f):
    line=line.replace('(','').replace(')',' ').replace('=','').replace('\n','')
    inst=line.split(' ')
    if 'between' in line:
        [a,b]=sorted([inst[3],inst[5]])
        c=inst[0]
        keys.add(a)
        keys.add(b)
        keys.add(c)
    if 'is at' in line:
        a=inst[0]
        keys.add(a)
    if 'from' in line:
        [a,b]=[inst[0],inst[-1]]
        keys.add(a)
        keys.add(b)
f.close()
index=dict()
for n,key in enumerate(keys):
    index[key]=n
size=n+1

#index={'SHOVEL':0,'A':1,'B':2,'C':3,'D':4,'E':5,'F':6,'G':7,'H':8}
matrix=list()
values=[0 for a in range(0,size)]
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')',' ').replace('=','').replace('\n','')
    #print(line)
    inst=line.split(' ')
    matrix_line=[0 for a in range(0,size+1)] 
    if 'between' in line:
        #C tussen A en B, C=A+B / 2  2C=A+B  A+B-2C=0 of 2C-A-B
        [a,b]=sorted([inst[3],inst[5]])
        c=inst[0]

        matrix_line[index[a]]=1
        matrix_line[index[b]]=1
        matrix_line[index[c]]=-2
        matrix.append(matrix_line)

    if 'is at' in line:
        a=inst[0]
        [x,y]=[int(d) for d in inst[3].split(',')]
        values[index[a]]=x#complex(x,y)
        matrix_line[index[a]]=1
        matrix_line[-1]=complex(x,y)
        matrix.append(matrix_line)

    if 'from' in line:
        #a is punt punt from b
        #a is b+delta
        #a-b=-delta
        [a,b]=[inst[0],inst[-1]]
        [x,y]=[int(d) for d in inst[2].split(',')]
        matrix_line[index[a]]=1
        matrix_line[index[b]]=-1
        matrix_line[-1]=complex(x,y)
        matrix.append(matrix_line)
      
f.close()

#print_matrix(matrix)
matrix=echelon(matrix)

p1=calculate(matrix, index, 'SHOVEL')
p2=calculate(matrix, index, 'X')

print("Part 1",str(int(p1.real))+','+str(int(p1.imag)),'SHOVEL')
print("Part 2",str(int(p2.real))+','+str(int(p2.imag)),'X')
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))