# Electric Vehicle Market Performance & Insights

Individual project for **Data Analytics with Tableau** (SmartBridge / SkillWallet).
Author: Arya Satish Kulkarni

## Problem
Emily Johnson, a Market Strategy Director, needs to see which EV categories and manufacturers drive sales, how battery types compare, and how customers rate each category. The raw data has 37 columns and is hard to read without a dashboard.

## What was built
- 9 Tableau worksheets: 3 KPI cards (total sales, average price, average driving range) and 6 charts (sales by manufacturer, sales trend by model year, sales share by category, average rating by category, price vs driving range, sales by battery type)
- 1 interactive dashboard with filters for Model Year, Category and Battery Type
- 1 Tableau story with 8 story points ("Key Insights of the Electric Vehicle Market")
- A website that embeds the dashboard and the story

## Links
- Tableau Public dashboard and story: https://public.tableau.com/app/profile/arya.kulkarni6995/vizzes
- Demo video (Google Drive): https://drive.google.com/file/d/1lTg8r1s15BmvOHlaTEnn4T_v5HfqxWp_/view?usp=drivesdk

## Dataset
EV market dataset: `ev_market_train.csv` (200,000 rows, 37 columns) and `ev_market_test.csv` (100,000 rows). The files are too large for the GitHub web uploader, so they are not included here. Dataset link: _paste link here_

**Note:** the Tableau workbook was built on 47,359 records, so totals (for example about 370 million units of sales) are lower than the full file.

## Key findings (from the dashboard)
- Total sales: about 370 million units; average price about USD 65,023; average driving range about 324.9 km
- MomentumMobility has the highest sales among the manufacturers shown, followed by SurgeMotors and SurgeDynamics
- Sales stay in a narrow band (about 39 to 43 million units) across model years 2018 to 2026
- Customer ratings are about 4 out of 5 for every category
- NMC is the largest battery type by sales, followed by LFP and NCA

## Folder structure
1. Ideation Phase
2. Requirement Analysis
3. Project Design Phase
4. Project Planning Phase
5. Project Development Phase (build guide, cleaning script, screenshots)
6. Performance Testing
7. Project Documentation (project report)
8. Project Demonstration (demo script and checklist)

## Tools
Tableau Desktop, Tableau Public, Excel/CSV, Python (pandas) for data checks.
