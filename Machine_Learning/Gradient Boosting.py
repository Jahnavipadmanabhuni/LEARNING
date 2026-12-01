#Gradient Boosting builds models one by one to reduce previous prediction errors.
from sklearn.ensemble import GradientBoostingClassifier

model = GradientBoostingClassifier()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(y_pred)