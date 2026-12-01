#SVM finds the best boundary (hyperplane) to separate different classes.
from sklearn.svm import SVC

model = SVC()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(y_pred)