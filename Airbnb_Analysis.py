# Import Python Libraries
import io
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import logger_setup 
import logging

# Create an in-memory text stream buffer.
# Instead of writing to a physical file on disk or the terminal screen.
# This object acts as a temporary "virtual file" stored entirely.
buffer = io.StringIO()

# Read Data and EDA
df = pd.read_csv("./Raw Dataset/AB_NYC_2019.csv")
logging.info("Data loaded Successfully")

logging.info("Data Structural Analysis Started...")

logging.info(f"Data Top 5 Sample:\n {df.head()}")
logging.info(f"Data Bottom 5 Sample:\n {df.tail()}")
logging.info(f"Data Shape: {df.shape}")

# Redirect the output of df.info().
# By default, df.info() prints directly to sys.stdout (console screen)
# Passing our virtual file to the 'buf' parameter forces pandas to write
# the dataframe structural summary into the memory buffer instead.
df.info(buf=buffer)

# Retrieve the intercepted data.
# If you ever need to use, inspect, or log that information later in your script,
# you can extract the full string out of the buffer like this:
info_string = buffer.getvalue()

logging.info(f"Data Information:\n {info_string}")
logging.info(f"Data Summary:\n {df.describe()}")
logging.info(f"Data Contains Null/NAN Values ?:\n {df.isnull().sum()}")
logging.info(f"Data Contains Duplicates Values ?: {df.duplicated().sum()}")
logging.info(f"Data Frequency count with unique values in neighbourhood_group column:\n {df['neighbourhood_group'].value_counts()}")
logging.info(f"Data Frequency count with unique values in room_type column:\n {df['room_type'].value_counts()}")

logging.info("Data Structural Analysis Ended!")
logging.info("*"*50)

# Data Cleaning
logging.info("Data Cleaning Started...")

# Drop the columns 'host_name' and 'last_review'
df = df.drop(columns=['host_name','last_review'])

# Fill the 'reviews per month' with 0 if it is null and missing
df['reviews_per_month'] = df['reviews_per_month'].fillna(0)

# Remove invalid/zero 'prices' and extreme outliers (top 1%)
df = df[df['price']>0]
df = df[df['price'] < df['price'].quantile(0.99)]

logging.info("Data Cleaning Ended !")
logging.info("*"*50)

# Airbnb has a dataset of NYC, and finding Some problem solutions of the
# following buiness questions:

"""
P.1: What is the average price of combine neighbourhood group and room type?
P.2: Which neighbourhood has a largest density?
P.3: Relationshiop between Price and number of reviews?
P.4: How is Individual hosts vs Multi-listing (business) hosts differs?
P.5: How is there distribution of geographically price in NYC? 
"""

# Solving this Challenges:
# P.1: Solution - Average price by neighbourhood group & room type:
price_summary = df.groupby(['neighbourhood_group','room_type'])['price'].mean().reset_index()
pivot = price_summary.pivot(index='neighbourhood_group', columns='room_type', values='price')
logging.info(f"Average price by neighbourhood group & room type:\n {pivot}")

# Create Graph
plt.figure(figsize=(8,5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap='YlGnBu')
plt.title(' Average price by neighbourhood group & room type')
plt.tight_layout()
plt.savefig('./Graph/price.heatmap.png')
plt.show()

# P.2: Solution - Top 10 neighbourhoods by listing count:
top_neighbourhoods = df['neighbourhood'].value_counts().head(10)
logging.info(f"Top 10 neighbourhoods by listing count:\n {top_neighbourhoods}")

# Create Graph
plt.figure(figsize=(8,6))
top_neighbourhoods.plot(kind='barh', color='teal')
plt.title('Top 10 neighbourhoods by Listing count')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('./Graph/top_neighbourhoods.png')
plt.show()

# P.3: Solution -  Price vs number of reviews: 
# Create Graph
logging.info("Price vs Number of Reviews Done.")
plt.figure(figsize=(9,6))
sns.scatterplot(data=df, x='price', y='number_of_reviews', hue='room_type', alpha=0.5)
plt.title('Price vs Number of Reviews')
plt.tight_layout()
plt.savefig('price_vs_reviews.png')
plt.show()

# P.4: Solution -  Individual vs Business host pricing:
df['host_type'] = df['calculated_host_listings_count'].apply(lambda x : 'Individual' if x==1 else 'Business')
host_summary = df.groupby('host_type')['price'].agg(['mean','count'])
logging.info(f"Individual vs Business host pricing:\n {host_summary}")

# Create Graph
plt.figure(figsize=(8,6))
sns.boxplot(data=df, x='host_type', y='price')
plt.ylim(0,500)
plt.title('Price Distribution: Individual vs Business Hosts')
plt.tight_layout()
plt.savefig('./Graph/host_type_price.png')
plt.show()

# P.5: Solution -   Geographic price distribution map: 
logging.info("Geographic price distribution map Analysis. Done !")
# Create Graph
plt.figure(figsize=(10,8))
sns.scatterplot(data=df, x='latitude', y='longitude', hue='price', size='price', palette='viridis', alpha=0.6, sizes=(10,100))
plt.title('NYC Airbnb Listings — Price Distribution Map')
plt.tight_layout()
plt.savefig('./Graph/nyc_price_map.png')
plt.show()

