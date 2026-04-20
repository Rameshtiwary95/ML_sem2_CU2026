import numpy as np
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

# Load the Iris dataset
iris = datasets.load_iris()     
x = iris.data[:, :2]  
y = iris.target

# Split the dataset into training and testing sets
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)  
 
# Standardize the features
scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

# train svm model
svm_model = SVC(kernel='rbf', C=1.0, gamma='scale')
svm_model.fit(x_train, y_train)

# Create a mesh grid (FIXED: use standardized data consistently)
x_min, x_max = x_train[:, 0].min() - 1, x_train[:, 0].max() + 1
y_min, y_max = x_train[:, 1].min() - 1, x_train[:, 1].max() + 1

xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.01),
                     np.arange(y_min, y_max, 0.01))

# Predict
Z = svm_model.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)

# Plot
plt.contourf(xx, yy, Z, alpha=0.3, cmap=plt.cm.coolwarm)
plt.scatter(x_train[:, 0], x_train[:, 1],
  c=y_train, cmap=plt.cm.coolwarm, marker='o', label='Train Data')
plt.scatter(x_test[:, 0], x_test[:, 1],
  c=y_test, cmap=plt.cm.coolwarm, marker='x', label='Test Data')

plt.xlabel("sepal length (standardized)")
plt.ylabel("sepal width (standardized)")
plt.title("SVM Decision Boundaries with RBF Kernel")
plt.legend()
plt.show()
