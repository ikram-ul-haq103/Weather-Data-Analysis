# 🌦️ Weather Data Analysis Project

## 📌 Overview
This project performs **Exploratory Data Analysis (EDA), Feature Engineering, and Data Visualization** on a real-world weather dataset using Python. The goal is to understand weather patterns, trends, and relationships between different weather variables.

---

## 🛠️ Technologies Used
- Python 🐍
- Pandas 📊
- NumPy 🔢
- Matplotlib 📈
- Seaborn 🎨
- Scikit-learn 🤖

---

## 📂 Dataset Description
The dataset contains weather information including:

- Date/Time
- Temperature
- Dew Point Temperature
- Humidity
- Wind Speed
- Visibility
- Pressure
- Weather Condition

---

## 🔄 Data Preprocessing
- Converted `Date/Time` into datetime format
- Renamed columns for better readability
- Checked missing values
- Extracted time-based features (year, month, day, hour)
- Created a new feature `season`

---

## 📊 Feature Engineering
New features created:
- Year
- Month
- Day
- Hour
- Season (Winter, Spring, Summer, Autumn)
- Encoded weather labels for ML readiness

---

## 📈 Exploratory Data Analysis (EDA)
Performed analysis such as:
- Weather condition distribution
- Maximum and minimum temperature
- Most frequent weather condition
- Hot and humid day filtering
- Group-by analysis (weather vs temperature & humidity)
- Monthly temperature trends
- Sorting hottest days

---

## 📉 Visualizations

The following graphs are generated and saved in the `images/` folder:

1. Temperature Distribution  
2. Humidity Distribution  
3. Temperature vs Humidity  
4. Wind Speed vs Temperature  
5. Correlation Heatmap  
6. Monthly Temperature Trend  
7. Weather Condition Count  
8. Temperature Outliers (Boxplot)  

---

## 📁 Project Structure
Weather Data Analysis/
│
├── Weather Data.csv
├── weather_analysis.py
├── README.md
│
├── images/
│ ├── 1_temp_distribution.png
│ ├── 2_humidity_distribution.png
│ ├── 3_temp_vs_humidity.png
│ ├── 4_wind_vs_temp.png
│ ├── 5_correlation_heatmap.png
│ ├── 6_monthly_temp_trend.png
│ ├── 7_weather_count.png
│ ├── 8_temp_outliers.png


---

## 🚀 How to Run the Project

### 1. Clone the repository
bash
git clone https://github.com/your-username/weather-analysis.git
2. Install dependencies
pip install pandas numpy matplotlib seaborn scikit-learn
3. Run the script
python weather_analysis.py



