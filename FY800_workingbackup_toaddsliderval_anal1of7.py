#!/usr/bin/env python3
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

# Path constants
FALLBACK_FOLDER = "/home/abhi/Documents/FeynList/"
CSV_FILE_NAME_HRMASTER = "FL_hrmaster.csv"
CSV_FILE_NAME_TASKS_DAILY = "FL_tasks_daily.csv"
CSV_FILE_NAME_TASK_MASTER = "FL_task_master.csv"
CSV_FILE_NAME_ANALYTICS_MASTER = "FL_analytics_master.csv"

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


initialize_database()

def load_task_status():
    """Load task completion status from the text file, including the last saved date."""
    try:
        with open("task_status.txt", "r") as f:
            last_saved_date = ""
            for line in f:
                line = line.strip()
                if line.startswith("LAST_SAVED_DATE"):
                    last_saved_date = line.split("|")[1]
                    print(f"Last saved date: {last_saved_date}")
                elif "|" in line:  # Check if the line contains "|"
                    try:
                        subtask_name, completed = line.split("|")
                        completed = completed == "True"  # Convert string "True"/"False" to boolean

                        # Find the subtask and update its completion status
                        for task in tasks:
                            for subtask in task["subtasks"]:
                                if subtask["subtask"] == subtask_name.strip():
                                    subtask["completed"] = completed
                    except ValueError:
                        # Handle the case where the line doesn't split properly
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
            # Rewrite the task statuses
            for task in tasks:
                task_status = f"{task['task']}:\n"
                for subtask in task["subtasks"]:
                    task_status += f"  - {subtask['subtask']} | {subtask['completed']}\n"
                f.write(task_status)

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
    """Save the current task completion status to a text file, including the last saved date."""
    global database_analytics_master
    current_date = datetime.now().strftime('%Y-%m-%d')  # Today's date in YYYY-MM-DD format
    
    with open("task_status.txt", "w") as f:
        # Save task completion statuses for each subtask
        for task in tasks:
            for subtask in task["subtasks"]:
                for index, row in database_tasks_daily.iterrows():
                    if row["Task"] == task["task"] and row["Subtask"] == subtask["subtask"]:
                        database_tasks_daily.at[index, "Completed"] = subtask["completed"]
        
        database_tasks_daily.to_csv("FL_tasks_daily.csv", index=False)

        # Save the current date as the last saved date at the end of the file
        f.write(f"LAST_SAVED_DATE|{current_date}\n")
    
    print("Task status saved to file!")
    update_task_master()
    
    # Calculate and log alertness
    alertness = calculate_alertness()
    print(f"Alertness: {alertness}")
    
    # Update analytics master
    today = datetime.now().strftime('%Y-%m-%d')
    if today in database_analytics_master['Date'].values:
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'Alertness'] = alertness
    else:
        new_row = {'Date': today, 'Alertness': alertness, 'PS_Active': 0, 'Happiness': 0, 'Discipline': 0, 'Respect': 0, 'Respect_ile': 0, 'Reten_Streak': 0, 'F_ile_day': 0}
        database_analytics_master = pd.concat([database_analytics_master, pd.DataFrame([new_row])], ignore_index=True)
    
    # Update alertness label
    alertness_label.config(text=f"Alertness: {alertness:.2f}")
    
def update_task_master():
    global database_tasks_daily, database_task_master
    current_date = datetime.now().strftime('%Y-%m-%d')
    
    # Add the current date to the daily tasks data
    database_tasks_daily['Date'] = current_date
    
    # Filter out existing tasks for the current date
    new_tasks = database_tasks_daily[~database_tasks_daily[['Date', 'Task', 'Subtask']].apply(tuple, axis=1).isin(database_task_master[['Date', 'Task', 'Subtask']].apply(tuple, axis=1))]
    
    # Append only new tasks to task master
    database_task_master = pd.concat([database_task_master, new_tasks], ignore_index=True)
    
    # Save the updated task master data
    database_task_master.to_csv("FL_task_master.csv", index=False)
    print("Task master database updated!")


def initialize_task_manager():
    """Initialize the task manager by syncing data and checking for midnight resets."""
    global tasks
    load_task_status()  # Load task status from the file
    reset_task_file()  # Reset task file if it's a new day
    
    # Load tasks from database_tasks_daily
    tasks = []
    if 'database_tasks_daily' in globals() and not database_tasks_daily.empty:
        for index, row in database_tasks_daily.iterrows():
            task_name = row['Task']
            subtask_name = row['Subtask']
            points = row['Points']
            completed = row['Completed']
            slider_val = row['SliderVal'] if 'SliderVal' in row else 0
            
            # Check if the task already exists
            task_exists = False
            for task in tasks:
                if task['task'] == task_name:
                    task['subtasks'].append({
                        'subtask': subtask_name,
                        'points': points,
                        'completed': completed,
                        'slider_val': slider_val
                    })
                    task_exists = True
                    break
            
            # If the task doesn't exist, create a new task
            if not task_exists:
                tasks.append({
                    'time': f"{row['StartTime']} - {row['Endtime']}",
                    'task': task_name,
                    'points': 0,  # Initialize task points to 0, will be calculated later
                    'subtasks': [{
                        'subtask': subtask_name,
                        'points': points,
                        'completed': completed,
                        'slider_val': slider_val
                    }]
                })
        
        # Calculate total points for each task
        for task in tasks:
            task['points'] = sum(subtask['points'] for subtask in task['subtasks'])


initialize_task_manager()

# New database structure for hourly tracking
database_hrmaster = pd.DataFrame(index=range(24))  # Rows for hours 0-23

# Function to log task completion into the database
def log_task_completion(points):
    global database_hrmaster
    current_hour = datetime.now().hour
    current_date = datetime.now().strftime('%Y-%m-%d')

    if current_date not in database_hrmaster.columns:
        database_hrmaster[current_date] = 0  # Add new column for the current date

    database_hrmaster.at[current_hour, current_date] += points

# Calculate total points
def calculate_total_points():
    total_points = sum(subtask["points"] for task in tasks for subtask in task["subtasks"] if subtask["completed"])
    points_label.config(text=f"Total Points: {total_points}")
    return total_points

# Toggle subtask completion and log it

def toggle_subtask(task_index, subtask_index, slider_var=None):
    global database_hrmaster, database_tasks_daily
    current_date = datetime.now().strftime('%y-%m-%d')
    current_hour = datetime.now().hour

    subtask = tasks[task_index]["subtasks"][subtask_index]
    subtask["completed"] = not subtask["completed"]  # Toggle completion status

    if subtask["completed"]:
        # Log points for the subtask
        log_task_completion(subtask["points"])
    else:
        # Remove logged points for the subtask
        log_task_completion(-subtask["points"])
    
    if slider_var:
        try:
            slider_value = int(slider_var.get())
        except ValueError:
            slider_value = 0
        
        for index, row in database_tasks_daily.iterrows():
            if row["Task"] == tasks[task_index]["task"] and row["Subtask"] == subtask["subtask"]:
                database_tasks_daily.at[index, "SliderVal"] = slider_value
                break

    calculate_total_points()  # Update the displayed total points
    save_task_status()  # Save task status immediately



# Load the database
def load_database():
    global root
    filename = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if filename:
        try:
            database_hrmaster = pd.read_csv(filename, index_col=0)
            
            # Create a themed Toplevel window for the message box
            dialog = tk.Toplevel(root)
            dialog.title("Success")
            dialog.configure(bg="#f4f4f4")
            style = ThemedStyle(dialog)
            style.set_theme("adapta")
            ttk.Label(dialog, text="Database loaded successfully!", font=("Montserrat", 12)).pack(padx=20, pady=20)
            
        except Exception as e:
            # Create a themed Toplevel window for the error message box
            dialog = tk.Toplevel(root)
            dialog.title("Error")
            dialog.configure(bg="#f4f4f4")
            style = ThemedStyle(dialog)
            style.set_theme("adapta")
            ttk.Label(dialog, text=f"Failed to load database: {e}", font=("Montserrat", 12)).pack(padx=20, pady=20)

# Plot hourly trends for a selected date
def plot_hourly_trends(date):
    global root
    if date not in database_hrmaster.columns:
        # Create a themed Toplevel window for the info message box
        dialog = tk.Toplevel(root)
        dialog.title("Info")
        dialog.configure(bg="#f4f4f4")
        style = ThemedStyle(dialog)
        style.set_theme("adapta")
        ttk.Label(dialog, text=f"No data available for {date}", font=("Montserrat", 12)).pack(padx=20, pady=20)
        return

    hourly_data = database_hrmaster[date]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(hourly_data.index, hourly_data.values, color="skyblue")
    ax.set_title(f"Hourly Points on {date}")
    ax.set_xlabel("Hour of the Day")
    ax.set_ylabel("Points")
    ax.grid()

    plt.show()

# Plot advanced analytics graph
def plot_advanced_graph():
    global root
    if database_hrmaster.empty:
        # Create a themed Toplevel window for the info message box
        dialog = tk.Toplevel(root)
        dialog.title("Info")
        dialog.configure(bg="#f4f4f4")
        style = ThemedStyle(dialog)
        style.set_theme("adapta")
        ttk.Label(dialog, text="No data to plot.", font=("Montserrat", 12)).pack(padx=20, pady=20)
        return

    # Convert database to a daily summary
    daily_summary = database_hrmaster.sum(axis=0)
    dates = daily_summary.index
    points = daily_summary.values

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(dates, points, marker="o", label="Daily Points")
    ax.axhline(y=points.mean(), color="r", linestyle="--", label="Average Points")
    ax.set_title("Daily Task Completion Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Total Points")
    ax.legend()
    ax.grid()

    plt.show()

# Calculate percentile
def calculate_percentile():
    global root
    if database_hrmaster.empty:
        # Create a themed Toplevel window for the info message box
        dialog = tk.Toplevel(root)
        dialog.title("Info")
        dialog.configure(bg="#f4f4f4")
        style = ThemedStyle(dialog)
        style.set_theme("adapta")
        ttk.Label(dialog, text="No data available!", font=("Montserrat", 12)).pack(padx=20, pady=20)
        return

    current_points = calculate_total_points()
    all_points = database_hrmaster.sum(axis=0).tolist()  # Total points per date
    percentile = sum(1 for p in all_points if current_points > p) / len(all_points) * 100
    
    # Create a themed Toplevel window for the percentile message box
    dialog = tk.Toplevel(root)
    dialog.title("Percentile")
    dialog.configure(bg="#f4f4f4")
    style = ThemedStyle(dialog)
    style.set_theme("adapta")
    ttk.Label(dialog, text=f"Your performance is in the {percentile:.2f}th percentile.", font=("Montserrat", 12)).pack(padx=20, pady=20)

# Show data for a selected date
def view_date_data():
    global root
    def show_hourly_data():
        selected_date = calendar.get_date().strftime('%Y-%m-%d')
        plot_hourly_trends(selected_date)

    # Create a themed Toplevel window for the date selection
    dialog = tk.Toplevel(root)
    dialog.title("Select Date")
    dialog.configure(bg="#f4f4f4")
    style = ThemedStyle(dialog)
    style.set_theme("adapta")
    
    calendar = DateEntry(dialog, width=12, background="darkblue", foreground="white", borderwidth=2)
    calendar.pack(padx=20, pady=10)
    ttk.Button(dialog, text="Show Data", command=show_hourly_data).pack(padx=20, pady=10)

# Calculate alertness
def calculate_alertness():
    today = datetime.now().strftime('%Y-%m-%d')
    print(f"Calculating alertness for {today}")
    
    # Get yesterday's alertness
    yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    print(f"Yesterday's date: {yesterday}")
    yesterday_data = database_analytics_master.loc[database_analytics_master['Date'] == yesterday, 'Alertness']
    print(f"Yesterday's data: {yesterday_data}")
    if not yesterday_data.empty:
        alertness_yesterday = yesterday_data.iloc[0]
        print(f"Alertness yesterday: {alertness_yesterday}")
    else:
        alertness_yesterday = 0
        print(f"Alertness yesterday not found, set to: {alertness_yesterday}")
    
    # Calculate today's alertness
    Attentiveness_scored = 0
    Attentiveness_total = 0
    print(f"Calculating today's alertness")
    for index, row in database_tasks_daily.iterrows():
        if row["Subtask"] == "Be attentive" and row["Completed"] == True:
            Attentiveness_scored += row["SliderVal"]
            Attentiveness_total += row["Points"]
            print(f"  - Found 'Be attentive' subtask, scored: {row['SliderVal']}, total: {row['Points']}")
    
    print(f"Attentiveness_scored: {Attentiveness_scored}, Attentiveness_total: {Attentiveness_total}")
    if Attentiveness_total > 0:
        alertness_today = Attentiveness_scored/Attentiveness_total * 100
        print(f"Alertness today: {alertness_today}")
    else:
        alertness_today = 0
        print(f"Alertness today is 0")
    
    # Calculate weighted average
    alertness = (0.25 * alertness_yesterday) + (0.75 * alertness_today)
    print(f"Final alertness: {alertness}")
    
    return alertness

# GUI setup
def main():
    global root, points_label, scrollable_frame, canvas, alertness_label
    
    root = tk.Tk()
    root.title("Task Manager")
    root.geometry("900x600")
    root.configure(bg="#f4f4f4")

    # Apply modern theme
    from ttkthemes import ThemedStyle

    # Apply ttkthemes theme
    style = ThemedStyle(root)
    style.set_theme("adapta")
    style.configure("TButton", background="#007BFF", foreground="black", font=("Montserrat", 12), borderwidth=0)
    style.map("TButton", background=[("active", "#0056b3")])
    style.configure("TLabel", background="#f4f4f4", font=("Montserrat", 12))
    
    # Initial font size
    font_size = 12
    
    # Create a style for checkbuttons
    checkbutton_style = ttk.Style()
    checkbutton_style.configure("Custom.TCheckbutton", font=("Montserrat", font_size))
    
    # Function to update font size
    def update_font_size(size_change):
        nonlocal font_size
        font_size += size_change
        
        # Ensure font size doesn't go below 6
        font_size = max(6, font_size)
        

        # Update styles
        style.configure("TButton", font=("Montserrat", font_size))
        style.configure("TLabel", font=("Montserrat", font_size))
        checkbutton_style.configure("Custom.TCheckbutton", font=("Montserrat", font_size))
        
        # Update labels in the scrollable frame
        for widget in scrollable_frame.winfo_children():
            if isinstance(widget, ttk.Label):
                widget.config(font=("Montserrat", font_size))
            elif isinstance(widget, ttk.Checkbutton):
                widget.config(style="Custom.TCheckbutton")
        
        # Update points label
        points_label.config(font=("Montserrat", font_size + 2))
        
        # Update clock label
        clock_label.config(font=("Montserrat", font_size + 18))

    # Paned window for resizable panes
    paned_window = ttk.Panedwindow(root, orient=tk.HORIZONTAL)
    paned_window.pack(fill="both", expand=True, padx=10, pady=10)

    # Main content frame (left pane)
    main_frame = ttk.Frame(paned_window)
    paned_window.add(main_frame, weight=1)

    # Scrollable area
    container = ttk.Frame(main_frame)
    container.pack(fill="both", expand=True, padx=10, pady=10, side="left")

    canvas = tk.Canvas(container, bg="#f4f4f4")
    scrollable_frame = ttk.Frame(canvas)

    # Configure the scrollbar and canvas
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

    # Add a vertical scrollbar linked to the canvas
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")

    # Pack the canvas first to ensure proper layout
    canvas.pack(side="left", fill="both", expand=True)

    # Bind mouse wheel and trackpad gestures for scrolling
    def on_mousewheel(event):
        print(f"Mouse wheel event detected: delta={event.delta}, num={event.num}")  # Debugging print

        # Normalize scrolling for all platforms
        if event.delta:  # For platforms where delta is available (Windows/Linux)
            scroll_units = -1 * (event.delta // 120)  # Scroll up = -1, Scroll down = 1
            print(f"Scroll units (Linux/Windows): {scroll_units}")  # Debugging print
        else:
            scroll_units = -1 if event.num == 4 else 1  # macOS (Button-4 and Button-5)
            print(f"Scroll units (macOS): {scroll_units}")  # Debugging print

        # Perform the scroll action
        canvas.yview_scroll(scroll_units, "units")
        print(f"Canvas yview_scroll called with units={scroll_units}")  # Debugging print

    # Bind events to the canvas for Ubuntu (Linux)
    print("Platform is Linux (Ubuntu), binding to <MouseWheel>")
    canvas.bind_all("<MouseWheel>", on_mousewheel)

    # Populate the scrollable frame with tasks and subtasks
    for task_index, task in enumerate(tasks):
        ttk.Label(scrollable_frame, text=f"{task['time']} - {task['task']} ({task['points']} pts)", font=("Montserrat", font_size)).pack(anchor="w", pady=5)
        for subtask_index, subtask in enumerate(task["subtasks"]):
            var = tk.BooleanVar(value=subtask["completed"])
            ttk.Checkbutton(
                scrollable_frame,
                text=f"  - {subtask['subtask']} ({subtask['points']} pts)",
                variable=var,
                command=lambda ti=task_index, si=subtask_index: toggle_subtask(ti, si),
                style="Custom.TCheckbutton"
            ).pack(anchor="w", padx=20)

    # Points label
    points_label = ttk.Label(root, text="Total Points: 0", font=("Montserrat", font_size + 2))
    points_label.pack(pady=10, side="left", padx=10)

    # Buttons frame
    btn_frame = ttk.Frame(root, padding="10")
    btn_frame.pack(pady=10, side="left", padx=10)


    # Add buttons
    ttk.Button(btn_frame, text="Load Database", command=load_database).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="View Date Data", command=view_date_data).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="Plot Analytics", command=plot_advanced_graph).pack(side="left", padx=5)
    ttk.Button(btn_frame, text="Calculate Percentile", command=calculate_percentile).pack(side="left", padx=5)

    # Analytics frame (right pane)
    analytics_frame = ttk.Frame(paned_window)
    paned_window.add(analytics_frame, weight=0)
    
    # Clock label
    clock_label = ttk.Label(analytics_frame, font=("Montserrat", font_size + 18))
    clock_label.pack(side="top", anchor="ne", padx=10, pady=10)

    # Alertness label
    alertness_label = ttk.Label(analytics_frame, text="Alertness: 0.00", font=("Montserrat", font_size))
    alertness_label.pack(side="top", anchor="ne", padx=10, pady=10)

    def update_clock():
        now = datetime.now()
        time_left = datetime.combine(now.date() + timedelta(days=1), datetime.min.time()) - now
        minutes = time_left.seconds // 60
        seconds = time_left.seconds % 60
        clock_label.config(text=f"{minutes:02}:{seconds:02}")
        root.after(1000, update_clock)  # Update every second

    update_clock()

    calculate_total_points()
    
    # Bind Ctrl + and Ctrl - to scale the content
    root.bind("<Control-plus>", lambda event: update_font_size(2))
    root.bind("<Control-equal>", lambda event: update_font_size(2))
    root.bind("<Control-minus>", lambda event: update_font_size(-2))
    
    root.mainloop()

if __name__ == "__main__":
    main()


