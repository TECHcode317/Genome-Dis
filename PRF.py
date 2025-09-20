import matplotlib.pyplot as plt

# Define Data

x = [50, 60, 70, 80, 90, 100]
ax1 = plt.subplot()
ax1.set_xticks(x)
ax1.set_yticks(x)

# plot bar chart

plt.bar(x,[90,97.82,93.74,85,86.73,85.85])
plt.bar(x,[85,83.33,84.15,80,80.80,80.39])
plt.bar(x,[80,80.80,80.39,75,78.12,76.52])

# Define tick labels

ax1.set_xticklabels(["Precision (%)","Recall(%)","F1-score(%)","Precision(%)","Recall(%)","F1-score(%)"])
ax1.set_xticklabels(["Precision (%)","Recall(%)","F1-score(%)","Precision(%)","Recall(%)","F1-score(%)"])
ax1.set_xticklabels(["Precision (%)","Recall(%)","F1-score(%)","Precision(%)","Recall(%)","F1-score(%)"])
ax1.set_yticklabels([50, 60, 70, 80, 90, 100])

# Display graph


plt.show()
