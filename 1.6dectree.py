import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("customer_data.csv")

X = df[["Income"]]       #  income of the customer
y = df["MntWines"]       # spending on wine

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

pred = model.predict(X_test)

plt.scatter(X, y)
plt.plot(X, model.predict(X), color="red")
plt.xlabel("Income")
plt.ylabel("Wine Spending")
plt.title("Income vs Wine Spending")
plt.show()
