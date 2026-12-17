# Electricity Data Analysis Project

## Overview
Analysis of electricity generation across selected countries from 2010 to 2024.

## Objectives
- Analyze electricity generation by source.
- Compare generation across countries.
- Study yearly electricity generation trends.
- Examine renewable and non-renewable electricity sources.

## Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn
- Excel
- Jupyter Notebook

## Dataset
- Ember electricity generation dataset.
- OWID electricity dataset.
- Energy Institute statistical review.

## Project Structure
- data/raw: Original datasets
- data/processed: Cleaned datasets
- docs: Project documentation
- reports: Analysis results and final report
- reports/figures: Generated charts
- analyze.py: Analysis script

## How to Run
Install dependencies:

pip install pandas matplotlib seaborn openpyxl

Run:

python analyze.py

## Outputs
Generated charts and summary CSV files are available in the reports folder.

## Limitations
Missing country-source combinations are preserved as missing data and are not treated as zero generation. Cross-source validation is still required.

## Author
Mahin Attar
