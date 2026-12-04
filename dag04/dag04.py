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


def min_length(word):
    #Deel het woord op in steeds grotere groepen/intervallen
    for i in range(1,len(word)+1): #minimum 1, max het hele woord
        
        for j in range(0,i) :#Hoe groter de interval, hoe meer verschillende sets van letters er zijn
            #print(j,word[j::i],len(set(word[j::i])-{'?'}))
            
            #Lengte van de set zonder ? erin moet 1 of 0 zijn
            if len(set(word[j::i])-{'?'})>1:
                break
               
            #Als we daadwerkelijk bij de laatste aankomen, dus alle sets hebben max 1 letter (of ?)
            if j==i-1:
                #print("found",i)
                return(i)    
    return len(word)


f = open("input.txt", "r")
total_code=""
for i,line in enumerate(f):
    line=line.replace('\n','')
    total_code+=line
    p1+=min_length(line)
f.close()

#print(total_code)
p2=min_length(total_code)
    
print("Part 1",p1)
print("Part 2",p2)
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))
