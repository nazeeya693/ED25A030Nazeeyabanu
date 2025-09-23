import pandas as pd
df=pd.read_csv("C:/Users/Lenovo/kala.csv")
print("original Dataset:",df)
print("missing value count:",df.isnull().sum())

def impute_numerical_mean(df):
     for col in df.select_dtypes(include=['float64','int64']).columns:
         mean_value=df[col].mean()
         df[col]=df[col].fillna(mean_value)
         print(f"[INFO]filled missing values in{col}with mean:{mean_value}")
     return df

def impute_categorical_mode(df):
    for col in df.select_dtypes(include=['object']).columns:
        mode_value=df[col].mode()[0]
        df[col]=df[col].fillna(mode_value)
        print(f"[INFO]filled missing values in{col}with mode:{mode_value}")
    return df

df=impute_numerical_mean(df)
df=impute_categorical_mode(df)

df.to_csv("cleaned_data.csv",index=False)
print("cleaned dataset saved as cleaned_data.csv")

missing_summary=df.isnull().sum()
print("summary report after handling missing data:")
print(missing_summary)
print("all missing values handled successfully!")
