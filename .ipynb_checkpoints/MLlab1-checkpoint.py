import pandas as pd
import numpy as np

np.random.seed(42)

n= 100

study_hours = np.random.normal(5,2,n)
attendance = np.random.normal(85,10,n)
previous_mark = np.random.normal(70,15,n)

final_score = (0.5*study_hours) + (0.3*attendance) + (0.2*previous_mark) + np.random.normal(0,5,n)

df = pd.DataFrame({
    'study_hours' : study_hours,
    'attendance' : attendance,
    'previous_mark' : previous_mark,
    'final_score' : final_score,
})

df.loc[0:5, 'study_hours'] = np.nan #missing values
df.loc[99, 'study_hours'] = 50 #outlier
df.loc[98, 'attendance'] = -10 #impossible value

print(df)

df.to_csv('student_data.csv', index=False)