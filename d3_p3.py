import matplotlib
import matplotlib.pyplot as plt

x=[1,3,5,7,9,11,13,15,17]
y=[1,3,5,7,9,11,13,15,17]

a=[2,4,6,8,10,12,14,16,18]
b=[2,14,26,2,5,32,1,46,18]

plt.plot(x,y,marker="o",ls="--", color="g",linewidth=4, ms=8, mec="k", mfc="y")   #ms->marker_size  mec->marker_edge_color   mfc=marker_face_color 
                                                                                  # marker|linestyle|color --> shorthand "o--g"                             

plt.plot(a,b,marker="o",ls="-", color="hotpink",linewidth=4, ms=8, mec="k", mfc="g",)

plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("First Plot")
plt.grid()
plt.show()