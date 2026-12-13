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
f = open("test.txt", "r")

def acc(reg):
    for instr in instructions:
        if len(instr)>5:
            if instr[7]=='>':
                if reg <= int(instr[8]):
                    #print(reg,"False")
                    continue
            if instr[7]=='<':
                if reg >= int(instr[8]):
                    #print(reg,"False")
                    continue            
                
        if instr[3]=='+':
            reg = reg + int(instr[4])
        elif instr[3]=='-':
            reg = int(instr[2]) - reg    
    
    return reg


instructions=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('\n','')
    instr=line.split(' ')
    instructions.append(instr)
f.close()   


#Kijk reverse welke 2026 op kunnen leveren
stack=deque([[2026,len(instructions)-1]])
answers=list()

answers_groups=[[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[]]

while stack:
    reg,ind = stack.popleft()
    print(reg,ind)
    if ind==-1:
        answers.append(reg)
        continue
    
    instr=instructions[ind]

    if len(instr)>5:
        #twee opties, if statement voldeed niet er gebeurde niets
        optie1 = reg
        #Of hij voldeed wel en is aangepast
        if instr[3]=='+':
            optie2 = reg - int(instr[4])
        elif instr[3]=='-':
            optie2 = int(instr[2]) - reg
        print("opties")
        print(optie1,optie2)
        print(instr)
        #Verifieer dat optie 1 inderdaad ---niet--- voldeed
        if instr[7]=='>':
            if optie1 <= int(instr[8]):
                stack.append([optie1,ind-1])
                answers_groups[ind].append(optie1)
        if instr[7]=='<':
            if optie1 >= int(instr[8]):
                stack.append([optie1,ind-1])
                answers_groups[ind].append(optie1)
        #Verifieer dat optie 2 wel voldeed
        if instr[7]=='>':
            if optie2 > int(instr[8]):
                stack.append([optie1,ind-1])
                answers_groups[ind].append(optie2)
        if instr[7]=='<':
            if optie2 < int(instr[8]):
                stack.append([optie1,ind-1])
                answers_groups[ind].append(optie2)
    else:
        print("Geen opties")
        if instr[3]=='+':
            reg = reg - int(instr[4])
        elif instr[3]=='-':
            reg = int(instr[2]) - reg
        stack.append([reg,ind-1])
        answers_groups[ind].append(reg)
    

print("Part 1",acc(2026))
print("Part 2",len(answers))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))