import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder, StandardScaler

travel = pd.read_csv("travel_dataset.csv")
print(travel.head())

le = LabelEncoder()

travel['Gender'] = le.fit_transform(travel['Gender'])
travel['Destination'] = le.fit_transform(travel['Destination'])
travel['Travel_Month'] = le.fit_transform(travel['Travel_Month'])
travel['Travel_Mode'] = le.fit_transform(travel['Travel_Mode'])
travel['Travel_Type'] = le.fit_transform(travel['Travel_Type'])
 
X = travel.drop('Travel_Type', axis=1)
y = travel['Travel_Type']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

svm_model = SVC(kernel="linear", C=1.0, random_state=42)
svm_model.fit(X_train, y_train)

y_pred = svm_model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {accuracy:.2f}\n")

print("Classification Report:")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6,5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()