@staticmethod
def greet():
    print("Hello User")

class Practice:
    a=5

nirbhay=Practice()

greet()
#Before modification
print(Practice.a)
print(nirbhay.a)

nirbhay.a=10

#After modification
print(Practice.a)
print(nirbhay.a)