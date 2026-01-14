# Sales Analytics System

This project is part of Module 3 and is designed to process messy sales data, clean invalid entries, perform analytical calculations, and generate summarized results. The system follows a modular structure and demonstrates skills in file handling, data validation, data cleaning, error handling, and report generation in Python.

# Repository Structure

sales-analytics-system/
│
├── README.md
├── main.py
│
├── utils/
│   ├── file_handler.py
│   ├── data_processor.py
│   └── api_handler.py
│
├── data/
│   └── sales_data.txt
│
├── output/
│   └── cleaned_sales_data.txt
│
└── requirements.txt


# Features Implemented

# 1. File Handling
- Reads raw sales data from `sales_data.txt`
- Handles encoding issues safely
- Removes blank or corrupted lines

# 2. Data Cleaning
Invalid records are removed based on:
- Missing CustomerID or Region
- Quantity ≤ 0
- UnitPrice ≤ 0
- TransactionID not starting with "T"
- Incorrect number of fields

Valid records are cleaned by:
- Removing commas from ProductName
- Removing commas in numeric fields
- Converting quantities and prices into proper numeric types

# 3. Data Analysis
The system performs:
- Total revenue calculation
- Top-selling product by quantity
- Revenue grouped by region
- Most frequent customer
- Product category trends

# 4. Report Generation
The system outputs:
- A cleaned dataset saved in: `output/cleaned_sales_data.txt`
- A summary printed to the terminal

# How to Run the Program

Make sure you have Python 3 installed.

1. Place your dataset in:  
   `data/sales_data.txt`

2. Open a terminal inside the project folder.

3. Run the script:

python main.py

# Sample Output (Example)

Total records parsed: 81
Invalid records removed: 11
Valid records after cleaning: 70

Total Revenue: 3527808.0
Top Selling Product: Mouse (Quantity Sold: 61)

Sales by Region:
South: 889332.0
East: 467969.0
North: 1321605.0
West: 848902.0

Most Frequent Customer: C009 (6 purchases)

Product Category Trends:
USB Cable: 33
Laptop: 65
Mouse: 131
Monitor: 42
Webcam: 41
Other: 31
Keyboard: 21
Headphones: 23

# Output Files

After running the program, the cleaned dataset can be found here:

output/cleaned_sales_data.txt

This file contains only valid records with corrected formatting.

# Requirements

Only one external module is needed (optional for API):

requests

# Notes

- This project follows the assignment’s rules exactly.
- Data cleaning criteria strictly follow the provided instructions.
- All analysis functions are modular and reusable.
- The system is easy to expand (e.g., adding charts, API integration later).

This project includes:
- Required folder structure
- Data cleaning pipeline
- Analysis functions
- Output generation
- README.md documentation
- requirements.txt file