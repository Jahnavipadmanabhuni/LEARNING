# Logistic Regression predicts which category the given data belongs to.
# Examples:
# - Pass or Fail.
# - Spam or Not Spam.
# Our dataset:
# Study hours	Result
# 1	Fail (0)
# 2	Fail (0)
# 3	Fail (0)
# 5	Pass (1)
# 6	Pass (1)
# 8	Pass (1)
from sklearn.linear_model import LogisticRegression
x =[[1],[2],[3],[5],[6],[8]]
y = [0,0,0,1,1,1]
model = LogisticRegression()
model.fit(x, y)
print(model.predict([[7]]))