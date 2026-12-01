# Learning Notes: how the code works

Read this so you can explain the project in your own words in an interview.

## 1. `load_data()` reads the file
`csv.DictReader` reads each row of the CSV as a dictionary, like `{"date": "2026-11-01", "rooms_sold": "103", ...}`. Everything comes in as text, so the code changes it to the right type: `int()` for whole numbers, `float()` for money and `datetime.strptime()` for dates.

## 2. `calculate_kpis()` does the maths
This is the heart of the project. It takes three numbers and returns Occupancy, ADR and RevPAR. The `if rooms_sold else 0` part stops the program crashing when a value is zero, because you cannot divide by zero.

## 3. `summarise()` adds up many days
It uses `sum()` to total rooms and revenue for a group of days, then calls `calculate_kpis()` on the totals. Important point: monthly ADR is total revenue ÷ total rooms sold. It is **not** the average of 30 daily ADRs. Hotels calculate it this way too.

## 4. Weekdays vs weekends
`d["date"].weekday()` gives 0 for Monday up to 6 for Sunday. Anything `< 4` is Mon–Thu. Anything `>= 4` is Fri–Sun. This uses a "list comprehension", a short way to filter a list.

## 5. Best and weakest day
`max(days, key=day_revpar)` finds the day with the highest RevPAR. `min()` finds the lowest.

## 6. `make_chart()` draws the picture
It uses matplotlib. Bars show occupancy (left axis). The line shows RevPAR (right axis). `twinx()` creates the second axis.

## Practice tasks (do these yourself, then push to GitHub)
1. Change the hotel size from 120 to 200 rooms in the CSV and run it again.
2. Add a fourth KPI: **total rooms sold** for the month.
3. Print the day with the highest **ADR**.
4. Add a `room_type` or `market_segment` column and compare them.

Each task you finish is a new commit. That shows steady progress on your GitHub profile.
