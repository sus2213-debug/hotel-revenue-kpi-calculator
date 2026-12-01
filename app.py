"""
Hotel KPI Studio - desktop app
------------------------------
A friendly window for the Hotel Revenue KPI Calculator.

Two screens:
  1. Quick Calculator - type in rooms and revenue, see KPIs instantly
  2. Monthly Report   - open a CSV file, see summary cards and a chart

Run it:
    python app.py

DESIGN: change the colours, fonts and app name in the THEME section
below. Put your own logo (made in Canva, for example) in
assets/logo.png and it will appear in the sidebar automatically.
"""

import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from hotel_kpis import calculate_kpis, load_data, summarise


# ======================================================================
# THEME  -  this is your design area. Change anything here.
# ======================================================================
APP_NAME = "Hotel KPI Studio"
TAGLINE = "Occupancy · ADR · RevPAR"

THEME = {
    "sidebar": "#1B2A41",       # dark navy
    "sidebar_text": "#F7F3EC",
    "sidebar_active": "#2E4366",
    "background": "#F7F3EC",    # warm cream
    "card": "#FFFFFF",
    "text": "#1B2A41",
    "muted": "#7A7F87",
    "accent": "#C9A227",        # hotel gold
    "accent_text": "#1B2A41",
    "chart_bar": "#9DB4D3",
    "chart_line": "#C9A227",
}

FONT = "Segoe UI"  # good on Windows. Try "Georgia" for a classic hotel feel.
FONTS = {
    "title": (FONT, 20, "bold"),
    "heading": (FONT, 14, "bold"),
    "body": (FONT, 11),
    "small": (FONT, 9),
    "big_number": (FONT, 26, "bold"),
}
# ======================================================================


def resource_path(relative):
    """Find files both when running normally and inside the installed app."""
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative)


class KpiCard(tk.Frame):
    """A white card showing one KPI: a label, a big number and a hint."""

    def __init__(self, parent, label, hint):
        super().__init__(parent, bg=THEME["card"], padx=18, pady=14,
                         highlightbackground="#E6E0D4", highlightthickness=1)
        tk.Frame(self, bg=THEME["accent"], height=4).pack(fill="x", pady=(0, 10))
        tk.Label(self, text=label, font=FONTS["body"], bg=THEME["card"],
                 fg=THEME["muted"]).pack(anchor="w")
        self.value = tk.Label(self, text="—", font=FONTS["big_number"],
                              bg=THEME["card"], fg=THEME["text"])
        self.value.pack(anchor="w")
        tk.Label(self, text=hint, font=FONTS["small"], bg=THEME["card"],
                 fg=THEME["muted"]).pack(anchor="w")

    def set(self, text):
        self.value.config(text=text)


def make_cards(parent):
    """Create the three KPI cards side by side and return them."""
    row = tk.Frame(parent, bg=THEME["background"])
    row.pack(fill="x", pady=(10, 0))
    cards = [
        KpiCard(row, "Occupancy", "How full the hotel is"),
        KpiCard(row, "ADR", "Average rate per sold room"),
        KpiCard(row, "RevPAR", "Revenue per available room"),
    ]
    for i, card in enumerate(cards):
        card.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 12, 0))
        row.columnconfigure(i, weight=1)
    return cards


def show_kpis(cards, kpis):
    occupancy, adr, revpar = kpis
    cards[0].set(f"{occupancy:.1f}%")
    cards[1].set(f"${adr:,.2f}")
    cards[2].set(f"${revpar:,.2f}")


def accent_button(parent, text, command):
    return tk.Button(parent, text=text, command=command, font=(FONT, 11, "bold"),
                     bg=THEME["accent"], fg=THEME["accent_text"],
                     activebackground=THEME["text"], activeforeground="white",
                     relief="flat", padx=18, pady=8, cursor="hand2",
                     bd=0, highlightthickness=0)


class QuickCalculator(tk.Frame):
    """Screen 1: type numbers in, get KPIs out."""

    def __init__(self, parent):
        super().__init__(parent, bg=THEME["background"], padx=30, pady=26)
        tk.Label(self, text="Quick Calculator", font=FONTS["title"],
                 bg=THEME["background"], fg=THEME["text"]).pack(anchor="w")
        tk.Label(self, text="Enter one day (or any period) and see the results.",
                 font=FONTS["body"], bg=THEME["background"],
                 fg=THEME["muted"]).pack(anchor="w", pady=(2, 18))

        form = tk.Frame(self, bg=THEME["background"])
        form.pack(anchor="w")
        self.entries = {}
        fields = [("rooms_available", "Rooms available", "120"),
                  ("rooms_sold", "Rooms sold", "96"),
                  ("room_revenue", "Room revenue ($)", "21600")]
        for col, (key, label, example) in enumerate(fields):
            box = tk.Frame(form, bg=THEME["background"])
            box.grid(row=0, column=col, padx=(0, 16))
            tk.Label(box, text=label, font=FONTS["body"], bg=THEME["background"],
                     fg=THEME["text"]).pack(anchor="w")
            entry = tk.Entry(box, font=(FONT, 13), width=14, relief="flat",
                             highlightthickness=2, highlightbackground="#E6E0D4",
                             highlightcolor=THEME["accent"])
            entry.insert(0, example)
            entry.pack(ipady=6, pady=(4, 0))
            entry.bind("<Return>", lambda e: self.calculate())
            self.entries[key] = entry

        accent_button(self, "Calculate", self.calculate).pack(anchor="w", pady=20)
        self.cards = make_cards(self)
        self.insight = tk.Label(self, text="", font=FONTS["body"], wraplength=640,
                                justify="left", bg=THEME["background"], fg=THEME["text"])
        self.insight.pack(anchor="w", pady=(18, 0))
        self.calculate()

    def calculate(self):
        try:
            available = int(self.entries["rooms_available"].get())
            sold = int(self.entries["rooms_sold"].get())
            revenue = float(self.entries["room_revenue"].get().replace(",", ""))
        except ValueError:
            messagebox.showwarning(APP_NAME, "Please enter numbers only.")
            return
        if sold > available:
            messagebox.showwarning(APP_NAME, "Rooms sold cannot be more than rooms available.")
            return
        kpis = calculate_kpis(available, sold, revenue)
        show_kpis(self.cards, kpis)
        empty = available - sold
        self.insight.config(
            text=f"Tip: {empty} rooms were empty. Selling them at the current ADR "
                 f"would add about ${empty * kpis[1]:,.0f} in revenue.")


class MonthlyReport(tk.Frame):
    """Screen 2: open a CSV and see the month."""

    def __init__(self, parent):
        super().__init__(parent, bg=THEME["background"], padx=30, pady=26)
        top = tk.Frame(self, bg=THEME["background"])
        top.pack(fill="x")
        tk.Label(top, text="Monthly Report", font=FONTS["title"],
                 bg=THEME["background"], fg=THEME["text"]).pack(side="left")
        accent_button(top, "Open CSV file", self.open_file).pack(side="right")

        self.file_label = tk.Label(self, text="", font=FONTS["small"],
                                   bg=THEME["background"], fg=THEME["muted"])
        self.file_label.pack(anchor="w", pady=(2, 0))
        self.cards = make_cards(self)
        self.compare = tk.Label(self, text="", font=FONTS["body"], justify="left",
                                bg=THEME["background"], fg=THEME["text"])
        self.compare.pack(anchor="w", pady=(14, 6))

        self.figure = Figure(figsize=(7.5, 3.2), dpi=100, facecolor=THEME["background"])
        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        sample = resource_path(os.path.join("data", "sample_hotel_data.csv"))
        if os.path.exists(sample):
            self.load(sample)

    def open_file(self):
        path = filedialog.askopenfilename(title="Choose hotel data",
                                          filetypes=[("CSV files", "*.csv")])
        if path:
            self.load(path)

    def load(self, path):
        try:
            days = load_data(path)
        except (KeyError, ValueError, OSError):
            messagebox.showerror(APP_NAME, "This file does not have the right columns:\n"
                                 "date, rooms_available, rooms_sold, room_revenue")
            return
        if not days:
            return
        self.file_label.config(text=f"{os.path.basename(path)} · {len(days)} days")
        kpis, revenue = summarise(days)
        show_kpis(self.cards, kpis)

        weekdays = [d for d in days if d["date"].weekday() < 4]
        weekends = [d for d in days if d["date"].weekday() >= 4]
        text = f"Total room revenue: ${revenue:,.0f}"
        if weekdays and weekends:
            wd = summarise(weekdays)[0][2]
            we = summarise(weekends)[0][2]
            text += (f"\nWeekday RevPAR ${wd:,.2f}  vs  weekend RevPAR ${we:,.2f}"
                     f"  ({(we - wd) / wd * 100:+.0f}% on weekends)")
        self.compare.config(text=text)
        self.draw_chart(days)

    def draw_chart(self, days):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax2 = ax.twinx()
        labels = [d["date"].day for d in days]
        occ, revpar = [], []
        for d in days:
            o, _, r = calculate_kpis(d["rooms_available"], d["rooms_sold"], d["room_revenue"])
            occ.append(o)
            revpar.append(r)
        ax.bar(labels, occ, color=THEME["chart_bar"], label="Occupancy %")
        ax2.plot(labels, revpar, color=THEME["chart_line"], marker="o",
                 linewidth=2, label="RevPAR $")
        ax.set_ylim(0, 100)
        ax.set_ylabel("Occupancy %", color=THEME["muted"])
        ax2.set_ylabel("RevPAR $", color=THEME["muted"])
        ax.set_xlabel("Day of month", color=THEME["muted"])
        for axis in (ax, ax2):
            axis.set_facecolor(THEME["background"])
            for side in ("top",):
                axis.spines[side].set_visible(False)
            axis.tick_params(colors=THEME["muted"])
        self.figure.legend(loc="upper left", frameon=False, ncol=2)
        self.figure.tight_layout(rect=(0, 0, 1, 0.92))
        self.canvas.draw()


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("1000x680")
        self.minsize(900, 620)
        self.configure(bg=THEME["background"])
        icon = resource_path(os.path.join("assets", "icon.ico"))
        if sys.platform.startswith("win") and os.path.exists(icon):
            self.iconbitmap(icon)

        sidebar = tk.Frame(self, bg=THEME["sidebar"], width=220, padx=18, pady=24)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        logo_path = resource_path(os.path.join("assets", "logo.png"))
        if os.path.exists(logo_path):
            self.logo = tk.PhotoImage(file=logo_path)
            tk.Label(sidebar, image=self.logo, bg=THEME["sidebar"]).pack(anchor="w")
        tk.Label(sidebar, text=APP_NAME, font=FONTS["heading"], bg=THEME["sidebar"],
                 fg=THEME["sidebar_text"]).pack(anchor="w", pady=(12, 0))
        tk.Label(sidebar, text=TAGLINE, font=FONTS["small"], bg=THEME["sidebar"],
                 fg=THEME["accent"]).pack(anchor="w", pady=(0, 30))

        content = tk.Frame(self, bg=THEME["background"])
        content.pack(side="left", fill="both", expand=True)
        self.screens = {"Quick Calculator": QuickCalculator(content),
                        "Monthly Report": MonthlyReport(content)}
        self.nav = {}
        for name in self.screens:
            btn = tk.Button(sidebar, text=f"  {name}", anchor="w", font=FONTS["body"],
                            bg=THEME["sidebar"], fg=THEME["sidebar_text"], relief="flat",
                            activebackground=THEME["sidebar_active"],
                            activeforeground=THEME["sidebar_text"], cursor="hand2",
                            bd=0, highlightthickness=0,
                            command=lambda n=name: self.show(n))
            btn.pack(fill="x", pady=3, ipady=6)
            self.nav[name] = btn

        tk.Label(sidebar, text="Made by Sultanbek Seitov", font=FONTS["small"],
                 bg=THEME["sidebar"], fg=THEME["muted"]).pack(side="bottom", anchor="w")
        self.show("Quick Calculator")

    def show(self, name):
        for screen in self.screens.values():
            screen.pack_forget()
        self.screens[name].pack(fill="both", expand=True)
        for n, btn in self.nav.items():
            btn.config(bg=THEME["sidebar_active"] if n == name else THEME["sidebar"])


if __name__ == "__main__":
    App().mainloop()
