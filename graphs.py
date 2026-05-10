import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(r'env\student_habits_performance.csv')

plt.scatter(df['study_hours_per_day'], df['exam_score'], alpha=0.5)
plt.xlabel('Study Hours')
plt.ylabel('Exam Scores')
plt.savefig(r'env\study_hours_vs_exam_score.png')
plt.show()

plt.scatter(df['sleep_hours'], df['exam_score'], alpha=0.5)
plt.xlabel('Sleep Hours')
plt.ylabel('Exam Scores')
plt.savefig(r'env\sleep_hours_vs_exam_score.png')
plt.show()

plt.scatter(df['social_media_hours'], df['exam_score'], alpha=0.5)
plt.xlabel('Social Media Hours')
plt.ylabel('Exam Scores')
plt.savefig(r'env\social_media_hours_vs_exam_score.png')
plt.show()