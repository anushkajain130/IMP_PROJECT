# gui.py

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from ttkthemes import ThemedStyle
from calculations import calculate_total_points, calculate_analytics, toggle_subtask, update_slider_value, calculate_ps_today, calculate_ps_rem
from data_manager import initialize_task_manager, load_database
from datetime import datetime, timedelta

# Initialize global variables
root = None
tasks = []
points_label = None
scrollable_frame = None
canvas = None
alertness_label = None
problem_solving_rem_label = None
retention_stk_label = None
discipline_label = None
respect_label = None
clock_label = None


def main():
    global root, points_label, scrollable_frame, canvas, alertness_label, tasks, problem_solving_rem_label, retention_stk_label, discipline_label, respect_label, clock_label

    root = tk.Tk()
    root.title("Task Manager")
    root.geometry("1200x800")
    root.configure(bg="#f4f4f4")

    style = ThemedStyle(root)
    style.set_theme("adapta")
    style.configure("TButton", background="#007BFF", foreground="black", font=("Montserrat", 12), borderwidth=0)
    style.map("TButton", background=[("active", "#0056b3")])
    style.configure("TLabel", background="#f4f4f4", font=("Montserrat", 12))

    font_size = 12

    paned_window = ttk.Panedwindow(root, orient=tk.HORIZONTAL)
    paned_window.pack(fill="both", expand=True, padx=10, pady=10)

    main_frame = ttk.Frame(paned_window)
    paned_window.add(main_frame, weight=1)

    container = ttk.Frame(main_frame)
    container.pack(fill="both", expand=True, padx=10, pady=10, side="left")

    canvas = tk.Canvas(container, bg="#f4f4f4")
    scrollable_frame = ttk.Frame(canvas)
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    # Initialize tasks and GUI
    initialize_task_manager()

    for task_index, task in enumerate(tasks):
        task_frame = ttk.Frame(scrollable_frame)
        task_frame.pack(anchor="w", pady=5, fill="x")

        class_var = tk.StringVar(value=task['subtasks'][0]['class_name'] if task['subtasks'] else "Unspecified")
        task_label = ttk.Label(task_frame, text=f"{task['time']} - {task['task']} ({task['points']} pts)", font=("Montserrat", font_size))
        task_label.pack(side="left")

        classes = sorted(["Unspecified", "Academics_Selfstudy", "Yoga", "Break", "ExtraActi", "Sleep"])
        class_dropdown = ttk.Combobox(task_frame, textvariable=class_var, values=classes, state="readonly")
        class_dropdown.pack(side="right", padx=10)

        for subtask_index, subtask in enumerate(task["subtasks"]):
            var = tk.BooleanVar(value=subtask["completed"])

            subtask_frame = ttk.Frame(scrollable_frame)
            subtask_frame.pack(anchor="w", padx=20, fill="x")

            check_button = ttk.Checkbutton(
                subtask_frame,
                text=f"  - {subtask['subtask']} ({subtask['points']} pts)",
                variable=var,
                command=lambda ti=task_index, si=subtask_index: toggle_subtask(ti, si),
                style="Custom.TCheckbutton"
            )
            check_button.pack(side="left")

            if subtask["subtask"] == "Be attentive":
                slider_var = tk.IntVar(value=subtask["slider_val"])
                slider = ttk.Scale(
                    subtask_frame, from_=0, to=subtask['points'], orient=tk.HORIZONTAL,
                    variable=slider_var, style="Custom.Horizontal.TScale",
                    command=lambda value, ti=task_index, si=subtask_index: update_slider_value(value, ti, si)
                )
                slider.pack(side="left", padx=10)

    points_label = ttk.Label(root, text="Total Points: 0", font=("Montserrat", font_size + 2))
    points_label.pack(pady=10, side="left", padx=10)

    btn_frame = ttk.Frame(root, padding="10")
    btn_frame.pack(pady=10, side="left", padx=10)

    ttk.Button(btn_frame, text="Load Database", command=load_database).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="Calculate Analytics", command=calculate_analytics).pack(side="left", padx=5)

    analytics_frame = ttk.Frame(paned_window)
    paned_window.add(analytics_frame, weight=0)

    clock_label = ttk.Label(analytics_frame, font=("Montserrat", font_size + 18))
    clock_label.pack(side="top", anchor="ne", padx=10, pady=10)

    alertness_label = ttk.Label(analytics_frame, text="Problem_solving_hrs_rem: 0.00", font=("Montserrat", font_size))
    alertness_label.pack(side="top", anchor="ne", padx=10, pady=10)

    problem_solving_rem_label = ttk.Label(analytics_frame, text="PS hrs rem: 0.00", font=("Montserrat", font_size))
    problem_solving_rem_label.pack(side="top", anchor="ne", padx=10, pady=10)

    retention_stk_label = ttk.Label(analytics_frame, text="Retention Stk: 0", font=("Montserrat", font_size))
    retention_stk_label.pack(side="top", anchor="ne", padx=10, pady=10)

    discipline_label = ttk.Label(analytics_frame, text="Discipline: 0.00", font=("Montserrat", font_size))
    discipline_label.pack(side="top", anchor="ne", padx=10, pady=10)

    respect_label = ttk.Label(analytics_frame, text="Respect: 0.00", font=("Montserrat", font_size))
    respect_label.pack(side="top", anchor="ne", padx=10, pady=10)

    def update_clock():
        now = datetime.now()
        time_left = datetime.combine(now.date() + timedelta(days=1), datetime.min.time()) - now
        minutes = time_left.seconds // 60
        seconds = time_left.seconds % 60
        clock_label.config(text=f"{minutes:02}:{seconds:02}")
        root.after(1000, update_clock)

    update_clock()
    calculate_total_points()
    calculate_analytics()

    root.mainloop()

if __name__ == "__main__":
    main()
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from ttkthemes import ThemedStyle
from datetime import datetime, timedelta
import pandas as pd
TASK_CLASSES = {
    "Unspecified": "#C0C0C0",          # Neutral Gray
    "Yoga and Wellness": "#E63946",    # Deep Pink-Red
    "Break": "#B0BEC5",                # Blue-Gray
    "Academics_Selfstudy": "#F4A261",  # Warm Orange
    "Academic_Classes": "#E76F51",     # Deep Orange-Red
    "Book Reading": "#9A6AFF",         # Vibrant Purple
    "Side_Business": "#FFC300",        # Bold Gold-Yellow
    "Sleep": "#4A90E2",                # Soothing Blue
    "ExtraActi": "#2E8B57",            # Rich Green
from FL_V5 import gui
def main():
    global tasks, database_hrmaster
    gui.main(tasks, calculate_total_points, calculate_analytics, toggle_subtask, update_slider_value, save_task_status, load_database, calculate_percentile)
