import matplotlib.pyplot as plt
 # Line plot
x = [1,2,3,4]
y = [10,20,25,30]
plt.plot(x,y, color='blue', marker='o', linestyle='--')
plt.title("Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
#Bar plot
plt.bar(['A','B','C'], [10,20,15], color='green')
plt.show()
 
 #Scatter plot
plt.scatter(x,y, color='red')
plt.show()