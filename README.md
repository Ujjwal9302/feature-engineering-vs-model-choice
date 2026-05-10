# 📘 Student Exam Score Prediction

This project compares Multiple Linear Regression, Deep Learning Neural Networks (PyTorch), and Random Forest Regression for predicting student exam scores using human behavioral data.

---

## 🔍 Key Insight

The study found that **feature engineering had a larger impact than model choice**.

Initially, the Neural Network produced an MSE of **77** using only 3 features. After using the same 6-feature dataset as the other models, the Neural Network MSE improved to **30.66**, nearly matching Multiple Linear Regression.

---

## 📊 Results

| Model | MSE |
|---|---|
|  Multiple Linear Regression | 30 |
|  Deep Learning Neural Network | 30.66 |
|  Random Forest Regressor | 37 |

---

## 🧪 Conclusion

-  Better features improved performance more than increasing model complexity.
-  Deep Learning was not significantly better than traditional ML for this small tabular dataset.
-  Human behavior prediction contains substantial noise and randomness.

---

## 🛠️ Tech Stack

-  Python
-  Scikit-learn
-  PyTorch
-  Pandas
-  Matplotlib

 ## Link to previous analysis of Linear Regression vs Random Forest
 - https://github.com/Ujjwal9302/student_exam_score_analysis_and_prediction
 