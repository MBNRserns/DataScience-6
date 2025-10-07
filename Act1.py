import matplotlib.pyplot as plt

ages = [22,55,36,45,21,67,45,23,89,11,33,67,88,67,89,12,6,9,48,68,18]
bins = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
plt.hist(ages,bins,histtype='bar',rwidth=0.3,)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Histogram")
plt.show()

x=[1,2,3,4,5,6,7,8,9,10]
y=[0,1,0,1,0,1,0,1,0,1]

plt.scatter(x,y, label="scatter plot", color="red",marker='o',s=50)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Scatter Plot")
plt.legend()
plt.show()

activities=["Sleeping","Scrolling","School","Homework","Eating"]
hours=[7,4,7,3,3]
clr=["red","orange","yellow","green","blue"]
plt.pie(hours,labels=activities,colors=clr,startangle=90,shadow=True)
plt.title("Pie Chart")
plt.show()

days=[1,2,3,4,5,6,7]
sleeping=[7,6,7,7,6,10,10]
scrolling=[4,5,4,4,6,8,8]
school=[7,7,7,7,7,0,0]
homework=[3,3,3,3,2,2,2]
eating=[3,3,3,3,3,4,4]
plt.plot([],[],color='red',label="Sleeping",linewidth=5)
plt.plot([],[],color='orange',label="Scrolling",linewidth=5)
plt.plot([],[],color='yellow',label="School",linewidth=5)
plt.plot([],[],color='green',label="Homework",linewidth=5)
plt.plot([],[],color='blue',label="Eating",linewidth=5)
plt.stackplot(days,sleeping,scrolling,school,homework,eating, colors= ["red","orange","yellow","green","blue"])
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.title("Stack Plot")
plt.legend()
plt.show()