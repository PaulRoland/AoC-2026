# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
from collections import Counter
start_time = time.time_ns()
p1=0
p2=0
f = open("input.txt", "r")
id_list_start=list()
for line in f:
    id_list_start.append(int(line))
f.close()

id_count=Counter(id_list_start)
id_list=list()
for elem in id_count:
    id_list.append([id_count[elem],elem])
id_list.sort()

print("Part 1",id_list[-1][1]*id_list[-2][1]*id_list[-3][1])
print("Part 2",id_list[0][1]*id_list[1][1]*id_list[2][1])
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))