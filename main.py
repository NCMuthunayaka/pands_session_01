#import pndas library 
import pandas as pd
#Create a dataset with 5 features and a target variable (Final_Grade)
dataset = {
    "Hours_Studied": [5, 3, 7, 2, 6, 4, 8, 1, 5, 3],
    "Attendance": [90, 75, 95, 60, 85, 70, 98, 50, 88, 72],
    "Assignment_Score": [85, 65, 92, 50, 80, 70, 95, 40, 83, 60],
    "Sleep_Hours": [7, 5, 8, 4, 7, 6, 8, 4, 7, 5],
    "Final_Grade": [88, 65, 94, 48, 82, 68, 97, 38, 85, 62]
}

#Convert the dataset into a DataFrame
df =pd.DataFrame(dataset)
print(df)