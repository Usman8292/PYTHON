# chapter-4(scatter plot) scatter plot when we use compare relationship between two things
# plt.scatter(x, y, color='color name', marker=marker style, label='label name')
# import matplotlib.pyplot as plt
# hours_studied = [1,2,3,4,5,6,7,8]
# exam_scores = [50, 55, 60, 65, 70, 75, 80, 85]

# # scatter plot
# plt.scatter(hours_studied, exam_scores, color='pink', marker='x', label='student data')
# plt.xlabel('hours studied')
# plt.ylabel('exam scores')
# plt.title('Relatioship Between Study Time and Exam Score')
# plt.legend()
# plt.grid(True)
# plt.show()


#compare between two data sets
import matplotlib.pyplot as plt
plt.scatter([1,2,3], [50,55,70], color='blue', label='Class A')# group 1
plt.scatter([1,2,3], [45,50,52], color='orange', label='Class B')# groupp 2
plt.xlabel('hours studied')
plt.ylabel('exam scores')
plt.title('comparision of two classes')
plt.legend()
plt.grid(True)
plt.show()




