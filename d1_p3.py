def sum(n):
    if n==0:
        return 0
    else:
        return n + sum(n-1)
    
number=int(input("Enter the number: "))
s= sum(number)
print("Sum of first",number,"numbers: ",s)