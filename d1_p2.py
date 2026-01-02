def greatest(a,b,c):
    great=a
    if(b>great):
        great=b
    if(c>great):
        great=c
    
    return great

num1=int(input("Number 1: "))
num2=int(input("Number 2: "))
num3=int(input("Number 3: "))
g=greatest(num1, num2, num3)
print(g)