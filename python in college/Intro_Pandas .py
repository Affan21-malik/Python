"""
----------------INTRODUCTION TO PANDAS------------------- 
"""
import pandas as pd

# CHECK PANDAS Version
print(pd.__version__)


"""
---------------1. Series- Create,Manupulate,Querry,Delete-----------
"""

'''Series is like a column in a table..It is a one-dimensional array holding 
data of any type.'''
#Create a series from a list

arr = [1,2,3,4,5,6,7,8,9]
S1 = pd.Series(arr)
print(S1)

order = [11,12,13,14,15,16,17,18,19]



S2 = pd.Series(data=arr, index=order)
print(S2)
new_index = ["a","b","c","d","e","f","g","h","i"]
S3 = pd.Series(arr, index=new_index)
S3


#Create Series form Dictionary
D = {
     'a':1,
     'b':2,
     'c':3,
     'd':4,
     'e':5}

S4 = pd.Series(D)
S4

S1
S1.index =['A1','B1','C1','D1','E1','F1','G1','H1','I1']
S1

# Slicing
#[start:end-1:step]

S1[:3] #[0:3-1]
S1[:-1]#[0:-1-1=-2]
S1[:-2]#----(0:-3)
S1[2:5:2]
S1[-2:]
S1[:0]

#append
S4
S1

S5 = S4.append(S1)
S5

"""Drop F1- Will not do the permanent change in the S5 unless we store it
 in variable"""
 
S5.drop("F1")
S5
new= S5.drop("F1")
new
# -------------Series Operation-----------


# Loading data 

df = pd.read_csv('E:/data/student.csv')
##------------------------------------------------------------------

arr1 = [0,1,2,3,4,5,7]
arr2 = [6,7,8,9,5]

S6 = pd.Series(arr2)
S6
S7 = pd.Series(arr1)
S7

S6.add(S7)
S6.sub(S7)
S6.mul(S7)
S6.div(S7)
S7.median()
S7.max()
S7.min()

S8 = S6.div(S7)
S8
print("Median : ", S8.median())
print("Max : ", S8.max())
print("Min : ", S8.min())

S9 = S6.mul(S7)
S9
print("Median : ", S9.median())
print("Max : ", S9.max())
print("Min : ", S9.min())


"""
-----------------DATAFRAME--------------------------------
"""
#Create DATAFRAME

#Define time sequence as index
dates = pd.date_range('today',periods=6)
dates
#Import numpy random array
import numpy as np
num_arr = np.random.randn(6,4)
num_arr

#use the table as the column name
columns = ['A','B','C','D']

#Dataframe
df1 = pd.DataFrame(num_arr, index=dates, columns=columns)
df1

#create Dataframe with dictionary array

data = {'animal':['cat','cat','snake','dog','dog','cat','snake','cat','dog','dog'],
        'age':[2.5,3,0.5,np.nan,5,2,4.5,np.nan,7,3],
        'visits':[1,3,2,3,2,3,1,1,2,1],
        'priority':['yes','yes','no','yes','no','no','no','yes','no','no']
        }
labels = ['a','b','c','d','e','f','g','h','i','j']

df2 = pd.DataFrame(data, index=labels)
df2
df2.dtypes

df2.head()
df2.head(2)
df2.tail()
df2.index
df2.columns
df2.values #create a numpy Array

#see the statistical data of the Dataframe
df2.describe()

#----------------------Dataframe Manupulation------------
#transpose or Flips rows and columns
df2
df2.T 

#sort data in Dataframe
df2.sort_values(by='age')

#Slicing Dataframe
df2[1:3]
df2.sort_values(by='age')[1:3]

#query Dataframe
df2[['age','visits']]

#iloc[start:end:step]
df2
df2.iloc[1:7:4] #[Start:end-1:step] #will take rows in slicing
df2.iloc[1:7:4, 0:2] # will slice both row and coloumns
df2.iloc[:, 0:2] # will take all the row and columns specific to the slicing

#create a copy
df4 = df2.copy()# No changes will be reflected in df2
df4
df3 = df2 # changes will be reflected in df2
df3

#To find the null vales
df3.isnull()
df3
df3.loc['f','age']=1.5
df2
df4

df3.mean()
df3['age'].mean()
df3['visits'].sum()
df3['visits'].min()
df3['visits'].max()
df3.sum()


"""
STRING
"""

string = pd.Series(['A','C','D','Aaa','BaCa',np.nan,'CBA','sea'])
string.str.lower()
string.str.upper()
string.str.title()
"""
Operations for Dataframe missing Values
"""
df3
df4 = df3.copy()
df4
df4.isnull()
df4.fillna(4)

mean_age = df4['age'].mean()
mean_age
df4= df4['age'].fillna(mean_age)
df4

df5 = df3.copy()
df5
df5.dropna()


"""
-------------------Dataframe File OPERATIONS-----------------
"""
df3
df3.to_csv('animal_info.csv')

df_animal= pd.read_csv('animal_info.csv')
df_animal
df3.to_excel('animal.xlsx',sheet_name='animal_Data')
df_animal2 = pd.read_excel('animal.xlsx','animal_Data') 
df_animal2


"""
-------------------Pandas COrrelation-----------------
"""
df_data = pd.read_csv('data.csv')
df_data

df_data.corr()

"""
The Result of the corr() method is a table with a lot of numbers that represents 
how well the relationship is between two columns.

The number varies from -1 to 1.

1 means that there is a 1 to 1 relationship (a perfect correlation), and for this data set,
 each time a value went up in the first column, the other one went up as well.

0.9 is also a good relationship, and if you increase one value, the other will probably increase as well.

-0.9 would be just as good relationship as 0.9, but if you increase one value, the other will probably go down.

0.2 means NOT a good relationship, meaning that if one value goes up does not mean that the other will.

What is a good correlation? It depends on the use, but I think it is safe to say you have to have at 
least 0.6 (or -0.6) to call it a good correlation.

"""