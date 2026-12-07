import math
import pandas as pd

student_data = {
    "name":["dikxu","ram","shyam","hari","gita"],
    "scores":[90,80,70,60,50]
}

df = pd.DataFrame(student_data)
print(df)
print("highest score is",df["scores"].max())
df["passed"] = df["scores"] >= 50
print(df)
print("total student passed is",df["passed"].sum())
