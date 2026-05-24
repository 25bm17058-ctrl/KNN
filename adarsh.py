
import pandas as pd
data=pd.read_csv("KNN_Dataset.csv")
print(f"so the data is:\n{data}")
x=data[['Temperature']]
y=data[['Fuel_Consumption']]

from sklearn.neighbors import KNeighborsRegressor
model=KNeighborsRegressor(n_neighbors=3)
model.fit(x,y)
prediction=float(input('enter the temperature to predict fuel consumption '))
print(f"the predicted fuel consumption is:\n{model.predict([[prediction]])}")
