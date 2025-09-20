import numpy as np
import matplotlib.pyplot as plt

# set width of bar
barWidth = 0.15
fig = plt.subplots(figsize =(12, 8))

x = []
y = []
y1 = []
y2 = []



with open('Performance\\CS', mode='r') as infile:
    for row in infile:
        split_words = row.split("\t")
        x.append(int(split_words[0]))
        y.append(float(split_words[1]))
        y1.append(float(split_words[2]))
        y2.append(float(split_words[3]))
        
       

# Set position of bar on X axis
br1 = np.arange(len(x))
br2 = [x + barWidth for x in br1]
br3 = [x + barWidth for x in br2]
br4 = [x + barWidth for x in br3]


# Make the plot
plt.bar(br1, y, color ='b', width = barWidth,
		edgecolor ='grey', label ='NNL-CTARN')
plt.bar(br2, y1, color ='r', width = barWidth,
		edgecolor ='grey', label ='Perceiver')
plt.bar(br3, y2, color ='g', width = barWidth,
		edgecolor ='grey', label ='AGDPM')



plt.ylim(0,0.8) 

# Adding Xticks
plt.xlabel('Samples', fontweight ='bold', fontsize = 15)
plt.ylabel('Convergence speed (ms)', fontweight ='bold', fontsize = 15)
plt.xticks([r + barWidth for r in range(len(x))],
		['2000','4000','6000','8000','10000','12000','14000','16000','18000','20000'])

plt.yticks(np.arange(0, 1000, 100))
legend_properties = {'weight':'bold'}
plt.legend(prop = {'size' : 12},loc=0,fontsize=11)
plt.title('Samples Vs Convergence speed (ms)',fontsize=14,weight='bold')
plt.show()
