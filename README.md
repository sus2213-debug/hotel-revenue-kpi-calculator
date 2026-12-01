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

## Desktop app: Hotel KPI Studio

The project also has a desktop app with a hotel-style design.

| Quick Calculator | Monthly Report |
|---|---|
| ![Quick Calculator](docs/app-quick-calculator.png) | ![Monthly Report](docs/app-monthly-report.png) |

- **Quick Calculator:** type rooms and revenue and see Occupancy, ADR and RevPAR instantly. It also shows how much revenue the empty rooms could add.
- **Monthly Report:** open a CSV file and see the month's KPIs, weekday vs weekend RevPAR and a chart.

### Download for Windows
Go to [Releases](../../releases), download `HotelKPIStudio-Setup-x.x.x.exe`, run it and follow the steps.
Windows may show a "Windows protected your PC" message because the app is new and not signed. Click **More info**, then **Run anyway**.

### Run from source
```
pip install -r requirements.txt
python app.py
```

### Change the design
- Colours, fonts and the app name are in the **THEME** section at the top of `app.py`.
- Replace `assets/logo.png` (72×72 px) with your own logo and `assets/icon.ico` with your own app icon.

### How the installer is built
GitHub Actions (`.github/workflows/build.yml`) builds the app with **PyInstaller** and packs it into a Windows installer with **Inno Setup** each time a new Release (for example `v1.0.1`) is published.

## How to run the command-line version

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
2026-11-01,120,105,30121.55
```

## Skills used

Python · Tkinter (desktop UI) · CSV data handling · Data analysis · Data visualisation (matplotlib) · PyInstaller · GitHub Actions (CI/CD) · Revenue management KPIs · Git & GitHub

## Next ideas

- Add a forecast for next month
- Compare two months or two hotels
- Build a simple web dashboard
- Add a dark mode to the app
