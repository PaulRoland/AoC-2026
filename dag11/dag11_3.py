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
    #print("input")
    #print(ranges)
    total=list()
    for [l,r] in ranges[:]:
        total.append([l,-1])
        total.append([r,1])
    total.sort()
    
    total_ranges=list()
    count=1
    last=-99999
    for [n,inf] in total:
        count+=inf
        if count==0 and inf==-1:
            if last==n:
                total_ranges=total_ranges[:-1]
            else:
                total_ranges.append(n)
                
        elif count==1 and inf==1:
            last=n
            total_ranges.append(n)
            
    total_ranges2=list()
    for l,r in zip(total_ranges[::2],total_ranges[1::2]):
        total_ranges2.append([l,r])
    #print(total_ranges2)
    #Combine
    combined=[total_ranges2[0]]
    for start,end in total_ranges2:
        last=combined[-1]
        if start==last[0]+1:
            combined[-1][1]=end
        else:
            combined.append([start,end])
    
    return combined

def merge_ranges(ranges):
    if not ranges:
        return []
    sorted_ranges = sorted(ranges)
    merged = [list(sorted_ranges[0])]

    for start, end in sorted_ranges[1:]:
        last = merged[-1]
        if start <= last[1] + 1:
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])

    return [(s, e) for s, e in merged]


p1=0
p2=0
f = open("input.txt", "r")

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
            #Verifieer dat optie 1 inderdaad ---niet--- voldeed
            if instr[7]=='>':
                check_1_lb = optie1_lb <= int(instr[8])
                check_1_rb = optie1_rb <= int(instr[8])
                if check_1_lb and check_1_rb:
                    new_answers.append([lb,rb])
                elif check_1_lb: 
                    new_answers.append([lb,int(instr[8])])
                    #print("randgeval 1a")
                elif check_1_rb:
                    new_answers.append([int(instr[8])+1,rb])
                    print("randgeval 1b")

            if instr[7]=='<':
                check_1_lb = optie1_lb >= int(instr[8])
                check_1_rb = optie1_rb >= int(instr[8])
                if check_1_lb and check_1_rb:
                    new_answers.append([lb,rb])
                elif check_1_rb:
                    new_answers.append([int(instr[8]),rb])
                    #print("randgeval 2b")
                    
                    
                    
            #Of hij voldeed wel en is aangepast
            if instr[3]=='+':
                optie2_lb = lb - int(instr[4])
                optie2_rb = rb - int(instr[4])
            elif instr[3]=='-':
                optie2_lb= int(instr[2]) - lb
                optie2_rb= int(instr[2]) - rb
            
            [a,b]=[optie2_lb,optie2_rb]
            optie2_lb=min(a,b)
            optie2_rb=max(a,b)
            
            #Verifieer dat optie 2 wel voldeed
            if instr[7]=='>':
                check_2_lb = optie2_lb > int(instr[8])
                check_2_rb = optie2_rb > int(instr[8])
                if check_2_lb and check_2_rb:
                    new_answers.append([optie2_lb,optie2_rb])
                elif check_2_rb:
                    new_answers.append([int(instr[8])+1,optie2_rb])
                    #print("randgeval 3")
                    
  
            if instr[7]=='<':
                check_2_lb = optie2_lb < int(instr[8])
                check_2_rb = optie2_rb < int(instr[8])
                if check_2_lb and check_2_rb:
                    new_answers.append([optie2_lb,optie2_rb])
                elif check_2_lb or check_2_rb:
                    new_answers.append([optie2_lb,int(instr[8])-1])
                    #print("randgeval 4")

        else:
            #print("Geen splitsing opties")
            if instr[3]=='+':
                lb = lb - int(instr[4])
                rb = rb - int(instr[4])
            elif instr[3]=='-':
                lb = int(instr[2]) - lb
                rb = int(instr[2]) - rb
            new_answers.append([min(lb,rb),max(rb,lb)])
    #print(ind)
    #print(new_answers)
    ind-=1
    prev_answers=merge_ranges(new_answers)
    #print("Combined")
    print(ind, len(prev_answers))

    
total_ids = sum(e - s + 1 for s, e in prev_answers)
print("Part 1",acc(2026))
print("Part 2",total_ids)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))