"""
ISM2411 Lab 13 — First DataFrame — Retail Sales Explorer
Name: Khushi Desai

Self-Assessment Reflections:
1. Without looking at your code, can you explain what a boolean filter does in plain English?
   A boolean filter evaluates a condition for every row, yielding True or False values. 
   Pandas then keeps only the rows where the condition evaluates to True, filtering out the rest.

2. What is the difference between df["revenue"] and df[["revenue"]]? When does the distinction matter?
   df["revenue"] returns a pandas Series (a 1D labeled array), while df[["revenue"]] returns a 
   pandas DataFrame (a 2D table with a single column). This distinction matters when passing data to 
   functions or exporting structures that expect a specific data type or multi-column layout.

3. If a colleague who only knows Excel asked you to explain why you would choose pandas for this task, 
   what is the single most compelling reason you would give?
   Pandas handles large datasets programmatically and instantly with full reproducibility, avoiding 
   the manual clicking and human error risks associated with large spreadsheets.
"""

import pandas as pd

# EXERCISE 1: Load it
df = pd.read_csv('data/retail_sales.csv')
print("--- Exercise 1 Output ---")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# EXERCISE 2: Filter by region
south = df[df['region'] == 'South']
print("\n--- Exercise 2 Output ---")
print(len(south))
print(south.head())

# EXERCISE 3: Top 5 by revenue
print("\n--- Exercise 3 Output ---")
print(df.sort_values('revenue', ascending=False).head(5))

# EXERCISE 4: Two-condition filter
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print("\n--- Exercise 4 Output ---")
print(len(big_south))
print(big_south.head(5))

# EXERCISE 5: A new column
df['per_unit'] = df['revenue'] / df['quantity']
print("\n--- Exercise 5 Output ---")
print(df.head())
print("Mean per-unit price:", df['per_unit'].mean())

# EXERCISE 6: Unique values
print("\n--- Exercise 6 Output ---")
print(df['region'].unique())
print(df['region'].value_counts())

# EXERCISE 7: Select columns
subset_df = df[['region', 'product', 'revenue']]
print("\n--- Exercise 7 Output ---")
print(subset_df.shape)

# EXERCISE 8: Save
df.to_csv('data/explored.csv', index=False)
print("\n--- Exercise 8 Output ---")
print("Successfully saved explored.csv to data/ folder.")