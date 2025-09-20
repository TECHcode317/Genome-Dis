import matplotlib.pyplot as plt

# Define Data

x = ["A","B","C","D"]
y = [2, 6, 15, 10]

# Plot bar chart

plt.bar(x,y,color='pink')

# Add Text Label

plt.text(1,y[1],"Text Label",ha='center',fontsize=12)

# Plot bar chart

plt.show()
