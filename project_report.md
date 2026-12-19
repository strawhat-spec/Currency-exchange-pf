# Project Report: Currency Exchange Management System

## 1. Title Page

* **Project Title:** Currency Exchange Management System (Project 12)

* **Course:** Programming Fundamentals (BS FinTech)

* **Group Number:** 12

* **Member 1:** Muhammad Taimoor | 2503653

* **Member 2:** Muhammad Siddique | 2503095

## 2. Problem Statement

A money changer needs a simple menu-driven tool to view exchange rates, convert between PKR and foreign currencies (USD and EUR), update rates, store transaction logs, calculate summary statistics, and export charts and reports. This program solves that problem using a text-based menu in Python.

## 3. Design

* **Menu Flow:** Loop runs until option `7` (Exit) is selected:

  1. Show rates

  2. Convert PKR to USD/EUR

  3. Convert USD/EUR to PKR

  4. Update USD or EUR rate

  5. Show NumPy stats and save report

  6. Make charts

  7. Exit

* **Modules:**

  * `main.py`: Displays menu, collects user input, calls `config.py` functions.

  * `config.py`: brain file or formula sheet

* **Data Files:**

  * `rates.csv` (`currency,rate`)

  * `conversions.csv` (`id,type,currency,rate,foreign_amount,gross_pkr,net_pkr`)

  * `report.txt` (text summary)

## 4. Implementation Summary

* **Functions & Modules:** Split across `main.py` and `config.py` (`get_rates`, `save_rates`, `load_rates`, `pkr_to_foreign`, `foreign_to_pkr`, `make_sample_records`, `save_records`, `load_records`, `numpy_stats`, `make_report`, `make_charts`).

* **Data Structures:** Dictionaries for rates and records; lists for storing multiple records and chart series.

* **Strings:** `clean_code()` uses `.strip().upper()` for input normalization.

* **File Handling:** CSV read/write with `csv.writer` and `csv.DictReader`; plain text report in `report.txt`.

* **NumPy:** `numpy_stats()` computes sum, mean, max, and min on `net_pkr`.

* **Matplotlib:** `make_charts()` saves `bar_chart.png` and `line_chart.png`.

## 5. Testing (Sample Test Cases)

| \# | Test Description | Input | Expected Result | Testing Pass/Fail | Pass ? | 
| ----- | ----- | ----- | ----- | ----- | ----- | 
| 1 | Show initial rates | `1` | USD 282.0, EUR 300.0, PKR 1.0 | Passed | Yes | 
| 2 | PKR to USD conversion | `2`, `USD`, `28200` | \~100.0 USD saved to CSV | Passed | Yes | 
| 3 | EUR to PKR conversion | `3`, `EUR`, `50` | 15000.0 PKR saved to CSV | Passed | Yes | 
| 4 | Update EUR rate | `4`, `EUR`, `305` | `rates.csv` updated | Passed | Yes | 
| 5 | NumPy stats & report | `5` | Totals printed & `report.txt` created | Passed | Yes | 
| 6 | Generate charts | `6` | `bar_chart.png` & `line_chart.png` saved | Passed | Yes | 
| 7 | Invalid menu option | `99` | "Invalid choice." | Passed | Yes | 
| 8 | Invalid currency | `2`, `GBP` | "Wrong currency! Only USD or EUR." | Passed | Yes | 
| 9 | Protected PKR update | `4`, `PKR` | "PKR rate cannot be changed." | Passed | Yes | 
| 10 | Exit program | `7` | Loop stops cleanly | Passed | Yes | 

## 6. Results & Chart Interpretation

* **`bar_chart.png`:** Compares total `net_pkr` across USD and EUR transactions so the user can quickly see which currency has higher volume.

* **`line_chart.png`:** Shows the record-by-record `net_pkr` trend across the 32+ generated and user-added conversions.

## Contribution Statement & Declaration

* **Member 1:** 70

* **Member 2:** 30

* **Declaration:** We understand the code and can explain and modify it during the viva.