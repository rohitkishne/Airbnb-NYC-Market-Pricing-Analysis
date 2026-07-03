# Import Python Libraries
import io
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
# import logger_setup 
# import logging

# Create an in-memory text stream buffer.
# Instead of writing to a physical file on disk or the terminal screen.
# This object acts as a temporary "virtual file" stored entirely.
buffer = io.StringIO()

# Read Data and EDA
df = pd.read_csv("./Raw Dataset/AB_NYC_2019.csv")

# Redirect the output of df.info().
# By default, df.info() prints directly to sys.stdout (console screen)
# Passing our virtual file to the 'buf' parameter forces pandas to write
# the dataframe structural summary into the memory buffer instead.
df.info(buf=buffer)

# Retrieve the intercepted data.
# If you ever need to use, inspect, or log that information later in your script,
# you can extract the full string out of the buffer like this:
info_string = buffer.getvalue()



# Data Cleaning

# Drop the columns 'host_name' and 'last_review'
df = df.drop(columns=['host_name','last_review'])

# Fill the 'reviews per month' with 0 if it is null and missing
df['reviews_per_month'] = df['reviews_per_month'].fillna(0)

# Remove invalid/zero 'prices' and extreme outliers (top 1%)
df = df[df['price']>0]
df = df[df['price'] < df['price'].quantile(0.99)]


# Airbnb has a dataset of NYC, and finding Some problem solutions of the
# following buiness questions:

"""
P.1: What is the average price of combine neighbourhood group and room type?
P.2: Which neighbourhood has a largest density?
P.3: Relationshiop between Price and number of reviews?
P.4: How is Individual hosts vs Multi-listing (business) hosts differs?
P.5: How is there distribution of geographically price in NYC? 
"""


# Dummy/Placeholder DataFrame structure for execution safety
# df = pd.read_csv("your_data.csv")

# ==========================================
# P.1: Average price by neighbourhood group & room type (Heatmap)
# ==========================================
price_summary = df.groupby(['neighbourhood_group', 'room_type'])['price'].mean().reset_index()
pivot = price_summary.pivot(index='neighbourhood_group', columns='room_type', values='price')


# Plotly Integration
fig1 = px.imshow(
    pivot,
    labels=dict(x="Room Type", y="Neighbourhood Group", color="Avg Price"),
    text_auto='.0f',
    color_continuous_scale='YlGnBu',
    title='Average price by neighbourhood group & room type'
)
fig1.update_layout(title_x=0.5)
fig1.write_image('price.heatmap.png')
fig1.show()


# ==========================================
# P.2: Top 10 neighbourhoods by listing count (Horizontal Bar Chart)
# ==========================================
top_neighbourhoods = df['neighbourhood'].value_counts().head(10).reset_index()
top_neighbourhoods.columns = ['neighbourhood', 'count']


# Plotly Integration
fig2 = px.bar(
    top_neighbourhoods,
    x='count',
    y='neighbourhood',
    orientation='h',
    title='Top 10 neighbourhoods by Listing count',
    color_discrete_sequence=['teal']
)
fig2.update_layout(yaxis={'categoryorder': 'total ascending'}, title_x=0.5)
fig2.write_image('top_neighbourhoods.png')
fig2.show()


# ==========================================
# P.3: Price vs number of reviews (Scatter Plot)
# ==========================================
# Plotly Integration
fig3 = px.scatter(
    df,
    x='price',
    y='number_of_reviews',
    color='room_type',
    opacity=0.5,
    title='Price vs Number of Reviews'
)
fig3.update_layout(title_x=0.5)
fig3.write_image('price_vs_reviews.png')
fig3.show()


# ==========================================
# P.4: Individual vs Business host pricing (Box Plot)
# ==========================================
df['host_type'] = df['calculated_host_listings_count'].apply(lambda x : 'Individual' if x==1 else 'Business')
host_summary = df.groupby('host_type')['price'].agg(['mean','count'])


# Plotly Integration
fig4 = px.box(
    df,
    x='host_type',
    y='price',
    title='Price Distribution: Individual vs Business Hosts'
)
fig4.update_yaxes(range=[0, 500])
fig4.update_layout(title_x=0.5)
fig4.write_image('host_type_price.png')
fig4.show()


# ==========================================
# P.5: Geographic price distribution map (Scatter Map/Plot)
# ==========================================


# Plotly Integration (Using scattermap for geographic context, falls back to scatter if coordinate systems differ)
fig5 = px.scatter(
    df,
    x='longitude',
    y='latitude',
    color='price',
    size='price',
    color_continuous_scale='viridis',
    opacity=0.6,
    size_max=20,
    title='NYC Airbnb Listings — Price Distribution Map'
)
fig5.update_layout(title_x=0.5)
fig5.write_image('nyc_price_map.png')
fig5.show()