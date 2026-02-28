#### 24/02/2024
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#create a sample dataframe
data={
    "name":["John","Tola","sara","mike","Anna"],
   "age":[30,25,28,35,22],
    "city":["New york","London","Tokyo","Chicago","Paris"],
    "height":[1.75,1.65,1.80,1.70,1.60],
}
print(data)

df1=pd.DataFrame(data)
print(df1)

# import a dataset from a CSV file
df2 = pd.read_csv('https://people.sc.fsu.edu/~jburkardt/data/csv/freshman_kgs.csv')

print(df2.head())
# inspect the DATASET

print(df2.columns) # this will print the column names of the dataframe


print(df2.info()) # this will print the summary of the dataframe including the number of non-null values and the data types of each column


print(df2.describe())   # this will print the summary statistics of the numerical columns in the dataframe

print(df2.shape) # this will print the number of rows and columns in the dataframe

print(df2.isnull().sum()) # this will print the number of missing values in each column of the dataframe

print(df2['Sex'].value_counts()) # this will print the count of each unique value in the 'Sex' column

# make the variable names more readable
df2.columns = (
    df2.columns
      .str.replace('"', '', regex=False) # this will remove the double quotes from the column names
      .str.strip() # this will remove any leading or trailing whitespace from the column names
      .str.replace(' ', '_') # this will replace any spaces in the column names with underscores
      .str.replace('[()]', '', regex=True) # this will remove any parentheses from the column names
)

print(df2.columns)

## univariate analysis

print(df2['Weight_Apr'].groupby(df2['Sex']).mean())# this will create a histogram of the 'Weight_Apr' column grouped by 'Sex'

# for BMI in April
print(df2['BMI_Apr'].groupby(df2['Sex']).mean()) # this will create a histogram of the 'BMI_Apr' column

# plot histogram for BMI in April

plt.figure() # this will create a new figure for the plot
sns.histplot(df2['BMI_Apr'], kde=True) # this will create a histogram of the 'BMI_Apr' column with a kernel density estimate (KDE) curve
plt.title("Distribution of BMI of Freshmen in April") # this will set the title of the plot
plt.xlabel("BMI in April (kg/m^2)")    # this will set the label for the x-axis


# plot the boxplot of BMI in April
sns.boxplot(y=df2["BMI_Apr"]) # this will create a boxplot of the 'BMI_Apr' column
plt.title("Boxplot of BMI of Freshmen in April") # this will set the title of the plot
plt.ylabel("BMI in April (kg/m^2)") # this will set the label for the y-axis
plt.show() # this will display the plot

### statistical tests
from scipy.stats import ttest_ind   # this imports independent sample t test capabilities
male_weights = df2[df2['Sex'] == 'M']['Weight_Apr']  # to filter out the males in April
female_weights = df[df['Sex'] == 'F']['Weight_Apr'] # to filter out the females in April
t_stat, p_value = ttest_ind(male_weights, female_weights) # t test and the p-value
print(f"T-statistic: {t_stat}, P-value: {p_value}")

######## 26/02/2026
from scipy.stats import ttest_ind
male_weights = df2[df2['Sex'] == 'M']['Weight_Apr'] 
female_weights = df[df['Sex'] == 'F']['Weight_Apr'] 
t_stat,p-value=ttest_rel(april_BMI,september_BMI)
print("paired T_test results for BMI:")
print(f"T_statistics:{t_stat},p_value:{p_value}")
########### correlation analysis
correlation_matrix=df2['weight_Apr','Weight_sep','BMI_sep']].corr()
print(correlation_matrix)