import matplotlib
import matplotlib.pyplot as plt

x=["A","B","C","D"]
y=[10,25,45,20]
mexplode=[0.05,0,0,0]

plt.pie(y, labels=x, explode= mexplode)           #labels:name of sections of pie_chart   explode:distance cut out from chart
plt.legend(title="Colors")                        #legend: summary of colors     title: header of legend
plt.savefig("pie.png")                                       
plt.show()