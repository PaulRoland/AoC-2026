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
f = open("input.txt", "r")
id_count=dict()
for line in f:
    id_to_add=int(line)
    if id_to_add in id_count:
        id_count[id_to_add]+=1
    else:
        id_count[id_to_add]=1
f.close()

id_list=list()
for elem in id_count:
    id_list.append([id_count[elem],elem])
id_list.sort()

print("Part 1",id_list[-1][1]*id_list[-2][1]*id_list[-3][1])
print("Part 2",id_list[0][1]*id_list[1][1]*id_list[2][1])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))