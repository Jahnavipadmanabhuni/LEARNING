#A Decision Tree predicts output by making decisions based on input features.

from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier()
model.fit(X_train, y_train)
print(model.predict(X_test))