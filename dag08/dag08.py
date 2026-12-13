# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import math
start_time = time.time_ns()

def reduce_location(find_loc,lpw):
    #Reduceer de locatie, kijk steeds verder terug waar hij vandaan gevouwen komt
    #Totdat hij binnen een bepaalde range van het wachtwoord is.
    while find_loc>lpw: 
        n_needed=(-1+((1+8*(find_loc-lpw))**0.5))/2
        n_needed=int(math.ceil(n_needed))
        goal_n=n_needed #Met stap goal_n wordt de string langer dan je wachtwoordlocatie
        start_n=goal_n-1 #stap voor de goal_n stap wordt gemaakt
        start_l=int(lpw+(start_n*(start_n+1)//2))#Lengte van serie tot en met start_n

        #Bereken de locatie van de index waarvan hij vandaan geflipt is
        find_loc=2*n_needed-(find_loc-start_l)
    return find_loc

#Test en Input, geen zin om uit de file te halen
[seed,pw_start,pw_length]='abcde',60,8
[seed,pw_start,pw_length]='gwcsktvn',1573,16

sd_length=len(seed)
for n,pwstart in enumerate([pw_start,pw_start+100000000000000]):
    key=''
    for dn in range(0,pw_length):
        #Reken terug waar een letter vandaan kwam en bouw wachtwoord opr
        red_loc = reduce_location(pwstart+dn,sd_length)
        key+= seed[red_loc-1]
    print("Part",str(n+1)+':',key)

print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))