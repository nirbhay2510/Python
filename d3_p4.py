import matplotlib
import matplotlib.pyplot as plt

x=[1,2,3,4]
y=[1,5,2,7]

a=[1,2,3,4]
b=[5,1,3,2]


plt.subplot(1,2,1)               #subplot: for multiple plot in one figure                         (1st position in figure)
plt.plot(x,y)
plt.title("First")


plt.subplot(1,2,2)               #subplot(1,2,2)   means figure has 1->row, 2->columns, 2->position in figure(2nd position)
plt.plot(a,b)
plt.title("Second")

plt.suptitle("Plot")
plt.show()