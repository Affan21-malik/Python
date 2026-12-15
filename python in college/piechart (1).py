# draw pie chart

import numpy as np
import matplotlib.pyplot as plt

y = np.array([35, 25, 25, 15])
plt.pie(y)
plt.show() 
# Adding labels to pie chart

y = np.array([35, 25, 25, 15,87])
mylabels = ["Apples", "Bananas", "Cherries", "Dates","cherry"]
plt.pie(y, labels = mylabels)
plt.show() 

# adding angles 

plt.pie(y, labels = mylabels, startangle = 120)
plt.show() 

# Explode the wedge fro the pie graph

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]
myexplode = [0, 0.2, 0, 0]

plt.pie(y, labels = mylabels, explode = myexplode)
plt.pie(y, labels = mylabels, explode = myexplode, shadow = True) 
plt.show()

# Specifying a new color for each wedge:

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]
mycolors = ["black", "hotpink", "b", "red"]

plt.pie(y, labels = mylabels, colors = mycolors)
plt.show() 

# adding legend in pie chart with title

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]
plt.pie(y, labels = mylabels)
plt.legend(title = "Four Fruits:", loc = 'upper right')
plt.show()
#left' is not a valid value for loc. Did you mean one of: 'upper left', 'lower left', 'center left'? 
import numpy as np
import matplotlib.pyplot as plt
y = np.array([350, 250, 650, 150])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]
plt.pie(y, labels = mylabels, autopct='%1.3f%%')
# 1.2f for the hundreds and 1.3 for thousands
plt.show() 
import numpy as np
import matplotlib.pyplot as plt
y = np.array([50, 60, 30, 40])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]
plt.pie(y, labels = mylabels, autopct='%1.1f%%')
# 1.2f for the hundreds and 1.3 for thousands
plt.show() 
