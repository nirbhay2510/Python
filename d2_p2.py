@staticmethod
def greet():
    print("Good Morning! Welcome to Indian Railways")

class Train:
    a=40
    def book(self):
        print("Successfully booked")

    def status(self):
        print("No. of seats:",Train.a)

    def fare(self,type):
        if(type=="General"):
            print("Fare: 120")
        elif(type=="Sleeper"):
            print("Fare: 520")
        else:
            print("Fare: 1090")

greet()

train=Train()

print("\n 1. Book\t2. Status\t3. Fare")
Ser=input("Enter your Service: ")


if(Ser=="Book"):
    train.book()
elif(Ser=="Status"):
    train.status()
elif(Ser=="Fare"):
    type=input("Enter your Coach Preference: ")
    train.fare(type)
