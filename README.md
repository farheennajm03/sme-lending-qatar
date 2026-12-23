# SME Lending in Qatar, 2023-2025

A small project built on Qatar Development Bank's report *"A Report on SME Lending Status in Qatar 2024-2025"*. I turned the report's charts into a Power BI dashboard, loaded the same data into a SQLite database, and wrote SQL queries to check the numbers and answer a few extra questions.

![Dashboard](dashboard.png)
![Recommendations](recommendation.png)

## The main finding

Approved SME loans grew from QAR 12.0bn to QAR 16.7bn in 2025. But micro businesses were 53% of borrowers and got only 5% of the approved money, and their approved amount fell from QAR 0.9bn to 0.7bn while small and medium businesses grew.

## What's in this repo

| File | What it is |
|---|---|
| `QDB Report file.pbix` | The Power BI dashboard (2 pages: dashboard and recommendations) |
| `QDB_SME_Lending_Data.xlsx` | The numbers I read from the report's charts, one tab per chart |
| `load_data.py` | Python script that builds the SQLite database from the Excel file |
| `sme_lending.db` | The SQLite database (11 tables) |
| `queries.sql` | 5 SQL queries (see below) |

## How I built it

1. Read the numbers off the report's charts and typed them into Excel, one tab per chart.
2. Loaded the Excel file into Power BI, built a small model (a year table and a size table to filter everything with one slicer), and wrote the measures in DAX.
3. Wrote `load_data.py` to load the same data into SQLite, with checks (for example a percentage can't be over 100).
4. Wrote SQL queries to check the dashboard and to answer questions it doesn't cover.

## The SQL queries

| Query | Question |
|---|---|
| Q1 | How much did approved SME loans grow each year? (27.7% in 2024, 39.2% in 2025) |
| Q2 | Which company sizes grew the most in 2025? |
| Q3 | How big is the gap between micro's share of borrowers and its share of money? (64 points in 2023, 48 in 2025) |
| Q4 | How much of SME lending do the top 3 banks hold? (56.2%) |
| Q5 | How did the reasons for borrowing change from 2023 to 2025? |

Q1 and Q3 give the same numbers as the dashboard, which is how I checked it.

## Things to know about the data

- All numbers come from the report's charts, so they are rounded.
- I worked out the 39.2% growth from the chart values. The report says 38%, probably because it used unrounded numbers.
- The same goes for the growth by company size. The report says micro fell 17%, but the rounded chart values give about 22%.
- The report doesn't label "Importing Goods" in 2025. I put 0, because the other categories already add up to 100%.
- Borrower share counts companies with active loans. Money share counts newly approved loans. They are different measures, so the gap between them is a rough guide and not an exact figure.
- The number of SMEs with active loans fell 15% in 2025. The report says this is mostly because banks cleaned out inactive accounts, so I didn't treat it as a drop in demand.
- The dashboard reads from the Excel file, not from the SQLite database. The database is there for checking and extra analysis.

## What I'd do next

- Compare loan applications received with approvals by company size. The report only shows approved loans, so I can't tell why micro approvals fell.
- QDB has published these reports since 2017, so I'd add the earlier years to see if the micro gap keeps closing.
- Connect Power BI to the database, so the dashboard and the SQL use the same source.

## How to run it

```
pip install pandas openpyxl
python load_data.py
```

This creates `sme_lending.db`. Open it in DB Browser for SQLite and run `queries.sql`.

## Source

Qatar Development Bank, *A Report on SME Lending Status in Qatar 2024-2025*.
