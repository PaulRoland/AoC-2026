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
trees=set()
for row,line in enumerate(f):
    for col,s in enumerate(line):
        if s=='#':
            trees.add((row,col))
            
f.close()

for (ra,ca) in trees:
    for (rb,cb) in trees:
        if ra==rb and ca==cb:
            continue

        #Bereken locatie van hoek 3
        rc=ra+(cb-ca)
        cc=ca-(rb-ra)
        #Bereken locatie van hoek 4
        rd=rc+(rb-ra)
        cd=cc+(cb-ca)

        #Kijk of de bomen bestaan
        if (rc,cc) in trees and (rd,cd) in trees:
            p2+=1
            #Kijk of hij recht op het grid is
            if (ra==rb or ca==cb):
                p1+=1
            
        
        
#Compenseer voor het feit dat je vierkanten meerdere keren telt
print("Part 1",p1//4)
#Compenseer voor het feit dat je vierkanten meerdere keren telt
print("Part 2",p2//4)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))