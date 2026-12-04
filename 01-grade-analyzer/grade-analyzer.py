#Project 1 December 4th
# Grade Analyzer


import numpy as np
import matplotlib.pyplot as plt



with open('grades.txt', 'r') as file:
    grades = [int(line.strip()) for line in file]

print (grades)

data_mean = np.average(grades)
data_median = np.median(grades)
data_min = np.min(grades)
data_max = np.max(grades)
data_range = np.ptp (grades)
np_std = np.std(grades)
data_first_quartile = np.percentile(grades, 25)
data_third_quartile = np.percentile(grades, 75)

# calculating pass rate:

pass_count = 0
for i in range(len(grades)):
    if grades[i] >= 50:
        pass_count += 1

percent_pass = 100 * (pass_count / (len(grades)))



print ("min:", data_min)
print ("max:", data_max)
print ("mean:", data_mean)
print ("median:", data_median)
print("library std:", np_std)
print("pass rate:", percent_pass, "%")


"""
deviation = []

for i in range(len(grades)):
    deviation.append(np.square(grades[i] - data_mean))

std = np.sqrt(np.average(deviation))
print("manual std:", std)
"""

# to plot the number of 
plt.figure()
plt.hist(grades)
plt.title("Grade Distribution")
plt.ylabel("# of Students")
plt.xlabel("Percentage")
plt.axvline(x=data_mean, ymin=0, ymax=30, color = "red")

plt.figure()
plt.boxplot(grades, orientation="horizontal")
plt.xlim(0, 100)
plt.title("Grade Distribution Box Plot")
plt.xlabel("Percentages")
plt.show()

