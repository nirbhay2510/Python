#importing module 
#using function of another program named d3_p1

import d3_p1      #renaming module imported (import d3_p1 as d3)

b=int(input("Num1: "))
c=int(input("Num2: "))

a=int(input("Choice: "))
d3_p1.calculator(a,b,c)

t=d3_p1.temp   #accessing variable of d3_p1.py file
print(t)