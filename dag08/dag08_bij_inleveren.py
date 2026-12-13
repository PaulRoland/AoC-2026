# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
start_time = time.time_ns()

    
seed='gwcsktvn'
pstart=1573
p_length=16

#seed='abcde'
#pstart=61
#p_length=7

n=1
pw=seed

pstart+=100000
total_length=len(pw)
#Wachtwoord wordt snel langer
#Bereken in welke stap het wachtwoord lang genoeg wordt
while total_length<(pstart+p_length):
    total_length+=n
    n+=1
goal_n=n
#print(goal_n)
start_l=total_length-n+1
start_l2=start_l-n+2
start_n=n-1
#print(start_n)
n=1
#print(pstart+p_length,start_l,start_l+start_n)
#
#Bereken het wachtwoord tot het punt 
while len(pw)<max(2*goal_n+1,goal_n+10000): #Test doeleinden
    N=n-1
    pw+=pw[N:N+n][::-1]
    n+=1

to_copy=pw[start_n-1:start_n+start_n-1]

#print(to_copy)

find = to_copy[::-1]
#print(find)
offset=pstart-start_l-1
p2string =''
for offset2 in range(0,p_length):
    p2string+=find[offset+offset2]

print("Part 1",pw[pstart%10000-1:pstart%10000-1+p_length])
print("Part 2",p2string)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))