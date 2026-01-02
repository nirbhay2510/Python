f=open("N:\\Python\\Day_1practice\\text.txt",'r')
text=f.read()
print(text)
f.close()

f=open("N:\\Python\\Day_1practice\\text.txt",'a')
f.write("Good Evening")
f.close()

f=open("N:\\Python\\Day_1practice\\text.txt",'r+')
te=f.read()
s=te.replace("Good", "Great")
print(s)
f.close()