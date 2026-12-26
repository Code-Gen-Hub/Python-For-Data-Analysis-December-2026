# Import python library
import pandas as pd # handle data / data file
import matplotlib.pyplot as plt # visualize data

# Objective: Average annual salary for each department

# Step 1: Data Collection (existing data / API / web scraping)
url = 'https://github.com/Code-Gen-Hub/Data_Analytic_Workshop/raw/main/Employee%20Sample%20Data.xlsx'
data = pd.read_excel(url)
print(data.info())
print() # insert a blank line


# Step 2: Data Cleaning (duplicated data / missing value / incorrect data types / numpy)
# 2.1 check how many duplicated data - duplicated()
duplicated_data = data.duplicated().sum()
print(duplicated_data)
# no duplicate data, handle duplicated data codes will be provided after workshop

# 2.2 check for how many missing value - isna()
missing_value = data.isna().sum()
print(missing_value)
# remove missing value - dropna()
cleaned_data = data.dropna()
print(cleaned_data.info())

# Step 3: Data Analyse (small function / clustering)
# groupby() -> categorize department
# mean() -> calculate average annual salary
# reset_index() -> add on index, make your data more like table format
avg_salary = (
    cleaned_data.groupby('Department')
    ['Annual Salary'].mean()
    .reset_index()
)
print(avg_salary)

# Step 4: Data Visualization (seaborn)
# bar chart - bar(x, y)
plt.figure(figsize = (10, 3))
plt.bar(avg_salary['Department'], avg_salary['Annual Salary'])
plt.title('Average Salary by Department')
plt.xlabel('Department')
plt.ylabel('Annual Salary')
plt.show()
