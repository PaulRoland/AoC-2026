# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
from collections import deque
start_time = time.time_ns()

f = open("input.txt", "r")
for line in f:
    btns=line.replace('[','').replace(']','').replace('\n','').split(' ')
f.close()

def press(btn,value):
    if len(btn)==1:
        return value*10+int(btn)
    if btn[0]=='*':
        return value*int(btn[1])
    if btn[0]=='/':
        return value//int(btn[1])
    if btn=='oct':
        return int(str(oct(value)[2:]))
    if btn=='bksp':
        if value>9:
            return int(str(value)[:-1])
        return 0
    if btn[1]=='-': #bijvoorbeeld '1->9':
        return int(str(value).replace(btn[0],btn[3]))

stack=deque([[0,0]])
all_digits=set()
all_n3=set()
max_n=0
while stack:
    value,n=stack.popleft()
    #Nieuwe getallen toevoegen aan de stack
    for btn in btns:
        new_val=press(btn,value)
        #Te groot niet opslaan en niet doorgaan
        if new_val>9999:
            continue
        #Dit getal al gehad, niet doorgaan
        if new_val in all_digits:
            continue
        max_n=max(max_n,n+1)
        stack.append([new_val,n+1])
        all_digits.add(new_val)
        
        #p1, alle waardes die je in 3 keer drukken kan bereiken
        if n<3:
            all_n3.add(new_val)

print("Part 1",sum(list(all_n3)))
print("Part 2",sum(list(all_digits)))
print("Max",max_n,"presses")
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
