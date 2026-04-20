# from datetime import date
# import numpy as np 
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split    
# from sklearn.tree import DecisionTreeClassifier, plot_tree
# from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# # Load dataset
# iris = load_iris()

# #  convert to DataFrame
# df = pd.DataFrame(iris.data, columns=iris.feature_names)
# df['ID'] = iris.target

# #features selection and train.test split
# x= df.drop(columns=['ID'])
# y= df['ID']
# x_train, x_test, y_train, y_test = train_test_split(
#     x, y, test_size=0.2, random_state=42)
# # calculating gini index(GI)
# def gini_index(ID):
#     classes, counts = np.unique(ID, return_counts=True)
#     probabilities = counts / counts.sum()
#     gini = 1 - np.sum(probabilities ** 2)
#     return gini

# print("Gini Index of the target variable :", gini_index(y))

# def information_gain(parent, left_child, right_child):
#     weight_left = len(left_child) / len(parent)
#     weight_right = len(right_child) / len(parent)
#     gain = gini_index(parent) - (weight_left * gini_index(left_child) + weight_right * gini_index(right_child))
#     return gain

# #example split (petal length feature)

# threshold = x['petal length (cm)'].median()
# left_child = y[x['petal length (cm)'] <= threshold]
# right_child = y[x['petal length (cm)'] > threshold]
# gain = information_gain(y, left_child, right_child)
# print("Information Gain for petal length split at threshold", threshold, ":", gain)

# # Create Decision Tree model
# dt_model = DecisionTreeClassifier(criterion='gini', max_depth=5, random_state=42)

# #train the model
# dt_model.fit(x_train, y_train)

# # prediction
# y_pred = dt_model.predict(x_test)

# print("Accuracy:", accuracy_score(y_test, y_pred))
# print("\nClassification Report:\n", classification_report(y_test, y_pred))
# print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Accuracy: 1.0

# plt.figure(figsize=(12,8))
# plot_tree(dt_model, feature_names=x.columns, class_names=iris.target_names, filled=True, rounded=True)
# plt.show()


# from datetime import date
# import numpy as np 
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.datasets import load_iris
# from sklearn.model_selection import train_test_split    
# from sklearn.tree import DecisionTreeClassifier, plot_tree
# from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# # Load dataset
# iris = load_iris()

# #  convert to DataFrame
# df = pd.DataFrame(iris.data, columns=iris.feature_names)
# df['ID'] = iris.target

# #features selection and train.test split
# x= df.drop(columns=['ID'])
# y= df['ID']
# x_train, x_test, y_train, y_test = train_test_split(
#     x, y, test_size=0.2, random_state=42)
# # calculating gini index(GI)
# def gini_index(ID):
#     classes, counts = np.unique(ID, return_counts=True)
#     probabilities = counts / counts.sum()
#     gini = 1 - np.sum(probabilities ** 2)
#     return gini

# print("Gini Index of the target variable :", gini_index(y))

# def information_gain(parent, left_child, right_child):
#     weight_left = len(left_child) / len(parent)
#     weight_right = len(right_child) / len(parent)
#     gain = gini_index(parent) - (weight_left * gini_index(left_child) + weight_right * gini_index(right_child))
#     return gain

# #example split (petal length feature)

# threshold = x['petal length (cm)'].median()
# left_child = y[x['petal length (cm)'] <= threshold]
# right_child = y[x['petal length (cm)'] > threshold]
# gain = information_gain(y, left_child, right_child)
# print("Information Gain for petal length split at threshold", threshold, ":", gain)

# # Create Decision Tree model
# dt_model = DecisionTreeClassifier(criterion='gini', max_depth=5, random_state=42)

# #train the model
# dt_model.fit(x_train, y_train)

# # prediction
# y_pred = dt_model.predict(x_test)

# print("Accuracy:", accuracy_score(y_test, y_pred))
# print("\nClassification Report:\n", classification_report(y_test, y_pred))
# print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Accuracy: 1.0

# plt.figure(figsize=(12,8))
# plot_tree(dt_model, feature_names=x.columns, class_names=iris.target_names, filled=True, rounded=True)
# plt.show()


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load CSV dataset ✅
df = pd.read_csv("IRIS.csv")

# Encode target labels (string → number)
df['species'] = df['species'].astype('category').cat.codes

# Features and target
X = df.drop(columns=['species'])
y = df['species']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Gini Index function
def gini_index(target):
    classes, counts = np.unique(target, return_counts=True)
    probabilities = counts / counts.sum()
    return 1 - np.sum(probabilities ** 2)

print("Gini Index of target variable:", gini_index(y))

# Information Gain function
def information_gain(parent, left_child, right_child):
    w_left = len(left_child) / len(parent)
    w_right = len(right_child) / len(parent)
    return gini_index(parent) - (
        w_left * gini_index(left_child) +
        w_right * gini_index(right_child)
    )

# Example split using sepal_length
threshold = X['sepal_length'].median()
left_child = y[X['sepal_length'] <= threshold]
right_child = y[X['sepal_length'] > threshold]

print("Information Gain:", information_gain(y, left_child, right_child))

# Decision Tree model
dt_model = DecisionTreeClassifier(
    criterion='gini',
    max_depth=5,
    random_state=42
)

# Train model
dt_model.fit(X_train, y_train)

# Prediction
y_pred = dt_model.predict(X_test)

# Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Plot tree
plt.figure(figsize=(14, 8))
plot_tree(
    dt_model,
    feature_names=X.columns,
    class_names=['Iris-setosa', 'Iris-versicolor', 'Iris-virginica'],
    filled=True,
    rounded=True
)
plt.show()
