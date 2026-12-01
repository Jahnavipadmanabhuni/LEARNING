# KNN predicts the result by checking the nearest data points.

# Example:
# - Fruit classification.
# - Student Pass or Fail.
# Study hours	Result
# 3	Fail (0)
# 5	Pass (1)
# 2	Fail (0)

# Voting:
# - Fail = 2 votes.
# - Pass = 1 vote.
from sklearn.neighbors import KNeighborsClassifier

x = [[1], [2], [3], [5], [6], [8]]
y = [0, 0, 0, 1, 1, 1]

model = KNeighborsClassifier(n_neighbors=3)
model.fit(x, y)

print(model.predict([[4]]))