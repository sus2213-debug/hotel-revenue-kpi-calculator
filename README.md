# Hotel Revenue KPI Calculator

A beginner Python project that turns daily hotel data into the key revenue management numbers: **Occupancy, ADR and RevPAR**.

I worked for 5+ years in front office, reservations and guest relations at international hotels. I built this project to practise Python and data analysis on numbers I know from real hotel work.

![Daily Occupancy and RevPAR](kpi_chart.png)

## What it does

- Reads daily hotel data from a CSV file
- Calculates Occupancy %, ADR and RevPAR for the month
- Compares weekdays (Mon–Thu) with weekends (Fri–Sun)
- Finds the best and weakest day by RevPAR
- Saves a chart of daily Occupancy and RevPAR

## The KPIs

| KPI | Formula | What it tells you |
|---|---|---|
| Occupancy % | rooms sold ÷ rooms available × 100 | How full the hotel is |
| ADR | room revenue ÷ rooms sold | Average price paid per sold room |
| RevPAR | room revenue ÷ rooms available | Revenue earned per room, sold or empty |

## Example output

```
Monthly summary
---------------
Occupancy :   76.1 %
ADR       : $  232.03
RevPAR    : $  176.60

Weekdays (Mon-Thu)       Weekends (Fri-Sun)
Occupancy :  68.1 %      Occupancy :  86.6 %
RevPAR    : $138.46      RevPAR    : $226.47
```

**Insight:** weekend RevPAR is about 64% higher than weekdays. A hotel like this could focus on weekday demand, for example corporate rates or midweek packages.

## How to run it

1. Install Python 3 from [python.org](https://www.python.org/downloads/)
2. Download this project and open a terminal in the folder
3. Install the chart library:
   ```
   pip install -r requirements.txt
   ```
4. Run:
   ```
   python hotel_kpis.py
   ```
5. To use your own data, make a CSV with the same columns and run:
   ```
   python hotel_kpis.py data/your_file.csv
   ```

## Data format

`data/sample_hotel_data.csv` (sample data, not from a real hotel):

```
date,rooms_available,rooms_sold,room_revenue
2026-11-01,120,103,25945.40
```

## Skills used

Python · CSV data handling · Data analysis · Data visualisation (matplotlib) · Revenue management KPIs · Git & GitHub

## Next ideas

- Add a forecast for next month
- Compare two months or two hotels
- Build a simple web dashboard
