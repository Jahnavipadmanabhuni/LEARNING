#linear regression:Predicting the numerical value:
# Our dataset:
# Study hours (x)	Marks (y)
# 1	10
# 2	20
# 3	30
# 4	40
# 5	50

from sklearn.linear_model import LinearRegression
x = [[1],[2],[3],[4],[5]]
y = [10,20,30,40,50]
model = LinearRegression()
model.fit(x, y)
print(model.predict([[6]]))
