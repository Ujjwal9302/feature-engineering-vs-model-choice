import pandas as pd
from sklearn.model_selection import train_test_split
import torch 
import torch.nn as nn

# load dataset
df = pd.read_csv(r'env\student_habits_performance.csv')

# input features
x = df[['study_hours_per_day','sleep_hours', 'social_media_hours','attendance_percentage', 'mental_health_rating', 'exercise_frequency']].values

# target variable 
y = df[['exam_score']].values

# applying train-test split 
x_train,x_test,y_train,y_test = train_test_split(x,y, test_size=0.1, random_state=42)

# convert numpy array to tensors 
x_train = torch.tensor(x_train, dtype=torch.float32)
x_test = torch.tensor(x_test, dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.float32)
y_test = torch.tensor(y_test, dtype=torch.float32)

# making neural network architecture
model = nn.Sequential(nn.Linear(6,12),
                      nn.ReLU(),
                      nn.Linear(12,1)
                      )
loss = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

# training loop
for i in range(10000):
    prediction = model(x_train) # forward propagation
    loss_value = loss(prediction, y_train)
    optimizer.zero_grad()
    loss_value.backward() # backpropagation
    optimizer.step() # updating value of weights
    if i%5000==0:
        print(f'Training MSE:{loss_value}')
with torch.no_grad():
    test_pred = model(x_test)
    test_loss = loss(test_pred, y_test)
    print(f'MSE:{test_loss}')

    # example prediction
    check = torch.tensor([[2.5,5,5,44.,6,1]])
    print(model(check))
