#LightGBM is a fast gradient boosting algorithm that uses tree-based learning.
from lightgbm import LGBMClassifier

model = LGBMClassifier()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(y_pred)