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

---

## Business Insights

### 1. 🏙️ Manhattan Commands Premium Prices Across All Room Types
The pricing heatmap reveals that Manhattan is the most expensive neighbourhood group in NYC across every room category. Entire homes/apartments average **$216** per night, private rooms **$106**, and even shared rooms average **$84** — all significantly higher than any other borough. This signals strong demand from tourists and business travelers in Manhattan and justifies premium pricing strategies for hosts in this area.

### 2. 🏘️ Williamsburg & Bedford-Stuyvesant Dominate Listing Density
The top 10 neighbourhoods by listing count shows that **Williamsburg (3,904 listings)** and **Bedford-Stuyvesant (3,694 listings)** are the two most densely listed areas in the entire NYC Airbnb market. Both are Brooklyn neighbourhoods, indicating fierce supply competition there. Hosts in these markets must focus on differentiation through quality and amenities rather than price alone.

### 3. 💰 Individual Hosts Price Higher Than Business Hosts
The host type analysis reveals a counterintuitive finding: **Individual hosts** (those with a single listing) charge a higher average price of **$142/night**, compared to **Business (multi-listing) hosts** who average **$128/night**. Business hosts (16,437 listings) appear to follow a volume-over-margin strategy, pricing competitively to maintain high occupancy across their portfolio. Individual hosts may price higher due to unique or personalised properties.

### 4. 📉 High-Priced Listings Attract Fewer Reviews
The scatter plot analysis of Price vs. Number of Reviews indicates that listings at the lower-to-mid price range accumulate the most reviews, suggesting higher booking frequency. As price increases, review volume drops sharply — meaning premium listings are booked less frequently. This suggests that high-priced hosts may need to invest more in marketing and listing quality to remain competitive.

### 5. 🗺️ Geographic Price Concentration in Southern Manhattan
The NYC price distribution map shows that the highest-priced listings (represented by bright viridis colour values) are geographically concentrated in **lower Manhattan (south)**, confirming that proximity to central business districts and tourist attractions is a primary price driver. Outer boroughs like the Bronx ($125 avg. for entire homes) and Staten Island ($131 avg.) remain the most affordable options with significantly lower listing density.

---

## Conclusion

This Airbnb NYC 2019 Market & Pricing Analysis — built on a dataset of **48,895 listings** — reveals a market deeply segmented by location, room type, and host strategy.

**Manhattan is the undisputed pricing capital** of the NYC Airbnb market, with entire home rentals averaging $216/night — nearly 1.3× higher than Brooklyn and 1.5× higher than the Bronx. The market is highly concentrated, with Brooklyn's Williamsburg and Bedford-Stuyvesant together accounting for over **7,500 listings**, creating a high-competition zone where price alone cannot be a differentiator.

A key strategic finding is that **individual hosts outprice business hosts** ($142 vs. $128 average), suggesting that unique, owner-managed properties hold perceived value that justifies premium rates. Business hosts appear to optimise for occupancy volume across their multi-listing portfolio.

The inverse relationship between price and review count highlights a fundamental market dynamic: **affordability drives bookings and social proof**. Hosts pricing above the market median should invest in professional photography, enhanced descriptions, and guest experience to compensate for lower booking frequency.

Overall, the analysis demonstrates that **location, room type, and host listing strategy** are the three primary levers influencing price in the NYC Airbnb market, offering actionable guidance for both new and existing hosts looking to optimise their pricing and market positioning.
