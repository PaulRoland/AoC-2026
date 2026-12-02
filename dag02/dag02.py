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

points={'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
cur='r'
f = open("input.txt", "r")
for line in f:
    instr=list(line)
    for n in line:
        if cur==n:
            p1+=6
        else:
            p1+=(points[n]-points[cur])%6
            cur=n
f.close()

p2=6*len(line)-5


print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))