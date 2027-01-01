# Customer Data Exploration

## Project Overview

Customer Data Exploration is a Python-based project focused on loading, inspecting, cleaning, and understanding customer data.

The project uses Python libraries such as NumPy, Pandas, and Matplotlib to perform basic data analysis and visualization.

## Objectives

- Load customer data from a CSV file.
- Understand the structure and data types.
- Identify missing values.
- Detect duplicate customer IDs.
- Explore and visualize important patterns in the dataset.


## Environment Setup

### 1. Clone the repository

```bash
git clone https://github.com/muskan-2502/customer-data-exploration.git
cd customer-data-exploration
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Dataset Information

### Dataset: Customer Data

- **File:** `customer_data.csv`
- **Source:** Synthetically generated for this project.
- **Format:** CSV (Comma-Separated Values)
- **Records:** 10 customer records
- **Columns:** 6

### Dataset Description

The dataset contains sample customer information, including:

- Customer ID
- Age
- City
- Annual Income
- Purchase Amount
- Membership Type

The dataset intentionally includes missing values and a duplicate customer ID to practise data quality inspection and handling.

No real customer information is used.