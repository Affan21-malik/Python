import pandas as pd 
import matplotlib.pyplot as plt
df = pd.read_csv('E:/ABES Work/Data Visulization 25VA301/student.csv')
print(df.info()) 
print(df.describe())
print(df.shape) 
print(df.head()) 
print(df.head(15))
#using tail()
print(df.tail())     # Will display only last 5 rows from bottom by default
print(df.tail(15))  # last 15 rows from bottom including header



# export the data set from source file
df1 = pd.DataFrame(df,columns=['school_name','age'])
df1
plt.plot(df1, color='red', marker='o', linestyle='dashed', linewidth=2)    
 # show the visulization of the data where red color ('r'), circle marker ('o'), dashed line ('--')
plt.xlabel('Student_Name')
plt.ylabel('Age')
plt.title('Student Performance Analysis')
plt.show()

# Export the Result for Checking Purpose
df1.to_csv('E:/ABES Work/Data Visulization 25VA301/info1.csv')

#Data Cleaning Phase
#Case-1: using dropna() By default, the dropna() method returns a new DataFrame, and will not change the original.
#function it will drop rows that has NULL Value
df = pd.read_csv('E:/ABES Work/Data Visulization 25VA301/student1.csv')
print(df.shape)
newdf = df.dropna() # After applying the Dropna method 
print(newdf.shape)

newdf.to_csv('E:/ABES Work/Data Visulization 25VA301/info2.csv',index=False)  # Data will be reduce as Dropna will remove empty cell /Row

#Case2-dropna(inplace = True) will NOT return a new DataFrame, but it will remove all rows containing NULL values from the original DataFrame.
import pandas as pd 
import matplotlib.pyplot as plt
df = pd.read_csv('E:/ABES Work/Data Visulization 25VA301/student1.csv')
print("Original Shape:", df.shape)
newdf = df.dropna(inplace = True)  # if using Inplace=True then change will be done in original dataset 
print("Original Shape:", df.shape)

# df is now the cleaned DataFrame
print("\nCleaned DataFrame Information:")
print(df.info())
print("Cleaned Shape:", df.shape)
df.to_csv('E:/ABES Work/Data Visulization 25VA301/Cleandata.csv')

#Case-3 Handle specific columns empty cell df.dropna(subset=['Age', 'Email'])  data handling in case of missing data

#check the missing values in age column/Attribute
import pandas as pd 
import matplotlib.pyplot as plt
df = pd.read_csv('E:/ABES Work/Data Visulization 25VA301/student1.csv')
df.info()
print("Original data Shape:", df.shape)
df1 = pd.DataFrame(df,columns=['school_name','age'])
df1.isnull().sum()
df1
test = pd.isnull(df1["age"])   # Only for Singal Column
print("Total Null/Empty Cell", df1['age'])
newdata=df1.dropna(subset=['school_name','age']) #Drops rows only if they have missing values in 'Age' or 'Email'
newdata
print("After Cleaned data Shape  is:", newdata.shape)

#Case-4 Drop columns instead of rows if any If a column is mostly empty 
# to remove the entire column from your CSV, use axis parameter to 1 or 'columns'
import pandas as pd 
import matplotlib.pyplot as plt
df = pd.read_csv('E:/ABES Work/Data Visulization 25VA301/student1.csv')
df.info()
df.isnull().sum()
print("Original data Shape:", df.shape)
print("Before deleting column:")
print(df.head(2))
df.dropna(axis='columns', inplace=True)
print("After Deleting Empty coulmn data Shape  is:", df.shape)  # So check now Some Column has been deleted

#**************************************** Delete Specific Column from the data set
import pandas as pd

df = pd.read_csv('E:/ABES Work/Data Visulization 25VA301/student1.csv')

print("Before deleting column:")
print(df.head(1))

# Delete Age column
df.drop('age', axis=1, inplace=True)

print("\nAfter deleting column:")
print(df.head())  

# Instead of Removing the Row or Column fill in the missing values by using the Mean, Median, Mode
import pandas as pd
# Read CSV file
df = pd.read_csv('E:/ABES Work/Data Visulization 25VA301/student1.csv')
# Create a new DataFrame with selected columns
#df1 = pd.DataFrame(df, columns=['school_name', 'age'])
# Check missing values
print("Missing values before filling:")
print(df.isnull().sum())
# Fill missing age values with 99
df["age"].fillna(99, inplace=False)
# Check missing values after filling
print("\nMissing values after filling:")

# Display updated DataFrame
print("\nUpdated DataFrame:")
print(df)
# Save updated DataFrame
df.to_csv('E:/ABES Work/Data Visulization 25VA301/updatedata3.csv',index=False)




#****************************************************************
import seaborn as sns
import matplotlib.pyplot as plt
sns.histplot(x='Salary', data=df, )
plt.show()
sns.boxplot( x="Salary", y='Team', data=df, )
plt.show()
# Scatter Boxplot For Data Visualization
sns.scatterplot( x="Salary", y='Team', data=df, hue='Gender', size='Bonus %')
# Placing Legend outside the Figure
plt.legend(bbox_to_anchor=(1, 1), loc= 'upper right')
plt.show()
sns.pairplot(df, hue='Gender', height=2)
