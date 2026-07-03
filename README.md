# Airbnb NYC Market & Pricing Analysis

## Overview
This project performs an exploratory data analysis (EDA) and data cleaning on the Airbnb NYC 2019 dataset to uncover insights related to market trends and pricing. The analysis seeks to answer key business questions regarding pricing, neighborhood density, and host types.

## Project Structure
- **Airbnb_Analysis.py**: Main Python script that contains data loading, structural analysis, data cleaning, and data visualization processes.
- **logger_setup.py**: Script to configure and manage logging for tracking analysis steps.
- **testing_plotly.py**: Script used for creating interactive plots using the Plotly library.
- **Raw Dataset/**: Directory that stores the raw dataset used for analysis (`AB_NYC_2019.csv`).
- **Graph/**: Directory used to store generated visualization charts (e.g., heatmaps, bar charts, scatter plots).
- **Airbnb_Analysis_logs.log**: The log file where process events and data analysis summaries are recorded.

## Key Business Questions Addressed
This analysis provides solutions and insights for the following questions:
1. What is the average price when combining neighborhood group and room type?
2. Which neighborhood has the largest density of listings?
3. What is the relationship between price and the number of reviews?
4. How do Individual hosts compare to Multi-listing (Business) hosts in terms of pricing?
5. How are prices distributed geographically across NYC?

## Technologies Used
- **Python**: Core programming language.
- **Pandas**: Used for data manipulation, cleaning, and exploratory data analysis.
- **NumPy**: Used for numerical computations.
- **Matplotlib & Seaborn**: Used for generating static data visualizations.
- **Plotly**: Used for creating interactive visualizations.

## Outputs
The analysis outputs a series of graphs that provide visual answers to the business questions. These graphs are saved automatically into the `Graph` directory during the script execution. Additionally, detailed summaries and progress logs are saved in the `Airbnb_Analysis_logs.log` file.

## Visualizations

### NYC Price Map
![NYC Price Map](Graph/nyc_price_map.png)

### Price Heatmap
![Price Heatmap](Graph/price.heatmap.png)

### Top Neighbourhoods
![Top Neighbourhoods](Graph/top_neighbourhoods.png)

### Host Type vs Price
![Host Type vs Price](Graph/host_type_price.png)
