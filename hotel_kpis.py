"""
Hotel Revenue KPI Calculator
----------------------------
Reads daily hotel data from a CSV file and calculates the three most
common hotel revenue KPIs:

    Occupancy % = rooms sold / rooms available x 100
    ADR         = room revenue / rooms sold          (Average Daily Rate)
    RevPAR      = room revenue / rooms available     (Revenue Per Available Room)

It prints a monthly summary, compares weekdays with weekends,
finds the best and weakest days, and saves a chart.

How to run:
    python hotel_kpis.py
    python hotel_kpis.py data/your_own_file.csv
"""

import csv
import sys
from datetime import datetime

import matplotlib.pyplot as plt


def load_data(file_path):
    """Read the CSV file and return a list of daily records (dictionaries)."""
    days = []
    with open(file_path, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            days.append({
                "date": datetime.strptime(row["date"], "%Y-%m-%d"),
                "rooms_available": int(row["rooms_available"]),
                "rooms_sold": int(row["rooms_sold"]),
                "room_revenue": float(row["room_revenue"]),
            })
    return days


def calculate_kpis(rooms_available, rooms_sold, room_revenue):
    """Return occupancy %, ADR and RevPAR for the given numbers."""
    occupancy = rooms_sold / rooms_available * 100 if rooms_available else 0
    adr = room_revenue / rooms_sold if rooms_sold else 0
    revpar = room_revenue / rooms_available if rooms_available else 0
    return occupancy, adr, revpar


def summarise(days):
    """Add up a group of days and return their KPIs."""
    available = sum(d["rooms_available"] for d in days)
    sold = sum(d["rooms_sold"] for d in days)
    revenue = sum(d["room_revenue"] for d in days)
    return calculate_kpis(available, sold, revenue), revenue


def print_block(title, kpis, revenue):
    occupancy, adr, revpar = kpis
    print(f"\n{title}")
    print("-" * len(title))
    print(f"Occupancy : {occupancy:6.1f} %")
    print(f"ADR       : ${adr:8.2f}")
    print(f"RevPAR    : ${revpar:8.2f}")
    print(f"Revenue   : ${revenue:,.2f}")


def make_chart(days, output_file="kpi_chart.png"):
    """Save a chart of daily occupancy and RevPAR."""
    dates = [d["date"] for d in days]
    occupancy = []
    revpar = []
    for d in days:
        occ, _, rev = calculate_kpis(d["rooms_available"], d["rooms_sold"], d["room_revenue"])
        occupancy.append(occ)
        revpar.append(rev)

    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.bar(dates, occupancy, color="#9ecae1", label="Occupancy %")
    ax1.set_ylabel("Occupancy %")
    ax1.set_ylim(0, 100)

    ax2 = ax1.twinx()
    ax2.plot(dates, revpar, color="#d94801", marker="o", label="RevPAR ($)")
    ax2.set_ylabel("RevPAR ($)")

    ax1.set_title("Daily Occupancy and RevPAR")
    fig.autofmt_xdate()
    fig.legend(loc="upper left", bbox_to_anchor=(0.08, 0.92))
    fig.tight_layout()
    fig.savefig(output_file, dpi=120)
    print(f"\nChart saved as {output_file}")


def main():
    file_path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_hotel_data.csv"
    days = load_data(file_path)
    print(f"Loaded {len(days)} days from {file_path}")

    # 1. Whole period
    kpis, revenue = summarise(days)
    print_block("Monthly summary", kpis, revenue)

    # 2. Weekdays vs weekends (Friday and Saturday nights count as weekend)
    weekdays = [d for d in days if d["date"].weekday() < 4]
    weekends = [d for d in days if d["date"].weekday() >= 4]
    print_block("Weekdays (Mon-Thu)", *summarise(weekdays))
    print_block("Weekends (Fri-Sun)", *summarise(weekends))

    # 3. Best and weakest day by RevPAR
    def day_revpar(d):
        return calculate_kpis(d["rooms_available"], d["rooms_sold"], d["room_revenue"])[2]

    best = max(days, key=day_revpar)
    worst = min(days, key=day_revpar)
    print("\nBest and weakest days (by RevPAR)")
    print("---------------------------------")
    print(f"Best    : {best['date']:%a %d %b}  RevPAR ${day_revpar(best):.2f}")
    print(f"Weakest : {worst['date']:%a %d %b}  RevPAR ${day_revpar(worst):.2f}")

    make_chart(days)


if __name__ == "__main__":
    main()
