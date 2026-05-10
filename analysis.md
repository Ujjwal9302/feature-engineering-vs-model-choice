# Feature Engineering has a Larger Impact than Model Choice

## Abstract
This study compares Multiple Linear Regression (MLR), a PyTorch-based Deep Learning Neural Network, and Random Forest Regression for predicting student exam scores from human behavioral attributes. The results indicate that feature engineering and feature selection had a greater impact on predictive performance than the choice of model itself.

---

## Models and Results

| Model | Features Used | MSE | RMSE |
|---|---|---|---|
| Deep Learning Neural Network (Initial) | 3 Features | 77 | 8.77 |
| Multiple Linear Regression | 6 Features | 30 | 5.47 |
| Deep Learning Neural Network (Updated) | 6 Features | 30.66 | 5.53 |
| Random Forest Regressor | 6 Features | 37 | 6.08 |

The RMSE values are relatively close after feature parity was established across all models.

---

## Key Observation

Initially, the Neural Network performed significantly worse than Multiple Linear Regression, producing an MSE of 77 using only 3 input features. However, once the Neural Network was trained using the same 6-feature set as the other models, its performance improved drastically to an MSE of 30.66.

This suggests that:

> Feature engineering had a larger impact on prediction accuracy than model complexity.

---

## Data Interpretation

The dataset represents human behavior, which is naturally noisy and difficult to model precisely. In this context, an RMSE of approximately 5.5 can be considered reasonably strong predictive performance.

Exploratory visualizations also supported these findings:

- The scatter plot between **study hours per day** and **exam scores** showed a largely linear trend.
- The bar graph of **exercise frequency** versus **exam scores** also displayed a noticeable positive relationship.
- However, plots involving **social media hours** and **sleep hours** against exam scores appeared highly noisy, making strong interpretations difficult.

---

## Conclusion

For this tabular behavioral dataset, traditional machine learning and deep learning achieved nearly identical results once feature parity was established. The study demonstrates that:

- Better features can outweigh model complexity.
- Deep Learning is not automatically superior for small structured datasets.
- Human behavioral prediction inherently contains significant randomness and noise.

This highlights the importance of data understanding and feature engineering in practical machine learning workflows.