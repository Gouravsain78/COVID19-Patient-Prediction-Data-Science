import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("patient.csv")

print("Data Loaded Successfully")
print(df.head())

df['confirmed_date'] = pd.to_datetime(df['confirmed_date'], errors='coerce')
df['released_date'] = pd.to_datetime(df['released_date'], errors='coerce')

df['age'] = 2020 - df['birth_year']

df['recovery_days'] = (df['released_date'] - df['confirmed_date']).dt.days

sns.countplot(x='sex', data=df)
plt.title("Gender Distribution")
plt.show()

sns.histplot(df['age'], bins=20)
plt.title("Age Distribution")
plt.show()

df['region'].value_counts().head(10).plot(kind='bar')
plt.title("Top Regions")
plt.show()

df['infection_reason'].value_counts().head(10).plot(kind='bar')
plt.title("Infection Reasons")
plt.show()

sns.histplot(df['recovery_days'], bins=20)
plt.title("Recovery Time")
plt.show()

print("Average Recovery Days:", df['recovery_days'].mean())
