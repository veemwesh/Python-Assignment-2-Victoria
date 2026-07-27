"""
Task 10: Machine Learning with Scikit-Learn - KNN & Naive Bayes
(Simple Version)

Uses the Iris flower dataset to train two simple classifiers:
K-Nearest Neighbors (KNN) and Naive Bayes.
"""

import sklearn
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

# a. Confirm scikit-learn is installed
print("Scikit-learn version:", sklearn.__version__)

# b. Load the dataset and show the first 5 rows
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target
print(df.head())

# c. Features (X) and labels (y), then train/test split
X = df.drop("species", axis=1)
y = df["species"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# d. & e. KNN: train, predict, check accuracy
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)
knn_predictions = knn.predict(X_test)
print("KNN Accuracy:", accuracy_score(y_test, knn_predictions))

# f. How KNN works (simple explanation):
# KNN looks at the "k" closest points to a new data point (using
# Euclidean distance) and picks the class that most of those
# neighbors belong to. We used k=3, so it looks at the 3 nearest
# neighbors. A small k can be affected by noise; a large k can
# blur the boundary between classes.

# g. & h. Naive Bayes: train, predict, check accuracy
nb = GaussianNB()
nb.fit(X_train, y_train)
nb_predictions = nb.predict(X_test)
print("Naive Bayes Accuracy:", accuracy_score(y_test, nb_predictions))

# i. How Naive Bayes works (simple explanation):
# Naive Bayes uses Bayes' Theorem to calculate the probability of
# each class given the input features, then picks the class with
# the highest probability. It is called "naive" because it assumes
# all features are independent of each other, which simplifies the
# math even though it is not always exactly true.