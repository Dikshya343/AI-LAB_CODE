import pandas as pd

#define raw data dictionary
data = {
    "name":["alice","bob","carol"],
    "age":[25,30,35]
}

#2. ctreate structured  dataframe

df = pd.DataFrame(data)


#print dataframe and compute average

print(df)
print(df["age"].mean())
