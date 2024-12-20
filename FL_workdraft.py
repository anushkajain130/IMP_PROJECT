#!/usr/bin/env python3

#chnages prior to adding PS HRs remianing label; working slider and active level;
from ttkthemes import ThemedStyle
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkcalendar import DateEntry
import os
import sys
from tkinter import simpledialog, messagebox
from datetime import datetime, timedelta
from datetime import datetime
FALLBACK_FOLDER = "/home/abhi/Documents/FeynList/"
CSV_FILE_NAME_HRMASTER = "FL_hrmaster.csv"
CSV_FILE_NAME_TASKS_DAILY = "FL_tasks_daily.csv"
CSV_FILE_NAME_TASK_MASTER = "FL_task_master.csv"
CSV_FILE_NAME_ANALYTICS_MASTER = "FL_analytics_master.csv"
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
    "Social": "#FF69B4"                # Vibrant Pink
}
def initialize_database():
    global database_hrmaster, database_tasks_daily, database_task_master, database_analytics_master
    # Determine the default file path
    default_path_hrmaster = os.path.join(os.getcwd(), CSV_FILE_NAME_HRMASTER)
    fallback_path_hrmaster = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_HRMASTER)
    
    default_path_tasks_daily = os.path.join(os.getcwd(), CSV_FILE_NAME_TASKS_DAILY)
    fallback_path_tasks_daily = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASKS_DAILY)
    
    default_path_task_master = os.path.join(os.getcwd(), CSV_FILE_NAME_TASK_MASTER)
    fallback_path_task_master = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASK_MASTER)

    default_path_analytics_master = os.path.join(os.getcwd(), CSV_FILE_NAME_ANALYTICS_MASTER)
    fallback_path_analytics_master = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_ANALYTICS_MASTER)

    while True:
        if os.path.exists(default_path_hrmaster):
            # Load existing CSV from the current working directory
            database_hrmaster = pd.read_csv(default_path_hrmaster, index_col=0)
            print(f"Database {CSV_FILE_NAME_HRMASTER} loaded from {default_path_hrmaster}!")
            break
        elif os.path.exists(fallback_path_hrmaster):
            # Load existing CSV from the fallback directory
            database_hrmaster = pd.read_csv(fallback_path_hrmaster, index_col=0)
            print(f"Database {CSV_FILE_NAME_HRMASTER} loaded from {fallback_path_hrmaster}!")
            break
        else:
            # Show prompt if the file is not found
            response = messagebox.askyesno(
                "Database Not Found",
                f"Couldn't locate the '{CSV_FILE_NAME_HRMASTER}'. Would you like to create a new database? Select 'No' to retry."
            )
            if response:  # Yes: Create a new database
                confirmation = simpledialog.askstring(
                    "Confirm Data Loss",
                    "Type 'CONFIRM' to proceed. Creating a new database will result in data loss.",
                )
                if confirmation == "CONFIRM":
                    create_new_FL_hrmaster(default_path_hrmaster, fallback_path_hrmaster)
                    break
                else:
                    messagebox.showinfo("Action Cancelled", "No changes were made.")
            else:
                # Retry to recheck for the database
                continue
    while True:
        if os.path.exists(default_path_tasks_daily):
            # Load existing CSV from the current working directory
            database_tasks_daily = pd.read_csv(default_path_tasks_daily, converters={'Completed': lambda x: x == 'True'})
            print(f"Database {CSV_FILE_NAME_TASKS_DAILY} loaded from {default_path_tasks_daily}!")
            break
        elif os.path.exists(fallback_path_tasks_daily):
            # Load existing CSV from the fallback directory
            database_tasks_daily = pd.read_csv(fallback_path_tasks_daily, converters={'Completed': lambda x: x == 'True'})
            print(f"Database {CSV_FILE_NAME_TASKS_DAILY} loaded from {fallback_path_tasks_daily}!")
            break
        else:
            # Show prompt if the file is not found
            response = messagebox.askyesno(
                "Database Not Found",
                f"Couldn't locate the '{CSV_FILE_NAME_TASKS_DAILY}'. Would you like to create a new database? Select 'No' to retry."
            )
            if response:  # Yes: Create a new database
                confirmation = simpledialog.askstring(
                    "Confirm Data Loss",
                    "Type 'CONFIRM' to proceed. Creating a new database will result in data loss.",
                )
                if confirmation == "CONFIRM":
                    create_new_FL_tasks_daily(default_path_tasks_daily, fallback_path_tasks_daily)
                    break
                else:
                    messagebox.showinfo("Action Cancelled", "No changes were made.")
            else:
                # Retry to recheck for the database
                continue
    while True:
        if os.path.exists(default_path_task_master):
            # Load existing CSV from the current working directory
            database_task_master = pd.read_csv(default_path_task_master)
            print(f"Database {CSV_FILE_NAME_TASK_MASTER} loaded from {default_path_task_master}!")
            break
        elif os.path.exists(fallback_path_task_master):
            # Load existing CSV from the fallback directory
            database_task_master = pd.read_csv(fallback_path_task_master)
            print(f"Database {CSV_FILE_NAME_TASK_MASTER} loaded from {fallback_path_task_master}!")
            break
        else:
            # Show prompt if the file is not found
            response = messagebox.askyesno(
                "Database Not Found",
                f"Couldn't locate the '{CSV_FILE_NAME_TASK_MASTER}'. Would you like to create a new database? Select 'No' to retry."
            )
            if response:  # Yes: Create a new database
                confirmation = simpledialog.askstring(
                    "Confirm Data Loss",
                    "Type 'CONFIRM' to proceed. Creating a new database will result in data loss.",
                )
                if confirmation == "CONFIRM":
                    create_new_FL_task_master(default_path_task_master, fallback_path_task_master)
                    break
                else:
                    messagebox.showinfo("Action Cancelled", "No changes were made.")
            else:
                # Retry to recheck for the database
                continue
    while True:
        if os.path.exists(default_path_analytics_master):
            # Load existing CSV from the current working directory
            database_analytics_master = pd.read_csv(default_path_analytics_master)
            print(f"Database {CSV_FILE_NAME_ANALYTICS_MASTER} loaded from {default_path_analytics_master}!")
            break
        elif os.path.exists(fallback_path_analytics_master):
            # Load existing CSV from the fallback directory
            database_analytics_master = pd.read_csv(fallback_path_analytics_master)
            print(f"Database {CSV_FILE_NAME_ANALYTICS_MASTER} loaded from {fallback_path_analytics_master}!")
            break
        else:
            # Show prompt if the file is not found
            response = messagebox.askyesno(
                "Database Not Found",
                f"Couldn't locate the '{CSV_FILE_NAME_ANALYTICS_MASTER}'. Would you like to create a new database? Select 'No' to retry."
            )
            if response:  # Yes: Create a new database
                confirmation = simpledialog.askstring(
                    "Confirm Data Loss",
                    "Type 'CONFIRM' to proceed. Creating a new database will result in data loss.",
                )
                if confirmation == "CONFIRM":
                    create_new_FL_analytics_master(default_path_analytics_master, fallback_path_analytics_master)
                    break
                else:
                    messagebox.showinfo("Action Cancelled", "No changes were made.")
            else:
                # Retry to recheck for the database
                continue
        
def create_new_FL_hrmaster(default_path, fallback_path):
    # Create a DataFrame with columns for all dates in the year
    today = datetime.now()
    start_of_year = datetime(today.year, 1, 1)
    end_of_year = datetime(today.year, 12, 31)
    all_dates = [(start_of_year + timedelta(days=i)).strftime('%Y-%m-%d')
                 for i in range((end_of_year - start_of_year).days + 1)]
    
    # Create a blank DataFrame
    database = pd.DataFrame(index=range(24), columns=all_dates).fillna(0)

    # Try saving to the default location
    try:
        database.to_csv(default_path)
        messagebox.showinfo("Success", f"New database created at {default_path}!")
    except Exception as e:
        # Fallback to the specified directory
        os.makedirs(FALLBACK_FOLDER, exist_ok=True)
        fallback_path = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_HRMASTER)
        database.to_csv(fallback_path)
        messagebox.showinfo("Success", f"New database created at {fallback_path}!")

def create_new_FL_tasks_daily(default_path, fallback_path):
    # Create a DataFrame with columns for all dates in the year
    database = pd.DataFrame(columns=['Date','Task','StartTime', 'Endtime', 'Subtask', 'Points', 'Completed', 'Class', 'SliderVal', 'SubClass', 'SubClass2'])

    # Try saving to the default location
    try:
        database.to_csv(default_path, index=False)
        messagebox.showinfo("Success", f"New database created at {default_path}!")
    except Exception as e:
        # Fallback to the specified directory
        os.makedirs(FALLBACK_FOLDER, exist_ok=True)
        fallback_path = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASKS_DAILY)
        database.to_csv(fallback_path, index=False)
        messagebox.showinfo("Success", f"New database created at {fallback_path}!")

def create_new_FL_task_master(default_path, fallback_path):
    # Create a DataFrame with columns for all dates in the year
    database = pd.DataFrame(columns=['Date','Task','StartTime', 'Endtime', 'Subtask', 'Points', 'Completed', 'Class', 'SliderVal', 'SubClass', 'SubClass2'])

    # Try saving to the default location
    try:
        database.to_csv(default_path, index=False)
        messagebox.showinfo("Success", f"New database created at {default_path}!")
    except Exception as e:
        # Fallback to the specified directory
        os.makedirs(FALLBACK_FOLDER, exist_ok=True)
        fallback_path = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASK_MASTER)
        database.to_csv(fallback_path, index=False)
        messagebox.showinfo("Success", f"New database created at {fallback_path}!")

def create_new_FL_analytics_master(default_path, fallback_path):
    # Create a DataFrame with columns for all dates in the year
    database = pd.DataFrame(columns=['Date','Alertness','PS_Active', 'Happiness', 'Discipline', 'Respect', 'Respect_ile', 'Reten_Streak', 'F_ile_day'])

    # Try saving to the default location
    try:
        database.to_csv(default_path, index=False)
        messagebox.showinfo("Success", f"New database created at {default_path}!")
    except Exception as e:
        # Fallback to the specified directory
        os.makedirs(FALLBACK_FOLDER, exist_ok=True)
        fallback_path = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_ANALYTICS_MASTER)
        database.to_csv(fallback_path, index=False)
        messagebox.showinfo("Success", f"New database created at {fallback_path}!")

print(f"Python executable: {sys.executable}")
initialize_database()

def load_task_status():
    try:
        with open("task_status.txt", "r") as f:
            last_saved_date = ""
            for line in f:
                line = line.strip()
                if line.startswith("LAST_SAVED_DATE"):
                    last_saved_date = line.split("|")[1]
                    print(f"Last saved date: {last_saved_date}")
                elif "|" in line:
                    try:
                        subtask_name, completed = line.split("|")
                        completed = completed == "True"
                        for task in tasks:
                            for subtask in task["subtasks"]:
                                if subtask["subtask"] == subtask_name.strip():
                                    subtask["completed"] = completed
                    except ValueError:
                        print(f"Skipping invalid line: {line}")
            print(f"Task status loaded from file!")
            return last_saved_date
    except FileNotFoundError:
        print("No task status file found, initializing a new one.")
        return ""
def reset_task_file():
    """Reset the task status file at midnight or when the date changes."""
    global database_tasks_daily, database_task_master
    current_date = datetime.now().strftime('%Y-%m-%d')
    last_saved_date = load_task_status()  # Load last saved date from the file

    if last_saved_date != current_date:
        # Read tasks from FL_tasks_daily.csv
        try:
            daily_tasks = database_tasks_daily.copy()
        except Exception as e:
            print(f"Error reading FL_tasks_daily.csv: {e}")
            daily_tasks = pd.DataFrame(columns=['Date','Task','StartTime', 'Endtime', 'Subtask', 'Points', 'Completed', 'Class', 'SliderVal', 'SubClass', 'SubClass2'])

        # Add the current date to the daily tasks data
        daily_tasks['Date'] = current_date
        
        # Filter out existing tasks for the current date
        new_tasks = daily_tasks[~daily_tasks[['Date', 'Task', 'Subtask']].apply(tuple, axis=1).isin(database_task_master[['Date', 'Task', 'Subtask']].apply(tuple, axis=1))]
        
        # Append only new tasks to task master
        database_task_master = pd.concat([database_task_master, new_tasks], ignore_index=True)
        
        # Save the updated task master data
        database_task_master.to_csv("FL_task_master.csv", index=False)
        print("Task master database updated!")

        # Reset the task list and file
        with open("task_status.txt", "w") as f:
            # Save the current date as the last saved date
            f.write(f"LAST_SAVED_DATE|{current_date}\n")
        
        print(f"Task file reset for the new day: {current_date}")
        
        # Reset task completion status in database_tasks_daily
        for index, row in database_tasks_daily.iterrows():
            database_tasks_daily.at[index, "Completed"] = False
        database_tasks_daily.to_csv("FL_tasks_daily.csv", index=False)
        
        messagebox.showinfo("Task Uploaded", "Tasks for the last date were uploaded to the master list.")
        
        if messagebox.askyesno("Reset Tasks", "Would you like to reset the task completion status for today?"):
            for index, row in database_tasks_daily.iterrows():
                database_tasks_daily.at[index, "Completed"] = False
            database_tasks_daily.to_csv("FL_tasks_daily.csv", index=False)
            print("Task completion status reset.")
        else:
            print("Task completion status not reset.")
    else:
        print("No new day detected, tasks not uploaded to master list.")

def save_task_status():
    global database_tasks_daily
    current_date = datetime.now().strftime('%Y-%m-%d')
    
    # Iterate over tasks and subtasks to update `database_tasks_daily`
    for task in tasks:
        for subtask in task["subtasks"]:
            for index, row in database_tasks_daily.iterrows():
                if row["Task"] == task["task"] and row["Subtask"] == subtask["subtask"]:
                    # Update Completed Status
                    database_tasks_daily.at[index, "Completed"] = subtask["completed"]
                    
                    # Update Class if class_var exists
                    if 'class_var' in subtask:
                        database_tasks_daily.at[index, "Class"] = subtask["class_var"].get()
                    
                    # Update SliderVal if slider_var exists
                    if 'slider_var' in subtask:
                        database_tasks_daily.at[index, "SliderVal"] = subtask["slider_var"].get()
                    
                    # Update PS_var for "Academics_Selfstudy"
                    if task.get("ps_var") and task.get('class_name') == "Academics_Selfstudy":
                        database_tasks_daily.at[index, "PS_var"] = task["ps_var"].get()
    
    # Save to CSV
    database_tasks_daily.to_csv("FL_tasks_daily.csv", index=False)
    print(f"Task status saved to {CSV_FILE_NAME_TASKS_DAILY}")
    calculate_discipline()


def update_task_master():
    global database_tasks_daily, database_task_master
    current_date = datetime.now().strftime('%Y-%m-%d')
    database_tasks_daily['Date'] = current_date
    new_tasks = database_tasks_daily[~database_tasks_daily[['Date', 'Task', 'Subtask']].apply(tuple, axis=1).isin(database_task_master[['Date', 'Task', 'Subtask']].apply(tuple, axis=1))]
    database_task_master = pd.concat([database_task_master, new_tasks], ignore_index=True)
    database_task_master.to_csv("FL_task_master.csv", index=False)
    print("Task master database updated!")
def initialize_task_manager():
    global tasks
    load_task_status()
    reset_task_file()  # Reset task file if it's a new day

    tasks = []
    if 'database_tasks_daily' in globals() and not database_tasks_daily.empty:
        for index, row in database_tasks_daily.iterrows():
            task_name = row['Task']
            subtask_name = row['Subtask']
            points = row['Points']
            completed = row['Completed']
            slider_val = row['SliderVal'] if 'SliderVal' in row else points
            class_name = row.get('Class', '')
            ps_value = row.get('PS_var', 0)  # Get stored `PS_var` value

            task_exists = False
            for task in tasks:
                if task['task'] == task_name:
                    task['subtasks'].append({
                        'subtask': subtask_name,
                        'points': points,
                        'completed': completed,
                        'slider_val': slider_val,
                        'class_name': class_name
                    })
                    task_exists = True
                    break

            if not task_exists:
                task = {
                    'time': f"{row['StartTime']} - {row['Endtime']}",
                    'task': task_name,
                    'points': 0,
                    'subtasks': [{
                        'subtask': subtask_name,
                        'points': points,
                        'completed': completed,
                        'slider_val': slider_val,
                        'class_name': class_name
                    }],
                }
                # Initialize `ps_var` for "Academics_Selfstudy" tasks
                if class_name == "Academics_Selfstudy":
                    task['ps_var'] = tk.IntVar(value=int(ps_value)) # Restore stored PS_hrs
                tasks.append(task)
        for task in tasks:
            task['points'] = sum(subtask['points'] for subtask in task['subtasks'])

database_hrmaster = pd.DataFrame(index=range(24))
def log_task_completion(points):
    global database_hrmaster
    current_hour = datetime.now().hour
    current_date = datetime.now().strftime('%Y-%m-%d')
    if current_date not in database_hrmaster.columns:
        database_hrmaster[current_date] = 0
    database_hrmaster.at[current_hour, current_date] += points
def calculate_total_points():
    total_points = 0
    for task in tasks:
        for subtask in task["subtasks"]:
            if subtask["completed"]:
                if 'slider_val' in subtask and subtask['slider_val'] != 0:
                    total_points += subtask["slider_val"]
                else:
                    total_points += subtask["points"]
    points_label.config(text=f"Total Points: {total_points}")
    return total_points
def toggle_subtask(task_index, subtask_index, slider_var=None, slider_label=None):
    global database_hrmaster, database_tasks_daily
    
    current_date = datetime.now().strftime('%Y-%m-%d')
    subtask = tasks[task_index]["subtasks"][subtask_index]
    
    # Toggle completion status
    subtask["completed"] = not subtask["completed"]
    
    # Log points to `database_hrmaster` based on completion toggle
    if 'slider_val' in subtask and subtask['slider_val'] != 0:
        points_change = subtask["slider_val"] if subtask["completed"] else -subtask["slider_val"]
    else:
        points_change = subtask["points"] if subtask["completed"] else -subtask["points"]
    log_task_completion(points_change)
    
    # Update SliderVal if applicable
    if slider_var:
        try:
            slider_value = int(slider_var.get())
            subtask["slider_val"] = slider_value
            print(f"Updated SliderVal: {slider_value}")
        except ValueError:
            print("Invalid slider value")
    
    # Handle PS_var updates for "Academics_Selfstudy" tasks
    task = tasks[task_index]
    if task.get("ps_var") and task.get("class_name") == "Academics_Selfstudy":
        ps_value = task["ps_var"].get()
        print(f"Updated PS_var for {task['task']}: {ps_value}")
        
        # Update PS_var in `database_tasks_daily`
        for index, row in database_tasks_daily.iterrows():
            if row["Task"] == task["task"] and row["Subtask"] == subtask["subtask"]:
                database_tasks_daily.at[index, "PS_var"] = ps_value
                break
    
    # Update slider label, if provided
    if slider_label:
        slider_label.config(text=str(slider_var.get()))
    
    # Save task status to ensure consistency
    save_task_status()
    
    # Recalculate analytics or total points if needed
    calculate_total_points()
    calculate_analytics()

def update_slider_value(value, task_index, subtask_index):
    tasks[task_index]['subtasks'][subtask_index]['slider_val'] = int(float(value))
    save_task_status()
def calculate_ps_today():
    global tasks
    ps_today = sum(task['ps_var'].get() for task in tasks if 'ps_var' in task and task.get('class_name') == "Academics_Selfstudy")
    return ps_today
def calculate_ps_rem():
    global database_analytics_master
    today = datetime.now().strftime('%Y-%m-%d')
    days_to_check = [today, (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d'),
                     (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d')]
    ps_sum = database_analytics_master.loc[database_analytics_master['Date'].isin(days_to_check), 'PS_hrs'].sum()
    problem_solving_rem = 6 - ps_sum
    return problem_solving_rem
def calculate_discipline():
    global database_tasks_daily, database_analytics_master

    # Filter subtasks named "Start and Sit for 5 mins"
    sit_tasks = database_tasks_daily[database_tasks_daily['Subtask'] == "Start and Sit for 5 mins"]
    
    # Find the index of the last completed "Start and Sit for 5 mins" subtask
    if sit_tasks['Completed'].any():
        last_completed_index = sit_tasks[sit_tasks['Completed']].index[-1]
    else:
        last_completed_index = None  # No completed subtasks

    # Filter rows up to the last completed subtask
    if last_completed_index is not None:
        relevant_tasks = sit_tasks.loc[:last_completed_index]
    else:
        relevant_tasks = sit_tasks.iloc[0:0]  # Empty DataFrame if no completed tasks

    # Calculate discipline_day as the sum of (scored points / total points)
    discipline_day = 0
    scored_points = 0  # Initialize scored_points
    total_points = 0   # Initialize total_points
    if not relevant_tasks.empty:
        scored_points = 0
        total_points = 0
        for _, row in relevant_tasks.iterrows():
            scored_points += row['Points'] if 'SliderVal' in row and row['SliderVal'] > 0 else row['Points']
            total_points += row['Points']
        discipline_day = scored_points / total_points
    print("score,total",scored_points,total_points)
    # Convert to percentage
    discipline_day = discipline_day * 100 if not relevant_tasks.empty else 0

    # Fetch yesterday's discipline value from FL_analytics_master
    today = datetime.now().strftime('%Y-%m-%d')
    yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    yesterday_discipline = database_analytics_master.loc[database_analytics_master['Date'] == yesterday, 'Discipline']
    yesterday_discipline = yesterday_discipline.iloc[0] if not yesterday_discipline.empty else 0

    # Calculate final discipline as the average of today's discipline_day and yesterday's discipline
    discipline = (discipline_day + yesterday_discipline) / 2
    print("discipline toadya nd yesterday",discipline_day,yesterday_discipline)

    # Update `FL_analytics_master`
    if today in database_analytics_master['Date'].values:
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'Discipline'] = discipline
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'Discipline_day'] = discipline_day
    else:
        new_row = {'Date': today, 'Discipline': discipline, 'Discipline_day': discipline_day}
        database_analytics_master = pd.concat([database_analytics_master, pd.DataFrame([new_row])], ignore_index=True)

    # Save changes to FL_analytics_master.csv
    database_analytics_master.to_csv("FL_analytics_master.csv", index=False)

    # Update discipline label in the GUI
    if 'discipline_label' in globals():
        discipline_label.config(text=f"Discipline: {discipline:.2f}")
    else:
        print("Discipline label not initialized.")
    
    print(f"Discipline_day: {discipline_day:.2f}, Discipline: {discipline:.2f}")
def Respect_Calculation():
    global database_analytics_master, problem_solving_rem_label, retention_stk_label, discipline_label
    today = datetime.now().strftime('%Y-%m-%d')
    days_to_check = [today, (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d'),
                     (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d')]
    ps_sum = database_analytics_master.loc[database_analytics_master['Date'].isin(days_to_check), 'PS_hrs'].sum()
    discipline = database_analytics_master.loc[database_analytics_master['Date'] == today, 'Discipline'].iloc[0] if not database_analytics_master.loc[database_analytics_master['Date'] == today, 'Discipline'].empty else 0
    retention_stk = database_analytics_master['Reten_Streak'].iloc[-1] if not database_analytics_master.empty else 0
    Respect_today= (discipline**(1/3))*(ps_sum**(1/3))*(retention_stk**(1/3))
    return Respect_today
def calculate_analytics():
    global database_analytics_master, alertness_label, problem_solving_rem_label, retention_stk_label

    today = datetime.now().strftime('%Y-%m-%d')
    yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')

    # Ensure SliderVal is not NaN
    database_tasks_daily['SliderVal'] = database_tasks_daily['SliderVal'].fillna(0).astype(int)

    # Fetch yesterday's alertness
    yesterday_data = database_analytics_master.loc[database_analytics_master['Date'] == yesterday, 'Alertness']
    alertness_yesterday = yesterday_data.iloc[0] if not yesterday_data.empty else 0

    # Calculate today's alertness
    attentiveness_scored = 0
    attentiveness_total = 0

    for _, row in database_tasks_daily.iterrows():
        if row["Subtask"] == "Be attentive" and row["Completed"]:
            attentiveness_scored += row["SliderVal"]
            attentiveness_total += row["Points"]

    alertness_today = (attentiveness_scored / attentiveness_total * 100) if attentiveness_total > 0 else 0
    alertness = (0.25 * alertness_yesterday) + (0.75 * alertness_today)
    ps_today = calculate_ps_today() # Calculate PS_today from tasks
    calculate_discipline()  # Trigger discipline calculation

    # Update `PS_hrs` in `FL_analytics_master.csv`
    if today in database_analytics_master['Date'].values:
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'Alertness'] = alertness
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'PS_hrs'] = ps_today
        
        # Increment Reten_Streak if the date is different from the last entry
        last_date = database_analytics_master['Date'].iloc[-1] if not database_analytics_master.empty else None
        if last_date != today:
            database_analytics_master.loc[database_analytics_master['Date'] == today, 'Reten_Streak'] += 1
    else:
        # Increment Reten_Streak if the date is different from the last entry
        reten_streak = database_analytics_master['Reten_Streak'].iloc[-1] + 1 if last_date != today and not database_analytics_master.empty else 1
        reten_streak = 1 if last_date != today else 0
        new_row = {'Date': today, 'Alertness': alertness, 'PS_hrs': ps_today, 'Happiness': 0,
                   'Discipline': 0, 'Respect': 0, 'Respect_ile': 0, 'Reten_Streak': reten_streak, 'F_ile_day': 0}
        database_analytics_master = pd.concat([database_analytics_master, pd.DataFrame([new_row])], ignore_index=True)

    database_analytics_master.to_csv("FL_analytics_master.csv", index=False)
    problem_solving_rem = calculate_ps_rem()
    # Update UI
    if 'alertness_label' in globals():
        alertness_label.config(text=f"Attention Score: {alertness:.1f}")
    else:
        print(f"Alertness label not initialized.")
    if 'problem_solving_rem_label' in globals():
        problem_solving_rem_label.config(text=f"PS hrs rem: {problem_solving_rem:.1f}")
    else:
        print(f"Problem solving rem label not initialized")
    if 'retention_stk_label' in globals():
        retention_stk_label.config(text=f"Retention Stk: {database_analytics_master['Reten_Streak'].iloc[-1]}")
    else:
        print(f"Retention streak label not initialized")
    print(database_tasks_daily[['Subtask', 'Completed', 'SliderVal', 'Points']])
    print(database_analytics_master[['Date', 'Alertness', 'PS_hrs', 'Reten_Streak']])
    print(f"Attentiveness_scored: {attentiveness_scored}, Attentiveness_total: {attentiveness_total}, alertness_today: {alertness_today}")
def main():
    global root, points_label, scrollable_frame, canvas, alertness_label, tasks, problem_solving_rem_label, retention_stk_label, discipline_label, respect_label
    root = tk.Tk()
    root.title("Task Manager")
    root.geometry("900x600")
    root.configure(bg="#f4f4f4")
    from ttkthemes import ThemedStyle
    style = ThemedStyle(root)
    style.set_theme("adapta")
    
    style.configure("TButton", background="#007BFF", foreground="black", font=("Montserrat", 12), borderwidth=0)
    style.map("TButton", background=[("active", "#0056b3")])
    style.configure("TLabel", background="#f4f4f4", font=("Montserrat", 12))
    font_size = 12
    checkbutton_style = ttk.Style()
    checkbutton_style.configure("Custom.TCheckbutton", font=("Montserrat", font_size))
    scale_style = ttk.Style()
    scale_style.configure("Custom.Horizontal.TScale", background="#f4f4f4", troughcolor="#d9d9d9", slidercolor="#007BFF")
    def update_font_size(size_change):
        nonlocal font_size
        font_size += size_change
        font_size = max(6, font_size)
        style.configure("TButton", font=("Montserrat", font_size))
        style.configure("TLabel", font=("Montserrat", font_size))
        checkbutton_style.configure("Custom.TCheckbutton", font=("Montserrat", font_size))
        for widget in scrollable_frame.winfo_children():
            if isinstance(widget, ttk.Label):
                widget.config(font=("Montserrat", font_size))
            elif isinstance(widget, ttk.Checkbutton):
                widget.config(style="Custom.TCheckbutton")
        points_label.config(font=("Montserrat", font_size + 2))
        clock_label.config(font=("Montserrat", font_size + 18))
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
    def on_mousewheel(event):
        print(f"Mouse wheel event detected: delta={event.delta}, num={event.num}")
        if event.delta:
            scroll_units = -1 * (event.delta // 120)
            print(f"Scroll units (Linux/Windows): {scroll_units}")
        else:
            scroll_units = -1 if event.num == 4 else 1
            print(f"Scroll units (macOS): {scroll_units}")
        canvas.yview_scroll(scroll_units, "units")
        print(f"Canvas yview_scroll called with units={scroll_units}")
    print("Platform is Linux (Ubuntu), binding to <MouseWheel>")
    canvas.bind_all("<MouseWheel>", on_mousewheel)
    initialize_task_manager()
    for task_index, task in enumerate(tasks):
        task_frame = ttk.Frame(scrollable_frame)
        task_frame.pack(anchor="w", pady=5, fill="x")
        class_var = tk.StringVar(value=task['subtasks'][0]['class_name'] if task['subtasks'] else "Unspecifed")
        task_label = ttk.Label(task_frame, text=f"{task['time']} - {task['task']} ({task['points']} pts)", font=("Montserrat", font_size))
        task_label.pack(side="left")
        classes = sorted(TASK_CLASSES.keys())
        class_dropdown = ttk.Combobox(task_frame, textvariable=class_var, values=classes, state="readonly")
        class_dropdown.pack(side="right", padx=10)
        def update_class_color(event):
            selected_class = class_var.get()
            color = TASK_CLASSES.get(selected_class, "#FFFFFF")
            task_label.config(foreground=color)
            for subtask in task['subtasks']:
                subtask['class_var'] = class_var
            save_task_status()
        class_dropdown.bind("<<ComboboxSelected>>", update_class_color)
        update_class_color(None)
        if class_var.get() == "Academics_Selfstudy":
            ps_var = tk.IntVar(value=0)
            ps_input = ttk.Spinbox(task_frame, from_=0, to=10, textvariable=ps_var, width=5)
            ps_input.pack(side="right")
            task['ps_var'] = ps_var
        for subtask_index, subtask in enumerate(task["subtasks"]):
            var = tk.BooleanVar(value=subtask["completed"])
            subtask_frame = ttk.Frame(scrollable_frame)
            subtask_frame.pack(anchor="w", padx=20, fill="x")
            check_button = ttk.Checkbutton(
                subtask_frame,
                text=f"  - {subtask['subtask']} ({subtask['points']} pts)",
                variable=var,
                command=lambda ti=task_index, si=subtask_index: toggle_subtask(ti, si, slider_var if subtask['subtask'] == "Be attentive" else None, slider_label if subtask['subtask'] == "Be attentive" else None),
                style="Custom.TCheckbutton"
            )
            check_button.pack(side="left")
            if subtask['subtask'] == "Be attentive":
                slider_var = tk.IntVar(value=subtask['slider_val'])
                subtask['slider_var'] = slider_var
                slider = ttk.Scale(subtask_frame, from_=0, to=subtask['points'], orient=tk.HORIZONTAL, variable=slider_var, style="Custom.Horizontal.TScale", command=lambda value, ti=task_index, si=subtask_index: update_slider_value(value, ti, si))
                slider.pack(side="left", padx=10)
                slider_label = ttk.Label(subtask_frame, text=str(slider_var.get()), font=("Montserrat", font_size))
                slider_label.pack(side="left", padx=5)
    points_label = ttk.Label(root, text="Total Points: 0", font=("Montserrat", font_size + 2))
    points_label.pack(pady=10, side="left", padx=10)
    btn_frame = ttk.Frame(root, padding="10")
    btn_frame.pack(pady=10, side="left", padx=10)
    ttk.Button(btn_frame, text="Load Database", command=load_database).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="Calculate Percentile", command=calculate_percentile).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="Open Database in VS Code", command=open_database_menu).pack(side="left", padx=5)
    analytics_frame = ttk.Frame(paned_window)
    paned_window.add(analytics_frame, weight=0)
    clock_label = ttk.Label(analytics_frame, font=("Montserrat", font_size + 18))
    clock_label.pack(side="top", anchor="ne", padx=10, pady=10)
    alertness_label = ttk.Label(analytics_frame, text="Problem_solving_hrs_rem: 0.00", font=("Montserrat", font_size))
    alertness_label.pack(side="top", anchor="ne", padx=10, pady=10)
    problem_solving_rem_label = ttk.Label(analytics_frame, text="Problem_solving_hrs_rem: 0.00", font=("Montserrat", font_size))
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
    root.bind("<Control-plus>", lambda event: update_font_size(2))
    root.bind("<Control-equal>", lambda event: update_font_size(2))
    root.bind("<Control-minus>", lambda event: update_font_size(-2))
    root.mainloop()
def load_database():
    global root
    filename = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if filename:
        try:
            database_hrmaster = pd.read_csv(filename, index_col=0)
            dialog = tk.Toplevel(root)
            dialog.title("Success")
            dialog.configure(bg="#f4f4f4")
            style = ThemedStyle(dialog)
            style.set_theme("adapta")
            ttk.Label(dialog, text="Database loaded successfully!", font=("Montserrat", 12)).pack(padx=20, pady=20)
        except Exception as e:
            dialog = tk.Toplevel(root)
            dialog.title("Error")
            dialog.configure(bg="#f4f4f4")
            style = ThemedStyle(dialog)
            style.set_theme("adapta")
            ttk.Label(dialog, text=f"Failed to load database: {e}", font=("Montserrat", 12)).pack(padx=20, pady=20)
def calculate_percentile():
    global root
    if database_hrmaster.empty:
        dialog = tk.Toplevel(root)
        dialog.title("Info")
        dialog.configure(bg="#f4f4f4")
        style = ThemedStyle(dialog)
        style.set_theme("adapta")
        ttk.Label(dialog, text="No data available!", font=("Montserrat", 12)).pack(padx=20, pady=20)
        return
    current_points = calculate_total_points()
    all_points = database_hrmaster.sum(axis=0).tolist()
    percentile = sum(1 for p in all_points if current_points > p) / len(all_points) * 100
    dialog = tk.Toplevel(root)
    dialog.title("Percentile")
    dialog.configure(bg="#f4f4f4")
    style = ThemedStyle(dialog)
    style.set_theme("adapta")
    ttk.Label(dialog, text=f"Your performance is in the {percentile:.2f}th percentile.", font=("Montserrat", 12)).pack(padx=20, pady=20)

def open_database_menu():
    global root, database_hrmaster, database_tasks_daily, database_task_master, database_analytics_master
    
    menu = tk.Menu(root, tearoff=0)
    
    loaded_databases = {
        "FL_hrmaster.csv": database_hrmaster,
        "FL_tasks_daily.csv": database_tasks_daily,
        "FL_task_master.csv": database_task_master,
        "FL_analytics_master.csv": database_analytics_master
    }
    
    def open_in_vscode(db_name):
        file_path = ""
        if db_name == "FL_hrmaster.csv":
            default_path_hrmaster = os.path.join(os.getcwd(), CSV_FILE_NAME_HRMASTER)
            fallback_path_hrmaster = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_HRMASTER)
            if os.path.exists(default_path_hrmaster):
                file_path = default_path_hrmaster
            elif os.path.exists(fallback_path_hrmaster):
                file_path = fallback_path_hrmaster
        elif db_name == "FL_tasks_daily.csv":
            default_path_tasks_daily = os.path.join(os.getcwd(), CSV_FILE_NAME_TASKS_DAILY)
            fallback_path_tasks_daily = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASKS_DAILY)
            if os.path.exists(default_path_tasks_daily):
                file_path = default_path_tasks_daily
            elif os.path.exists(fallback_path_tasks_daily):
                file_path = fallback_path_tasks_daily
        elif db_name == "FL_task_master.csv":
            default_path_task_master = os.path.join(os.getcwd(), CSV_FILE_NAME_TASK_MASTER)
            fallback_path_task_master = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASK_MASTER)
            if os.path.exists(default_path_task_master):
                file_path = default_path_task_master
            elif os.path.exists(fallback_path_task_master):
                file_path = fallback_path_task_master
        elif db_name == "FL_analytics_master.csv":
            default_path_analytics_master = os.path.join(os.getcwd(), CSV_FILE_NAME_ANALYTICS_MASTER)
            fallback_path_analytics_master = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_ANALYTICS_MASTER)
            if os.path.exists(default_path_analytics_master):
                file_path = default_path_analytics_master
            elif os.path.exists(fallback_path_analytics_master):
                file_path = fallback_path_analytics_master
        if file_path:
            os.system(f"code {file_path}")
        else:
            messagebox.showerror("Error", f"Could not find the file for {db_name}")
    
    for db_name, db_df in loaded_databases.items():
        if not db_df.empty:
             menu.add_command(label=db_name, command=lambda name=db_name: open_in_vscode(name))
    
    menu.post(root.winfo_pointerx(), root.winfo_pointery())

if __name__ == "__main__":
    main()
