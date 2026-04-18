
#  IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#  LOAD DATA

df = pd.read_csv("Weather Data.csv")

#  CLEANING + RENAMING

df['Date/Time'] = pd.to_datetime(df['Date/Time'])

df.columns = ['datetime','temp','dew_temp','humidity','wind_speed',
              'visibility','pressure','weather']


#  BASIC INFO

print("HEAD:")
print(df.head())

print("\nINFO:")
print(df.info())

print("\nDESCRIBE:")
print(df.describe())

print("\nMISSING VALUES:")
print(df.isnull().sum())


# FEATURE ENGINEERING

df['year'] = df['datetime'].dt.year
df['month'] = df['datetime'].dt.month
df['day'] = df['datetime'].dt.day
df['hour'] = df['datetime'].dt.hour

# Season function
def get_season(m):
    if m in [12,1,2]:
        return "Winter"
    elif m in [3,4,5]:
        return "Spring"
    elif m in [6,7,8]:
        return "Summer"
    else:
        return "Autumn"

df['season'] = df['month'].apply(get_season)


#  BASIC ANALYSIS
print("\nWeather Counts:")
print(df['weather'].value_counts())

print("\nMax Temp:", df['temp'].max())
print("Min Temp:", df['temp'].min())

print("\nMost Common Weather:", df['weather'].mode()[0])


#  FILTERING OPERATIONS

hot_days = df[df['temp'] > 30]
humid_days = df[df['humidity'] > 80]

print("\nHot Days:", hot_days.shape)
print("Humid Days:", humid_days.shape)


#  GROUP BY ANALYSIS

print("\nAvg Temp by Weather:")
print(df.groupby('weather')['temp'].mean())

print("\nAvg Humidity by Weather:")
print(df.groupby('weather')['humidity'].mean())

print("\nMonthly Avg Temperature:")
print(df.groupby('month')['temp'].mean())

#  SORTING
print("\nTop Hot Days:")
print(df.sort_values(by='temp', ascending=False).head())



#  ENCODING FOR ML

from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()
df['weather_encoded'] = le.fit_transform(df['weather'])

print("\nEncoded Sample:")
print(df[['weather','weather_encoded']].head())



# VISUALIZATION SECTION

# 1. Temperature Distribution
plt.figure()
sns.histplot(df['temp'], kde=True)
plt.title("Temperature Distribution")
plt.savefig("images/1_temp_distribution.png")
plt.show()

# 2. Humidity Distribution
plt.figure()
sns.histplot(df['humidity'], kde=True, color='blue')
plt.title("Humidity Distribution")
plt.savefig("images/2_humidity_distribution.png")
plt.show()

# 3. Temp vs Humidity
plt.figure()
sns.scatterplot(x='temp', y='humidity', data=df)
plt.title("Temp vs Humidity")
plt.savefig("images/3_temp_vs_humidity.png")
plt.show()

# 4. Wind vs Temperature
plt.figure()
sns.scatterplot(x='wind_speed', y='temp', data=df)
plt.title("Wind Speed vs Temperature")
plt.savefig("images/4_wind_vs_temp.png")
plt.show()

# 5. Correlation Heatmap
plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("images/5_correlation_heatmap.png")
plt.show()

# 6. Monthly Temperature Trend
plt.figure()
df.groupby('month')['temp'].mean().plot(marker='o')
plt.title("Monthly Temperature Trend")
plt.xlabel("Month")
plt.ylabel("Temperature")
plt.grid()
plt.savefig("images/6_monthly_temp_trend.png")
plt.show()

# 7. Weather Count
plt.figure()
df['weather'].value_counts().head(10).plot(kind='bar')
plt.title("Weather Condition Count")
plt.savefig("images/7_weather_count.png")
plt.show()

# 8. Boxplot (Outliers)
plt.figure()
sns.boxplot(x=df['temp'])
plt.title("Temperature Outliers")
plt.savefig("images/8_temp_outliers.png")
plt.show()
