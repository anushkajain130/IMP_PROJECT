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
    database = pd.DataFrame(columns=['Date','Task','StartTime', 'Endtime', 'Points', 'Completed', 'Class', 'SliderVal', 'SubClass', 'SubClass2', 'Start and Sit for 5 mins', 'Complete the task', 'Be attentive', 'PS_var'])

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
            points = row['Points']
            completed = row['Completed']
            slider_val = row['SliderVal'] if 'SliderVal' in row else 0
            class_name = row.get('Class', '')
            ps_value = row.get('PS_var', 0)  # Get stored `PS_var` value
            
            subtask_points = [int(points * 0.5), int(points * 0.3), int(points * 0.2)]
            
            task = {
                'time': f"{row['StartTime']} - {row['Endtime']}",
                'task': task_name,
                'points': points,
                'subtasks': [
                    {
                        'subtask': "Start and Sit for 5 mins",
                        'points': subtask_points[0],
                        'completed': completed,
                        'slider_val': slider_val if slider_val != 0 else subtask_points[0],
                        'class_name': class_name
                    },
                    {
                        'subtask': "Complete the task",
                        'points': subtask_points[1],
                        'completed': completed,
                        'slider_val': slider_val if slider_val != 0 else subtask_points[1],
                        'class_name': class_name
                    },
                    {
                        'subtask': "Be attentive",
                        'points': subtask_points[2],
                        'completed': completed,
                        'slider_val': slider_val if slider_val != 0 else subtask_points[2],
                        'class_name': class_name
                    }
                ],
            }
            # Initialize `ps_var` for "Academics_Selfstudy" tasks
            if class_name == "Academics_Selfstudy":
                task['ps_var'] = tk.IntVar(value=int(ps_value)) # Restore stored PS_hrs
            tasks.append(task)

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

#Rest of the code is in FL_workdraft_2.py to ensure tokens are preserved
