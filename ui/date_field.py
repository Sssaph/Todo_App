from tkcalendar import DateEntry
import tkinter as tk
from tkinter import ttk
from datetime import datetime


def create_date_fields(parent):

    frame = tk.Frame(parent)

    date_entry = DateEntry(
        frame,
        date_pattern="yyyy-mm-dd",
        width=15
    )
    date_entry.pack(side=tk.LEFT, padx=5)

    hour_entry = ttk.Entry(frame, width=5)
    hour_entry.insert(0, "14:30")
    hour_entry.pack(side=tk.LEFT, padx=5)

    return frame, date_entry, hour_entry
