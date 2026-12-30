import matplotlib.pyplot as plt

students=["dheeraj","abhi","vishal","saikiran"]
hours = [10,8,12,6]
#Create line plot
plt.plot(hours,students)
color="yellow",linewidth=2,
linestyle="--",
marker="o")
plt.title("Student Study Hours")
plt.xlabel("Student Names")
plt.ylabel("Student Hours")
#Diplay chart
plt.show()