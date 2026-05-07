#!/usr/bin/env python
# coding: utf-8

# # Introduction
# 
# In part 1 of this assessment, you will complete several requested SQL queries in order to extract data, analyze, and provide insights from a single provided SQL database. You will also visualize the key results of 3 of these queries. There are also several 'Reflection' questions that ask you to write out a text based answer in the provided markdown cell. Following the guided question and answer section, in part 2 you will explore a second dataset on your own using SQL in order to conduct a preliminary analysis. You will be asked to produce a very short slide presentation highlighting the work you did for this second section.
# 
# ## Objectives
# You will be able to:
# - Interpret "word problems" and translate them into SQL queries
# - Decide and perform whichever type of JOIN is best for retrieving desired data
# - Use GROUP BY statements to apply aggregate functions like COUNT, MAX, MIN, and SUM
# - Use the HAVING clause to compare different aggregates
# - Write subqueries to decompose complex queries
# - Visualize data using matplotlib, seaborn, or pandas
# - Choose the correct chart type based on the given data
# 

# ## Part 1: Guided SQL Queries
# 
# ### Your Task: Querying a Customer Database
# 
# ![toy car picture](images/toycars.jpg)
# 

# ### Business Understanding
# Your employer sells wholesale miniature models of products such as classic cars, motorcycles, and planes. They want you to pull several reports on different segments of their past customers, in order to better understand past sales as well as determine which customers will receive promotional material. They are also interested in investigating which products have performed the best, as well as having several smaller asks.
# 
# In addition to providing the requested data from the SQL database you have also been asked to create some basic visuals to display some of the more insightful information. It is up to your discretion to choose the correct plot/chart type for the data in question. **Questions that want you to visualize the results will be explicitly marked**.
# 
# ### Data Understanding
# You may remember this database from a previous lab. As a refresher, here's the ERD diagram for this database:
# 
# ![ERD picture](images/ERD.png)
# 
# The queries you are asked to write will become more complex over the course of the lab.
# 
# 

# ### Getting Started
# For this assessment you are expected to make use of both sqlite3 and the Pandas libraries in order to write, execute, and return SQL queries as a Pandas DataFrame. Assign each returned answer as its own explicit variable.
# 
# For the visualization piece you are expected to utilize either Pandas, Seaborn, or Matplotlib to create your visuals. Make sure you are providing verbose labels and titles according to the data you are being asked to visualize. Do not worry too much about choosing a 'style' or 'context' instead focus on conveying the requested information correctly.
# 
# ### Step 1: Connect to Data
# 
# In the cell below
# - Import the necessary libraries
# - Establish a connection to the database data.sqlite

# In[43]:


# Replace None with your code
# Imports
import pandas as pd
import sqlite3
import seaborn as sns
import matplotlib.pyplot as plt

# Create connection to database
conn=sqlite3. connect('data.sqlite')


# ### Step 2: Limited Edition California Product
# The California sales rep team is interested in running promotional material for a new limited edition model they are releasing based on the famous San Francisco Cable Cars. This product will only be available to customer stores based in California and given its high price value they want to first target promotional material to existing California customers with a high credit limit. Upon communicating with the accounting department, a credit limit of over 25,000 is considered to be high. 
# 
# Execute a SQl query that returns which customers the sales rep team wants to market to first.
# *Hint*: Make sure creditLimit is numeric.

# In[9]:


# Replace None with your code
customer_sales="""
SELECT customerName, state, creditLimit
FROM customers
WHERE state = 'CA'
  AND creditLimit > 25000;
  """
pd.read_sql(customer_sales,conn)


# ### Step 3: International Collectable Campaign
# 
# The international sales rep team has reached out to you to help them identify partners for a 'Collectable' marketing campaign that highlights the potential collectors value in purchasing these model kits. They want to try and promote a 'collect them all' mentality. The team had a great idea to partner with any of their international customers (non-US) who have "Collect" in their name as a tie in to the larger theme.
# 
# Execute a SQL that returns the customers in question.

# In[14]:


# Replace None with your code
# Replace None with your code
international_sales ="""
SELECT customerName, country
FROM customers
WHERE country!= 'USA'
    AND customerName LIKE "%Collect%";
  """
pd.read_sql(international_sales,conn)


# ## Reflection Question:
# 
# Describe the WHERE clause you used in the above query to a non-technical manager who wants to be ensured that you are properly filtering and only selecting the requested data. How is the operator and conditional expression you are using acting to accomplish this?
# 
# ## Type your answer in markdown here!

# First, we excluded any customers based in the United States. This ensures we are only looking at international customers.
# Second, we selected only customers whose names include the word “Collect,” which aligns with the campaign theme.

# ### Step 4: USA Credit and Inventory Policy - Visual Required
# The USA based product team is planning to adjust its credit policies and inventory allocation strategy based on the average credit limit of its customers. They would like to target this strategy at a state level with several goals in mind. 
# 1. Optimize inventory distribution:
#     - States with higher average credit limits might be able to place larger orders, justifying priority in inventory allocation.
#     - This could help ensure that states with more purchasing power always have products in stock.
# 2. Tailor credit policies:
#     - Adjust credit limits for new customers based on the state average.
#     - Identify states where they might be too conservative or too liberal with credit limits.
# 3. Target marketing and sales efforts:
#     - Focus promotional campaigns on states with higher credit limits, potentially leading to larger orders.
#     - Develop strategies to increase sales in states with lower average credit limits.
# 
# Execute a SQl query that returns the information required to address this ask.

# In[20]:


# Replace None with your code
inventory_policy="""
        SELECT state,
            AVG(creditLimit) AS avg_credit_limit,
            COUNT(customerNumber) AS total_customers
        FROM customers
        WHERE country = 'USA'
            AND state IS NOT NULL
        GROUP BY state
        ORDER BY avg_credit_limit DESC;
  """
pd.read_sql(inventory_policy,conn)


# Once you have the information returned in a dataframe, select an appropriate visualization to represent this data. You are welcome to utilize matplotlib, seaborn, or pandas plotting to produce your visual. Ensure that it has a verbose title and axis labels!

# In[21]:


# Replace None with your visual code
# Produce a visual to represent the average credit limit by state
df = pd.read_sql(inventory_policy, conn)

df.plot(kind='bar', x='state', y='avg_credit_limit', figsize=(10,6))


# ### Step 5: Top Customers - Visual Required
# The company is approaching its 10 year anniversary and wants to acknowledge and thank its top customers with personalized communication. They have asked you to determine the top 10 customers based on the total amount of payments made, making sure to return the customer name for clarity. 
# 
# Execute a SQl query that returns the information required to address this ask.
# 

# In[34]:


# Replace None with your code
top_clients="""
SELECT customers.customerName, 
        SUM(payments.amount) AS total_payments
FROM customers
JOIN payments
        on customers.customerNumber=payments.customerNumber
GROUP BY customers.customerName        
ORDER BY total_payments DESC
LIMIT 10;
  """
pd.read_sql(top_clients,conn)


# Once you have the information returned in a dataframe, select an appropriate visualization to represent this data. You are welcome to utilize matplotlib, seaborn, or pandas plotting to produce your visual. Ensure that it has a verbose title and axis labels!

# In[47]:


# Replace None with your visual code
# Produce a visual to represent the top ten customers in terms of total payments
# Load data
df = pd.read_sql(top_clients, conn)

# Sort so the largest appears at the top
df = df.sort_values(by='total_payments', ascending=True)

# Plot
plt.figure(figsize=(10, 8))
plt.bar(df['customerName'], df['total_payments'], color='skyblue')

# Labels and title
plt.xlabel('Total Payments (USD)')
plt.ylabel('Customer Name')
plt.title('Top 10 Customers by Total Payments Over Company Lifetime')

plt.xticks(rotation=90)
plt.tight_layout()
plt.show()


# ### Step 6: Top Customer + Product Quantities
# The product team is running an analysis on popular and common products sold to each customer in order to try and determine what new products they should be looking at to include in their catalog. This data will also be used by individual sales reps to recommend similar products to each customer next time they place an order. 
# 
# They have asked you to query information, for each customer, about any product they have purchased 10 or more units of. In addition they would like the full set of data to be sorted in ascending order by the total amount purchased.
# 
# Execute a SQl query that returns the information required to address this ask.
# 
# Hint: For this one, you'll need to make use of HAVING, GROUP BY, and ORDER BY — make sure you get the order of them correct!

# In[48]:


# Replace None with you code
# Replace None with your code
product_reqirements="""
SELECT c.customerName,
       p.productName,
       SUM(od.quantityOrdered) AS total_quantity
FROM customers c
JOIN orders o
  ON c.customerNumber = o.customerNumber
JOIN orderdetails od
  ON o.orderNumber = od.orderNumber
JOIN products p
  ON od.productCode = p.productCode
GROUP BY c.customerName, p.productName
HAVING SUM(od.quantityOrdered) >= 10
ORDER BY total_quantity ASC;
"""
pd.read_sql(product_reqirements,conn)


# ### Step 7: Product Analysis - Visual Required
# 
# The product team is looking into the demand across its different product lines. They are conducting a comprehensive review of its product portfolio and inventory management strategies. You have been asked to query data pertaining to each different product line, that contains the total quantity ordered and the total number of products for each respective product line. By examining the number of products and total quantity ordered for each product line, the company aims to:
# 1. Optimize product mix:
#     - Identify which product lines have the most diverse offerings (high number of products)
#     - Determine which lines are most popular (high total quantity ordered)
#     - Compare if lines with more products necessarily lead to more orders
# 2. Improve inventory management:
#     - Adjust stock levels based on the popularity of each product line
#     - Identify potential overstocking in lines with low order quantities
#     - Ensure adequate variety in high-performing product lines
# 3. Adjust marketing strategy:
#     - Focus promotional efforts on product lines with high potential (many products but lower order quantities)
#     - Capitalize on the popularity of high-performing lines in marketing campaigns
# 4. Advise Product development:
#     - Invest in expanding product ranges for lines with high order quantities
#     - Consider phasing out or revamping product lines with low numbers of products and low order quantities
# 
# Hint: Think about how you can and might have to utilize SQL DISTINCT statement
# 
# Execute a SQl query that returns the information required to address this ask.

# In[49]:


# Replace None with your code
product_analysis="""
SELECT p.productLine,
       COUNT(DISTINCT p.productCode) AS total_products,
       SUM(od.quantityOrdered) AS total_quantity_ordered
FROM products p
JOIN orderdetails od
  ON p.productCode = od.productCode
GROUP BY p.productLine
ORDER BY total_quantity_ordered DESC;
"""
pd.read_sql(product_analysis,conn)


# Once you have the information returned in a dataframe, select an appropriate visualization to represent the relationship between total quantity ordered and the number of products in order to perform a preliminary investigation into the question of if more products lead to more orders. You are welcome to utilize matplotlib, seaborn, or pandas plotting to produce your visual. Ensure that it has a verbose title and axis labels!

# In[54]:


# Replace None with your visual code
# Produce a visual to represent the the relation between number of products and the total amount ordered
# Load data
df = pd.read_sql(product_analysis, conn)

plt.figure(figsize=(8, 6))

# Scatter plot
plt.scatter(df['total_products'], df['total_quantity_ordered'], s=100)

# Labels and title
plt.xlabel('Number of Products in Product Line')
plt.ylabel('Total Quantity Ordered')
plt.title('Relationship Between Product Line Size and Total Quantity Ordered')

plt.grid(True)
plt.tight_layout()
plt.show()


# ## Reflection Question:
# 
# Please explain your choice in the type of visual you used in order to highlight and represent the data from the above query. In a non-technical manner explain why that chart type makes sense for the information being conveyed. What does this visual convey in the context of the question it was asked for?
# 
# ## Type your answer in markdown here!

# ### Step 8: Remote Offices
# Upper management is considering a shift to hybrid and remote work for certain locations and roles. They have tasked you with providing them data about employees who work in any office that has fewer than 5 total employees so they can better understand how to support those employees remotely when offices are shut down. 
# 
# Be sure to include information about the employees job and supervisor so management can adjust everyone to remote work properly.
# 
# Hint: Utilize a subquery to find the relevant offices
# 
# Execute a SQl query that returns the information required to address this ask.

# In[55]:


# Replace None with your code
remote="""
SELECT e.employeeNumber,
       e.firstName,
       e.lastName,
       e.jobTitle,
       e.reportsTo,
       e.officeCode
FROM employees e
WHERE e.officeCode IN (
    SELECT officeCode
    FROM employees
    GROUP BY officeCode
    HAVING COUNT(employeeNumber) < 5
);
"""
pd.read_sql(remote,conn)


# ## Reflection Question:
# 
# Describe how you decided on the subquery that you used in the query above? This answer can be technically in nature, describing your thought process in how the main query is utilizing the subquery to return the correct data.
# 
# ## Type your answer in markdown here!

# st, I needed to identify which offices have fewer than 5 employees. Since this requires counting employees per office, I used a GROUP BY officeCode with a HAVING COUNT(employeeNumber) < 5 condition in the subquery.
# 
# Then, the main query uses this list of office codes to filter the employees table using WHERE officeCode IN (...). This way, the subquery first finds the relevant offices, and the main query returns all employee details for only those offices.
# 
# This approach makes the query easier to read and correctly separates the aggregation logic (subquery) from the data retrieval logic (main query).

# ### Step 9: Close the Connection
# 
# Now that you are finished executing your queries and retrieving the required information you always want to make sure to close the connection to your database.

# In[56]:


# Replace None with your code
conn.close()


# ### End of Guided Section
# In this initial portion of the assessment, you produced several data queries and visualizations for a model company, mainly focused around its customer and product data. You wrote and engineered specific SQL queries to address pertinent questions and asks from the company. Along the way, you utilized many of the major concepts and keywords associated with SQL SELECT queries: FROM, WHERE, GROUP BY, HAVING, ORDER BY, JOIN, SUM, COUNT, and AVG.
# 
# ## Part 2: Exploratory Analysis with SQL
# In this open-ended exploratory section, you will analyze real-world data from the movie industry. As a data analyst, you have the freedom to investigate questions and topics that intrigue you within this dataset. The database schema and Entity-Relationship Diagram (ERD) are provided below for your reference. A general overview and instructions are also provided below.

# In[57]:


# Run this cell without changes
import zipfile

zip_file_path = 'im.db.zip'
extract_to_path = './'

with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
    zip_ref.extractall(extract_to_path)

# Connection
conn4 = sqlite3.connect('im.db')

# Schema
schema_df = pd.read_sql("""
SElECT * FROM sqlite_master                        
""", conn4)
schema_df


# ## The Data
# 
# ![movie ERD](images/movie_data_erd.jpeg)
# ### Database Content:
# 
# - Source: IMDB
# - Time Range: Movies released between 2010 and 2019
# - Note: Exclude any movies with a start_year after 2019 as this data is not current or accurate
# 
# Available Data Categories:
# - Genre
# - Runtime
# - Personnel (writers, directors, actors)
# - Movie ratings
# 
# ### Objectives:
# 
# Initial Exploration:
# - Use SQL in combination with Pandas to explore the database
# - Identify interesting trends, patterns, or relationships in the data
# 
# Business Question Formulation:
# - Develop at least one substantial business question for deeper analysis
# - Ensure the question is relevant, specific, and can be addressed with the available data
# 
# Data Cleaning Assessment:
# - Identify potential data cleaning tasks necessary for your deeper analysis
# - Note: You are not required to perform the cleaning, only to recognize and list the necessary tasks
# 
# Null Value Handling:
# - Be aware that the dataset contains null values in certain fields
# - Exclude these null values from your exploration
# - Do not attempt to input or fill in missing information
# 
# ### Deliverables:
# 
# You need to produce a short slide presentation (3-5 slides) that highlights the three key deliverables below. Utilize a data visualization to support the second deliverable.
# 
# 1. A summary of your initial data exploration findings
#     - Can be bulleted or sentence form
# 2. At least one well-formulated business question for further analysis
#     - Should stem from a relevant trend or pattern your initial exploration identified
# 3. A list of potential data cleaning tasks identified during your exploration
#     - This can and should include things like data normalization/standardization and null handling
# 
# Tips for Success:
# 
# Begin with broad exploratory queries to understand the data's scope and content. Then focus on honing in on interesting relationships between different data categories. Consider industry trends, audience preferences, or financial aspects when formulating your business question. Pay attention to data quality issues, inconsistencies, or limitations that might affect your analysis. Remember, the goal is to demonstrate your analytical thinking and ability to derive meaningful insights from complex datasets. Good luck with your exploration!
# 
# NOTE: You do not need to explore every aspect of this database. Find something that you think is interesting or relevant about the data and focus your exploration there.

# In[73]:


# Begin your code here
filter=pd.read_sql("""
SELECT start_year
FROM movie_basics
WHERE start_year BETWEEN 2010 AND 2019
  AND start_year IS NOT NULL;
""",conn4)
filter


# In[80]:


clean=pd.read_sql("""
SELECT primary_title,genres,start_year,numvotes
FROM movie_basics
    JOIN movie_ratings
      ON movie_basics.movie_id=movie_ratings.movie_id
WHERE start_year BETWEEN 2010 AND 2019
  AND start_year IS NOT NULL
  AND genres IS NOT NULL
  AND numvotes IS NOT NULL;
""",conn4)
clean


# In[85]:


rating = pd.read_sql("""
SELECT mb.genres,
       AVG(mr.numvotes) AS avg_votes,
       COUNT(*) AS total_movies
FROM movie_basics mb
JOIN movie_ratings mr
  ON mb.movie_id = mr.movie_id
WHERE mb.start_year BETWEEN 2010 AND 2019
  AND mb.start_year IS NOT NULL
  AND mb.genres IS NOT NULL
  AND mr.numvotes IS NOT NULL
GROUP BY mb.genres
ORDER BY avg_votes DESC
LIMIT 10;
""", conn4)
rating


# In[90]:


runtime=pd.read_sql("""
SELECT genres,
       AVG(runtime_minutes) AS avg_runtime
FROM movie_basics
WHERE start_year BETWEEN 2010 AND 2019
  AND runtime_minutes IS NOT NULL
GROUP BY genres
ORDER BY avg_runtime DESC;
""",conn4)
runtime


# Average Number of Votes by Genre

# In[91]:


df = pd.read_sql("""
SELECT mb.genres,
       AVG(mr.numvotes) AS avg_votes
FROM movie_basics mb
JOIN movie_ratings mr
  ON mb.movie_id = mr.movie_id
WHERE mb.start_year BETWEEN 2010 AND 2019
  AND mb.genres IS NOT NULL
  AND mr.numvotes IS NOT NULL
GROUP BY mb.genres
ORDER BY avg_votes DESC
LIMIT 10;
""", conn4)

plt.figure(figsize=(10,5))
plt.bar(df['genres'], df['avg_votes'])

plt.title("Top Genres by Average Audience Engagement (2010–2019)")
plt.xlabel("Genre")
plt.ylabel("Average Number of Votes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Key Question:
# 
# Which movie genres consistently generate the highest audience engagement, and how can production companies prioritize these genres to maximize viewer interest?
