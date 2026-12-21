# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
from collections import deque
start_time = time.time_ns()

def combine_ranges(ranges):
    if len(ranges)<1:
        return []
    ranges.sort()
    combined = [ranges[0]]

    for lb, rb in ranges[1:]:
        last = combined[-1]
        if lb <= last[1] + 1:
            last[1] = max(last[1], rb)
        else:
            combined.append([lb, rb])
    return combined

def acc(reg):
    for instr in instructions:
        if len(instr)>5:
            if instr[7]=='>' and reg <= int(instr[8]): 
                continue
            if instr[7]=='<' and reg >= int(instr[8]): 
                continue       
            
        if instr[3]=='+': 
            reg = reg + int(instr[4])
        elif instr[3]=='-': 
            reg = int(instr[2]) - reg    
    return reg

instructions=list()
f = open("input.txt", "r")
for i,line in enumerate(f):
    line=line.replace('(','').replace(')','').replace('\n','')
    instr=line.split(' ')
    instructions.append(instr)
f.close()   

#Kijk achterstevoren welke 2026 op kunnen leveren
stack=deque([[2026,len(instructions)-1]])

prev_answers=[[2026,2026]]
ind=len(instructions)-1
while ind>=0:
    new_answers=list()
    instr=instructions[ind]
    for [lb,rb] in prev_answers:
        if len(instr)>5:
            
            #twee opties, if statement voldeed niet er gebeurde niets
            optie1_lb = lb
            optie1_rb = rb
            #Of hij voldeed wel en is aangepast
            if instr[3]=='+':
                optie2_lb = lb - int(instr[4])
                optie2_rb = rb - int(instr[4])
            elif instr[3]=='-':
                optie2_lb= int(instr[2]) - lb
                optie2_rb= int(instr[2]) - rb
            #Zet left bound en right bound in goede volgorde
            optie2_lb,optie2_rb=[min(optie2_lb,optie2_rb),max(optie2_lb,optie2_rb)]
            
            #Verifieer dat optie 1 inderdaad ---niet--- voldeed aan het statement
            #En of 2 wel voldeed aan het statement
            if instr[7]=='>':
                if optie1_lb <= int(instr[8]):
                    new_answers.append([lb,min(optie1_rb,int(instr[8]))])
                if optie2_rb > int(instr[8]):
                    new_answers.append([max(optie2_lb,int(instr[8])+1),optie2_rb])

            if instr[7]=='<':
                if optie1_rb >= int(instr[8]):
                    new_answers.append([max(int(instr[8]),optie1_lb),rb])
                if optie2_lb < int(instr[8]):
                    new_answers.append([optie2_lb,min(int(instr[8])-1,optie2_rb)])   

        else:
            #Als er geen if is, is er geen splitsing van opties.
            if instr[3]=='+':
                lb = lb - int(instr[4])
                rb = rb - int(instr[4])
            elif instr[3]=='-':
                lb = int(instr[2]) - lb
                rb = int(instr[2]) - rb
            new_answers.append([min(lb,rb),max(rb,lb)])

    ind-=1
    #Hersorteer en combineer de lijst van ranges
    prev_answers=combine_ranges(new_answers)

print("Part 1",acc(2026))
print("Part 2",sum(r - l + 1 for l, r in prev_answers))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))