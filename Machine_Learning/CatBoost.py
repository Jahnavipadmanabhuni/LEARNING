#CatBoost is a boosting algorithm that handles categorical features effectively.
from catboost import CatBoostClassifier

model = CatBoostClassifier(verbose=0)
model.fit(X_train, y_train)
print(model.predict(X_test))