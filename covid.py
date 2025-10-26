import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data=pd.read_csv(r"C:\Users\HP\OneDrive\Desktop\DAwithPython\covid_19_data.csv")
#print(data.head())


""" Counting not null values """
#print(data.count())


""" Counting null values """
#print(data.isnull().sum())


""" Checking null values using heatmap """
#print(sns.heatmap(data.isnull()))
#plt.show()


""" Filling null values """
data=data.fillna("Unknown")


""" Q1. Show the number of Confirmed, Deaths and Recovered cases in each Region. """
#print(data.groupby('Region').sum())
#print(data.groupby('Region')[['Confirmed','Deaths','Recovered']].sum())


""" Q2. Remove all the records where Confirmed cases is less than 10. """
data=data[~(data.Confirmed<10)]


""" Q3. In which Region, maximum number of Confirmed cases were recorded? """
#print(data.groupby('Region').Confirmed.sum().sort_values(ascending=False))


""" Q4. In which Region, minimum number of Deaths cases were recorded? """
#print(data.groupby("Region").Deaths.sum().sort_values(ascending=True).head(30))


""" Q5. How many Confirmed \, Deaths and Recovered cases were reported from india till 29 april 2020? """
#print(data[data.Region=="India"])


""" Q6-A. Sort the entire data wrt No. of confirmed cases in ascending order. """
#print(data.sort_values(by=['Confirmed'])) # by default in ascending form
#print(data.sort_values(by=["Confirmed"],ascending=True))


""" Q6-B. Sort the entire data wrt no. of recovered cases in descending order. """
print(data.sort_values(by=['Recovered'],ascending=False))