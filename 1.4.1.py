import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
data = pd.read_csv('laptop_buying.csv') 
print(data.head())
x = data[['Age_person']] 
y = data['Laptop_buy']
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=40)
model = LogisticRegression()
model.fit(x_train, y_train)
y_pred = model.predict(x_test)
accuracy = accuracy_score(y_test, y_pred) 
print("Model Accuracy:", accuracy)
Age_person = [[30]]
prediction = model.predict(Age_person)

probability = model.predict_proba(Age_person) 
print("Prediction (0 = No, 1 = Yes):", prediction) 
print("Probability:", probability)
age_range = np.linspace(x.Age_person.min(), x.Age_person.max(), 300).reshape(-1, 1) 
probabilities = model.predict_proba(age_range)[:, 1]
plt.figure()
plt.scatter(x, y, label="Actual Data")
plt.plot(age_range, probabilities, label="Probability Curve") 
plt.xlabel("Age of Person")
plt.ylabel("Probability of Laptop Buying") 
plt.legend()
plt.show()
plt.plot(age_range, probabilities) 
plt.xlabel("Age of Person")
plt.ylabel("Probability of Laptop Buying")
plt.title("Logistic Regression S-Curve (Sigmoid)")
plt.show()


