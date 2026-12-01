#AdaBoost improves accuracy by focusing on incorrectly predicted samples.
from sklearn.ensemble import AdaBoostClassifier

model = AdaBoostClassifier()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(y_pred)