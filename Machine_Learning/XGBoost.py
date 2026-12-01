#XGBoost is an optimized boosting algorithm used for fast and accurate predictions.
from xgboost import XGBClassifier

model = XGBClassifier()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(y_pred)