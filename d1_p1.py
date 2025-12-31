#Question: 1
a=9
b=11
c=a+b
print(c)

#Question: 2
z=5
d=a%z
print(d)

#Question: 3
e=3
f=56.98545677
g=78.00
h="hello"
print(type(e))
print(type(f))
print(type(g))
print(type(h))

#Question: 4
i=34
j=80
print(i>j)


#Question: 5
k=int(input("Enter number 1: "))
l=int(input("Enter number 2: "))
average=(k+l)/2
print(average)

#Question: 6
m=int(input("Enter the number: "))
n=m**2
print(n)

#Question: 7
name=input("Enter the name: ")
print(name+ "! Good Afternoon")

#Question: 8
str="hello wo  rld"
print(str.find("  "))
print(str.replace("  "," "))

#Question: 9
a=[]
a.append(input("F1: "))
a.append(input("F2: "))
a.append(input("F3: "))
a.append(input("F4: "))
a.append(input("F5: "))
a.append(input("F6: "))
a.append(input("F7: "))
print(a)

#Question: 10
marks=input("Enter 6 marks separated by space: ")
m_list=list(map(int, marks.split( )))
print(m_list)
m_list.sort()
print(m_list)

tuple=(7, 0, 8, 0, 0, 9)
print(tuple.count(0))