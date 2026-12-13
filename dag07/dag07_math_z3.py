# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 22:09:16 2024
New template 02-12-2025
@author: Paul
"""

import time
import z3

start_time = time.time_ns()
p1=0
p2=0

def solve_linear_system(system_data, var_type=z3.Real):
  z3_vars = {}
  solver = z3.Solver()

  for coeffs, rhs in system_data:
    terms = []
    for var_name, weight in coeffs.items():
      # Create the Z3 variable if we haven't seen it yet
      if var_name not in z3_vars:
        z3_vars[var_name] = var_type(var_name)

      terms.append(weight * z3_vars[var_name])

    solver.add(z3.Sum(terms) == rhs)

  if solver.check() == z3.sat:
    model = solver.model()
    return {name: model[var] for name, var in z3_vars.items()}
  return None


f = open("input.txt", "r")

solve_x= list()
solve_y=list()
for i,line in enumerate(f):
    line=line.replace('(','').replace(')',' ').replace('=','').replace('\n','')
    print(line)
    inst=line.split(' ')
    if 'between' in line:
        [a,b]=sorted([inst[3],inst[5]])
        c=inst[0]
        solve_x.append(({c:2,b:-1,a:-1},0))
        solve_y.append(({c:2,b:-1,a:-1},0))
        #c=(a+b)/2, 2c=a+b, 2c-a-b=0
        
    if 'is at' in line:
        a=inst[0]
        [x,y]=[int(d) for d in inst[3].split(',')]
        solve_x.append(({a:1},x))
        solve_y.append(({a:1},y))
        #a=x
        #instr[a].append('('+str(x)+','+str(y)+')')
         
    if 'from' in line:
        [a,b]=[inst[0],inst[-1]]
        [x,y]=[int(d) for d in inst[2].split(',')]
        solve_x.append(({a:1,b:-1},x))
        solve_y.append(({a:1,b:-1},y))
        #a=b+x, a-b=x
f.close()

a=solve_linear_system(solve_x)
b=solve_linear_system(solve_y)
print("Part 1",str(a['SHOVEL'])+','+str(b['SHOVEL']))
print("Part 2",str(a['X'])+','+str(b['X']))
print("--- %s ms ---" % ((time.time_ns() - start_time)/1000000))