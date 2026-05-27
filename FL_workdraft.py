#Version 2025.01.03.1833
#!/usr/bin/env python3
from multiprocessing import Process, Queue
import multiprocessing
import subprocess
import os
import atexit
import FLxCouncil
import atexit
import time
import json

# Ensure the process is terminated when the main script exits
@atexit.register
def cleanup():
    global council_process
    if council_process and council_process.is_alive():  # Check if the process exists and is alive
        print("Terminating FLxCouncil.py process...")
        council_process.terminate()
        council_process.join(timeout=5)  # Wait for the process to terminate
        if council_process.is_alive():  # If still alive, force kill
            council_process.kill()
            print("FLxCouncil.py process forcefully killed.")
        else:
            print("FLxCouncil.py process terminated gracefully.")
    else:
        print("No active FLxCouncil.py process to terminate.")

from plyer import notification
import threading
import os
from hashlib import sha256
from ttkthemes import ThemedStyle
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, PhotoImage, simpledialog
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkcalendar import DateEntry
from datetime import datetime, timedelta

current_time = datetime.now().strftime('%H:%M')  # Current time in HH:MM format

FALLBACK_FOLDER = "/home/abhi/Documents/FeynList/"
CSV_FILE_NAME_HRMASTER = "FL_hrmaster.csv"
CSV_FILE_NAME_TASKS_DAILY = "FL_tasks_daily.csv"
CSV_FILE_NAME_TASK_MASTER = "FL_task_master.csv"
CSV_FILE_NAME_ANALYTICS_MASTER = "FL_analytics_master.csv"
TASK_CLASSES = {
    "Unspecified": "#C0C0C0",          # Neutral Gray
    "Yoga_and_Wellness": "#E63946",    # Deep Pink-Red
    "Break": "#B0BEC5",                # Blue-Gray
    "Academics_Selfstudy": "#F4A261",  # Warm Orange
    "Academic_Classes": "#E76F51",     # Deep Orange-Red
    "Book_Reading": "#9A6AFF",         # Vibrant Purple
    "Side_Business": "#FFC300",        # Bold Gold-Yellow
    "Sleep": "#4A90E2",                # Soothing Blue
    "ExtraActi": "#2E8B57",            # Rich Green
    "Social": "#FF69B4",                # Vibrant Pink
    "Project": "#000000", #Black
    "Deviated": "#000000", #Black
}
response_queue = Queue()
def run_council_with_queue(response_queue):
    try:
        FLxCouncil.run_council(response_queue)
    except Exception as e:
        response_queue.put(f"Error: {e}")

council_process = multiprocessing.Process(target=run_council_with_queue, args=(response_queue,))


council_process.start()
def initialize_database():
    global database_hrmaster, database_tasks_daily, database_task_master, database_analytics_master
    default_path_hrmaster = os.path.join(os.getcwd(), CSV_FILE_NAME_HRMASTER)
    fallback_path_hrmaster = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_HRMASTER)
    default_path_tasks_daily = os.path.join(os.getcwd(), CSV_FILE_NAME_TASKS_DAILY)
    fallback_path_tasks_daily = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASKS_DAILY)
    default_path_task_master = os.path.join(os.getcwd(), CSV_FILE_NAME_TASK_MASTER)
    fallback_path_task_master = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASK_MASTER)
    default_path_analytics_master = os.path.join(os.getcwd(), CSV_FILE_NAME_ANALYTICS_MASTER)
    fallback_path_analytics_master = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_ANALYTICS_MASTER)
    
    # Load database_hrmaster
    while True:
        if os.path.exists(default_path_hrmaster):
            database_hrmaster = pd.read_csv(default_path_hrmaster, index_col=0)
            print(f"Database {CSV_FILE_NAME_HRMASTER} loaded from {default_path_hrmaster}!")
            break
        elif os.path.exists(fallback_path_hrmaster):
            database_hrmaster = pd.read_csv(fallback_path_hrmaster, index_col=0)
            print(f"Database {CSV_FILE_NAME_HRMASTER} loaded from {fallback_path_hrmaster}!")
            break
    
    # Load database_tasks_daily with the new structure
    while True:
        if os.path.exists(default_path_tasks_daily):
            database_tasks_daily = pd.read_csv(
                default_path_tasks_daily,
                converters={
                    'Completed': lambda x: x == 'True',
                    'Start_and_Sit_for_5_mins': lambda x: x == 'True',
                    'Complete_the_task': lambda x: x == 'True',
                    'Be_attentive': lambda x: x == 'True'
                }
            )
            print(f"Database {CSV_FILE_NAME_TASKS_DAILY} loaded from {default_path_tasks_daily}!")
            break
        elif os.path.exists(fallback_path_tasks_daily):
            database_tasks_daily = pd.read_csv(
                fallback_path_tasks_daily,
                converters={
                    'Completed': lambda x: x == 'True',
                    'Start_and_Sit_for_5_mins': lambda x: x == 'True',
                    'Complete_the_task': lambda x: x == 'True',
                    'Be_attentive': lambda x: x == 'True'
                }
            )
            print(f"Database {CSV_FILE_NAME_TASKS_DAILY} loaded from {fallback_path_tasks_daily}!")
            break
    if 'Class' not in database_tasks_daily.columns:
        database_tasks_daily['Class'] = 'Unspecified'
    
    # Load database_task_master
    while True:
        if os.path.exists(default_path_task_master):
            database_task_master = pd.read_csv(default_path_task_master)
            print(f"Database {CSV_FILE_NAME_TASK_MASTER} loaded from {default_path_task_master}!")
            break
        elif os.path.exists(fallback_path_task_master):
            database_task_master = pd.read_csv(fallback_path_task_master)
            print(f"Database {CSV_FILE_NAME_TASK_MASTER} loaded from {fallback_path_task_master}!")
            break
    
    # Load database_analytics_master
    while True:
        if os.path.exists(default_path_analytics_master):
            database_analytics_master = pd.read_csv(default_path_analytics_master)
            print(f"Database {CSV_FILE_NAME_ANALYTICS_MASTER} loaded from {default_path_analytics_master}!")
            break
        elif os.path.exists(fallback_path_analytics_master):
            database_analytics_master = pd.read_csv(fallback_path_analytics_master)
            print(f"Database {CSV_FILE_NAME_ANALYTICS_MASTER} loaded from {fallback_path_analytics_master}!")
            break
initialize_database()
def load_task_status():
    """
    Updates the completed status of tasks and their subtasks based on task_status.txt.
    Adjusted to account for the removal of the Subtask column and the introduction of new boolean columns:
    Start_and_Sit_for_5_mins, Complete_the_task, Be_attentive.
    """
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
                        # Extract task name and completion statuses from the line
                        task_name, start_status, complete_status, attentive_status = line.split("|")

                        # Convert statuses to boolean
                        start_status = start_status == "True"
                        complete_status = complete_status == "True"
                        attentive_status = attentive_status == "True"

                        # Update the corresponding task in the database
                        for index, row in database_tasks_daily.iterrows():
                            if row["Task"] == task_name.strip():
                                database_tasks_daily.at[index, "Start_and_Sit_for_5_mins"] = start_status
                                database_tasks_daily.at[index, "Complete_the_task"] = complete_status
                                database_tasks_daily.at[index, "Be_attentive"] = attentive_status

                                # If all subtasks are completed, mark the task as completed
                                database_tasks_daily.at[index, "Completed"] = (
                                    start_status and complete_status and attentive_status
                                )
                                break
                    except ValueError:
                        print(f"Skipping invalid line: {line}")
            print("Task status loaded from file!")
            return last_saved_date
    except FileNotFoundError:
        print("No task status file found, initializing a new one.")
        return ""

def save_task_status():
    """
    Save the current task status to FL_tasks_daily.csv and task_status.txt, ensuring the updated CSV structure is handled.
    """
    global database_tasks_daily

    current_date = datetime.now().strftime('%Y-%m-%d')

    # Iterate over tasks to update `database_tasks_daily`
    for task in tasks:
        for index, row in database_tasks_daily.iterrows():
            if row["Task"] == task["task"]:
                database_tasks_daily.at[index, "Class"] = task['class_var'].get()  # Save class value
                # Update `Completed` based on the task's overall status
                database_tasks_daily.at[index, "Completed"] = task["completed"]

                # Update subtask-specific boolean columns
                database_tasks_daily.at[index, "Start_and_Sit_for_5_mins"] = task["subtasks"][0]["completed"]
                database_tasks_daily.at[index, "Complete_the_task"] = task["subtasks"][1]["completed"]
                database_tasks_daily.at[index, "Be_attentive"] = task["subtasks"][2]["completed"]

                # Update `SliderVal` or other relevant fields if they exist
                database_tasks_daily.at[index, "SliderVal"] = sum(
                    subtask.get("slider_val", 0) for subtask in task["subtasks"]
                )

    # Save updated tasks to CSV
    database_tasks_daily.to_csv("FL_tasks_daily.csv", index=False)
    print(f"Task status saved to {CSV_FILE_NAME_TASKS_DAILY}")

    # Additional tasks like discipline or analytics calculations
    calculate_analytics()


def update_task_master():
    global database_tasks_daily, database_task_master
    current_date = datetime.now().strftime('%Y-%m-%d')
    
    # Update the Date column in the daily tasks database
    database_tasks_daily['Date'] = current_date
    
    # Identify new tasks by comparing current daily tasks with the task master
    # Note: Subtask column is no longer used, so the comparison excludes it
    daily_task_keys = database_tasks_daily[['Date', 'Task']].apply(tuple, axis=1)
    master_task_keys = database_task_master[['Date', 'Task']].apply(tuple, axis=1)
    new_tasks = database_tasks_daily[~daily_task_keys.isin(master_task_keys)]
    
    # Append new tasks to the task master database
    database_task_master = pd.concat([database_task_master, new_tasks], ignore_index=True)
    
    # Save the updated task master to CSV
    database_task_master.to_csv("FL_task_master.csv", index=False)
    print("Task master database updated!")
def initialize_task_manager():
    global tasks
    tasks = []
    
    # Check if database_tasks_daily is available and not empty
    if 'database_tasks_daily' in globals() and not database_tasks_daily.empty:
        for index, row in database_tasks_daily.iterrows():
            task_name = row['Task']
            start_time = row['StartTime']
            end_time = row['Endtime']
            total_points = row['Points']
            completed = row['Completed']

            # Calculate points for subtasks
            subtask_points = {
                'Start_and_Sit_for_5_mins': total_points * 0.5,
                'Complete_the_task': total_points * 0.3,
                'Be_attentive': total_points - (total_points * 0.5 + total_points * 0.3)
            }
            subtask_points = {k: int(v) for k, v in subtask_points.items()}  # Ensure integer points

            # Initialize task object
            task = {
                'time': f"{start_time} - {end_time}",
                'task': task_name,
                'points': total_points,
                'completed': completed,
                'subtasks': [
                    {
                        'subtask': 'Start_and_Sit_for_5_mins', 
                        'points': subtask_points['Start_and_Sit_for_5_mins'],
                        'completed': row['Start_and_Sit_for_5_mins']
                    },
                    {
                        'subtask': 'Complete_the_task',
                        'points': subtask_points['Complete_the_task'],
                        'completed': row['Complete_the_task']
                    },
                    {
                        'subtask': 'Be_attentive',
                        'points': subtask_points['Be_attentive'],
                        'completed': row['Be_attentive'],
                        'slider_val': row.get('SliderVal', 0)
                    }
                ]
            }

            # Handle additional properties (e.g., class, slider values, PS_var) if present
            class_name = row.get('Class', 'Unspecified')
            task['class_name'] = class_name
            
            if 'class_var' not in task:
                task['class_var'] = tk.StringVar(value=class_name)
            else:
                task['class_var'].set(class_name)

            if class_name == "Academics_Selfstudy":
                task['ps_var'] = tk.DoubleVar(value=float(row['PS_var']))  # Restore PS_var
            if 'class_var' not in task:
                task['class_var'] = tk.StringVar(value=class_name)
            else:
                task['class_var'].set(class_name)

            # Append the task to the tasks list
            tasks.append(task)
            task['started'] = False
    

database_hrmaster = pd.DataFrame(index=range(24))
def log_task_completion(task_name, is_completed):
    """
    Logs task completion and updates the points allocation for the task.

    Parameters:
        task_name (str): Name of the task.
        is_completed (bool): Completion status of the task.

    Notes:
        This function now uses the updated structure of FL_tasks_daily.csv.
        Subtask column is removed, and total points for tasks are divided across three subtasks:
        - 50% for Start_and_Sit_for_5_mins
        - 30% for Complete_the_task
        - 20% for Be_attentive
    """
    global database_hrmaster, database_tasks_daily

    # Get the current hour and date
    current_hour = datetime.now().hour
    current_date = datetime.now().strftime('%Y-%m-%d')

    # Check if the task exists in the database
    if task_name not in database_tasks_daily["Task"].values:
        print(f"Task '{task_name}' not found in FL_tasks_daily.csv.")
        return

    # Fetch task details
    task_row = database_tasks_daily.loc[database_tasks_daily["Task"] == task_name]
    total_points = task_row["Points"].iloc[0]

    # Points allocation
    points_allocation = {
        "Start_and_Sit_for_5_mins": int(total_points * 0.5),
        "Complete_the_task": int(total_points * 0.3),
        "Be_attentive": total_points - int(total_points * 0.5) - int(total_points * 0.3)
    }

    # Update subtask completion status and log points
    if is_completed:
        database_tasks_daily.loc[task_row.index, ["Start_and_Sit_for_5_mins", "Complete_the_task", "Be_attentive"]] = True
        points_to_log = sum(points_allocation.values())
    else:
        database_tasks_daily.loc[task_row.index, ["Start_and_Sit_for_5_mins", "Complete_the_task", "Be_attentive"]] = False
        points_to_log = -sum(points_allocation.values())

    # Log points to database_hrmaster
    if current_date not in database_hrmaster.columns:
        database_hrmaster[current_date] = 0
    database_hrmaster.at[current_hour, current_date] += points_to_log

    print(f"Task '{task_name}' completion logged. Points logged: {points_to_log}.")
def calculate_total_points():
    total_points = 0  # Initialize total points
    for _, row in database_tasks_daily.iterrows():
        # Check if the task is completed
        if row["Completed"]:
            # Add total task points since "Completed" now reflects the overall task
            if row["SliderVal"]>= row["Points"]*0.2:
                total_points += row["Points"]
            elif row["SliderVal"]< row["Points"]*0.2:
                total_points += int(row["Points"] * 0.8) + row["SliderVal"]
        else:
            # If the task isn't marked as completed, check individual subtasks
            if row.get("Start_and_Sit_for_5_mins", False):
                total_points += int(row["Points"] * 0.5)  # 50% points for starting
            if row.get("Complete_the_task", False):
                total_points += int(row["Points"] * 0.3)  # 30% points for completing
            if row.get("Be_attentive", False):
                total_points += row["SliderVal"]
    
    # Update points label or other dependencies, if applicable
    if 'points_label' in globals():
        points_label.config(text=f"Total Points: {total_points}")
    
    return total_points
def toggle_subtask(task_index, subtask_index, slider_var=None, slider_label=None):
    global database_hrmaster, database_tasks_daily

    current_date = datetime.now().strftime('%Y-%m-%d')
    task = tasks[task_index]
    subtask = task['subtasks'][subtask_index]
    subtask_type = subtask['subtask']

    # Map subtask types to corresponding boolean columns and point percentages
    subtask_mapping = {
        "Start_and_Sit_for_5_mins": 0.5,
        "Complete_the_task": 0.3,
        "Be_attentive": 0.2
    }

    # Toggle completion status for the specified subtask type
    if subtask_type in subtask_mapping:
        subtask['completed'] = not subtask['completed']
        completed_status = subtask['completed']

        # Log points for completed or uncompleted subtasks
        log_task_completion(task['task'], completed_status)

        # If the subtask is "Be_attentive", handle slider updates
        if subtask_type == "Be_attentive" and slider_var:
            try:
                slider_value = int(slider_var.get())
                subtask['slider_val'] = slider_value
                print(f"Updated SliderVal for {subtask_type}: {slider_value}")
            except ValueError:
                print("Invalid slider value")

        # Update slider label if applicable
        if slider_label:
            slider_label.config(text=str(slider_var.get()))

        # Ensure all subtasks are marked completed if "Completed" is true
        task["completed"] = all([s['completed'] for s in task['subtasks']])

        # Save task status to ensure consistency
        save_task_status()
        
        # Recalculate total points and analytics if necessary
        calculate_total_points()
        calculate_analytics()
        
        # Set task as started
        task['started'] = True
    else:
        print(f"Invalid subtask type: {subtask_type}")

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
    days_to_check = [
        today,
        (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d'),
        (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d'),
    ]
    # Filter rows for the last three days
    filtered_data = database_analytics_master.loc[database_analytics_master['Date'].isin(days_to_check), 'PS_hrs']
    # Fill missing values with 0.0
    ps_values = filtered_data.fillna(0.0)
    # Sum up the PS_hrs for the last three days
    ps_sum = ps_values.sum()
    # Debugging: Print the filtered data and calculated sum
    print(f"PS HRS of last 2 days:\n{ps_values}")
    print(f"Sum of PS HRS for last 2 days: {ps_sum}")    
    # Calculate remaining problem-solving hours
    problem_solving_rem = 6 - ps_sum    
    return problem_solving_rem


def Respect_Calculation():
    global database_analytics_master, problem_solving_rem_label, retention_stk_label, discipline_label
    today = datetime.now().strftime('%Y-%m-%d')
    days_to_check = [today, (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d'),
                     (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d')]
    ps_sum = database_analytics_master.loc[database_analytics_master['Date'].isin(days_to_check), 'PS_hrs'].sum()
    discipline = database_analytics_master.loc[database_analytics_master['Date'] == today, 'Discipline'].iloc[0] if not database_analytics_master.loc[database_analytics_master['Date'] == today, 'Discipline'].empty else 0
    retention_stk = database_analytics_master['Reten_Streak'].iloc[-1] if not database_analytics_master.empty else 0
    Respect_today= (discipline**(1/2))*(ps_sum**(1/2))*(retention_stk**(1/2))
    print(f"Discipline: {discipline:.2f}, PS_hrs: {ps_sum:.2f}, Reten_Streak: {retention_stk:.2f}")
    return Respect_today
def calculate_analytics():
    global database_analytics_master, alertness_label, problem_solving_rem_label, retention_stk_label

    today = datetime.now().strftime('%Y-%m-%d')
    yesterday = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')

    # Ensure SliderVal is not NaN and convert to integer
    database_tasks_daily['SliderVal'] = database_tasks_daily['SliderVal'].fillna(0).astype(int)

    # Fetch yesterday's alertness
    yesterday_data = database_analytics_master.loc[database_analytics_master['Date'] == yesterday, 'Alertness']
    alertness_yesterday = yesterday_data.iloc[0] if not yesterday_data.empty else 0

    # Fetch yesterday's discipline value from FL_analytics_master
    disc_yesterday_discipline = database_analytics_master.loc[database_analytics_master['Date'] == yesterday, 'Discipline']
    Discipline_yesterday = disc_yesterday_discipline.iloc[0] if not disc_yesterday_discipline.empty else 0
    
    # Calculate today's alertness
    attentiveness_scored = 0
    attentiveness_total = 0
    Discipline_pts_scored = 0
    Discipline_pts_total = 0



    print(database_tasks_daily)

    for _, row in database_tasks_daily.iterrows():
        # Use the new boolean columns to determine completion status for "Be attentive"
        if row["Endtime"] >= current_time:
            print(f"Skipping task {row['Task']} as they in future.")
            continue
        if True:
            attentiveness_scored += row["SliderVal"]
            attentiveness_total += row["Points"]*0.2  # Total beattentive points are now used
            print(f"added points for task {row['Task']} with points {row['Points']}")
            Discipline_pts_total += row["Points"]*0.5
        if row["Start_and_Sit_for_5_mins"]:
            Discipline_pts_scored+= row["Points"]*0.5
    # Calculate today's alertness score
    alertness_today = (attentiveness_scored / attentiveness_total * 100) if attentiveness_total > 0 else 0

    # Weighted average with yesterday's alertness
    alertness = (0.15 * alertness_yesterday) + (0.85 * alertness_today)

    #Calculate today's discipline score
    Discipline_today = (Discipline_pts_scored / Discipline_pts_total * 100) if Discipline_pts_total > 0 else 0

    # Weighted average with yesterday's discipline
    Discipline_wt_avg = (0.05 * Discipline_yesterday) + (0.95 * Discipline_today)

    # PS_hrs for today
    ps_today = calculate_ps_today()  # Function to compute problem-solving hours from tasks

    # Update `FL_analytics_master`
    if today in database_analytics_master['Date'].values:
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'Discipline'] = Discipline_wt_avg
    else:
        new_row = {'Date': today, 'Discipline': Discipline_wt_avg, 'Discipline_day': Discipline_wt_avg}
        database_analytics_master = pd.concat([database_analytics_master, pd.DataFrame([new_row])], ignore_index=True)

    # Save changes to FL_analytics_master.csv
    database_analytics_master.to_csv("FL_analytics_master.csv", index=False)

    # Update discipline label in the GUI
    if 'discipline_label' in globals():
        discipline_label.config(text=f"Discipline: {Discipline_wt_avg:.2f}")
    else:
        print("Discipline label not initialized.")
    Respect_today = Respect_Calculation()
    if 'respect_label' in globals():
        respect_label.config(text=f"Aura: {Respect_today:.2f}")
    else:
        print("Discipline label not initialized.")
    print(f"Discipline_day: {Discipline_wt_avg:.2f}, Discipline: {Discipline_wt_avg:.2f}")

    # Save analytics to file
    database_analytics_master.to_csv("FL_analytics_master.csv", index=False)

    # Calculate problem-solving hours remaining
    problem_solving_rem = calculate_ps_rem()

    # Update UI labels
    if 'alertness_label' in globals():
        alertness_label.config(text=f"Attention Score: {alertness:.1f}")
    if 'problem_solving_rem_label' in globals():
        problem_solving_rem_label.config(text=f"PS hrs rem: {problem_solving_rem:.1f}")
    if 'retention_stk_label' in globals():
        retention_stk_label.config(text=f"Retention Stk: {database_analytics_master['Reten_Streak'].iloc[-1]}")

       # Update or add today's analytics data
    if today in database_analytics_master['Date'].values:
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'Alertness'] = alertness
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'PS_hrs'] = ps_today
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'Discipline'] = Discipline_today
        database_analytics_master.loc[database_analytics_master['Date'] == today, 'Aura'] = Respect_today
        # Retention streak logic: increment if date is different
        last_date = database_analytics_master['Date'].iloc[-1] if not database_analytics_master.empty else None
        if last_date != today:
            database_analytics_master.loc[database_analytics_master['Date'] == today, 'Reten_Streak'] = database_analytics_master['Reten_Streak'].iloc[-1] + 1 if not database_analytics_master.empty else 1
    else:
        reten_streak = database_analytics_master['Reten_Streak'].iloc[-1] + 1 if not database_analytics_master.empty else 1
        new_row = {'Date': today, 'Alertness': alertness, 'PS_hrs': ps_today, 'Happiness': 0,
                   'Discipline': Discipline_today, 'Aura': Respect_today, 'Aura_ile': 0, 'Reten_Streak': reten_streak, 'F_ile_day': 0}
        database_analytics_master = pd.concat([database_analytics_master, pd.DataFrame([new_row])], ignore_index=True)

    # Print debug information
    print(database_tasks_daily[['Start_and_Sit_for_5_mins', 'Complete_the_task', 'Be_attentive', 'SliderVal', 'Points']])
    print(database_analytics_master[['Date', 'Alertness', 'PS_hrs', 'Reten_Streak']])
    print(f"Attentiveness_scored: {attentiveness_scored}, Attentiveness_total: {attentiveness_total}, alertness_today: {alertness_today}")
def main():
    global root, points_label, scrollable_frame, canvas, alertness_label, tasks, problem_solving_rem_label, retention_stk_label, discipline_label, respect_label, council_response_widget, icon_label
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

        # Use the class_var for the task (initialize or reuse existing one)
        if "class_var" not in task:
            task["class_var"] = tk.StringVar(value=task.get("Class", "Unspecified"))
        class_var = task["class_var"]

        task_label = ttk.Label(task_frame, text=f"{task['time']} - {task['task']} ({task['points']} pts)", font=("Montserrat", font_size))
        task_label.pack(side="left")

        # Populate dropdown with class_var for the task
        classes = sorted(TASK_CLASSES.keys())
        print(f"Populating dropdown for task '{task['task']}' with classes: {classes} (Current Value: {class_var.get()})")
        class_dropdown = ttk.Combobox(task_frame, textvariable=class_var, values=classes, state="readonly")
        class_dropdown.pack(side="right", padx=10)

        # Bind the event for dropdown selection
        def update_class_color(event):
            selected_class = class_var.get()
            color = TASK_CLASSES.get(selected_class, "#000000")
            task_label.config(foreground=color)

            # Ensure database_tasks_daily is updated
            for index, row in database_tasks_daily.iterrows():
                if row["Task"] == task["task"]:
                    database_tasks_daily.at[index, "Class"] = selected_class
                    break

            save_task_status()  # Save the change

        class_dropdown.bind("<<ComboboxSelected>>", update_class_color)

        if class_var.get() == "Academics_Selfstudy":
            # Check if 'ps_var' in the task is a DoubleVar or numeric value
            if isinstance(task.get("ps_var"), tk.DoubleVar):
                # If already a DoubleVar, use its value
                ps_var = task["ps_var"]
            else:
                # Otherwise, initialize it with the numeric value
                ps_var = tk.DoubleVar(value=float(task.get("ps_var", 0.0)))  # Ensure numeric initialization

            ps_input = ttk.Spinbox(
                task_frame,
                from_=0.0, to=10.0,  # Define range for spinbox
                increment=0.1,       # Step size for spinbox
                textvariable=ps_var, # Bind the DoubleVar to the spinbox
                width=5
            )
            ps_input.pack(side="right")
            
            # Store the DoubleVar back in the task
            task['ps_var'] = ps_var

            # Callback function to update the task and dataframe when ps_var changes
            def update_ps_var(*args):
                try:
                    new_value = ps_var.get()  # Get the float value of ps_var
                    task['ps_var'] = new_value  # Update task dictionary
                    for index, row in database_tasks_daily.iterrows():
                        if row["Task"] == task["task"]:
                            database_tasks_daily.at[index, "PS_var"] = new_value
                            break
                    save_task_status()  # Save the changes persistently
                except tk.TclError as e:
                    print(f"Error updating ps_var: {e}")

            # Attach the callback to the DoubleVar
            ps_var.trace_add("write", update_ps_var)

            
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
            if subtask['subtask'] == "Be_attentive":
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
    analytics_frame = ttk.Frame(paned_window)
    paned_window.add(analytics_frame, weight=0)

    # Add widgets using grid layout
    clock_label = ttk.Label(analytics_frame, font=("Montserrat", font_size + 18))
    clock_label.grid(row=0, column=1, columnspan=2, sticky="ne", padx=10, pady=10)

    alertness_label = ttk.Label(analytics_frame, text="Problem_solving_hrs_rem: 0.00", font=("Montserrat", font_size))
    alertness_label.grid(row=1, column=1, columnspan=2, sticky="ne", padx=10, pady=10)

    problem_solving_rem_label = ttk.Label(analytics_frame, text="Problem_solving_hrs_rem: 0.00", font=("Montserrat", font_size))
    problem_solving_rem_label.grid(row=2, column=1, columnspan=2, sticky="ne", padx=10, pady=10)

    retention_stk_label = ttk.Label(analytics_frame, text="Retention Stk: 0", font=("Montserrat", font_size))
    retention_stk_label.grid(row=3, column=1, columnspan=2, sticky="ne", padx=10, pady=10)

    discipline_label = ttk.Label(analytics_frame, text="Discipline: 0.00", font=("Montserrat", font_size))
    discipline_label.grid(row=4, column=1, columnspan=2, sticky="ne", padx=10, pady=10)

    respect_label = ttk.Label(analytics_frame, text="Aura: 0.00", font=("Montserrat", font_size))
    respect_label.grid(row=5, column=1, columnspan=2, sticky="ne", padx=10, pady=10)

    # Add an icon label to the left of the other labels, spanning 3 rows
    icon_label = ttk.Label(analytics_frame, image=PhotoImage(file="/media/abhi/New Volume/git_local/The Council/The_Council_images/Icons/Anya_icon.png"))  # Replace 'None' with a loaded image if applicable
    icon_label.grid(row=0, column=0, rowspan=6, sticky="n", padx=10, pady=5)  # Align vertically with the labels

    # Add the council_response_widget just below the labels
    council_response_widget = tk.Text(
        analytics_frame,
        wrap=tk.WORD,  # Enable word wrapping
        height=10,     # Adjust as needed
        font=("Montserrat", 12),
        bg="#f4f4f4",
        relief="flat",
        state=tk.NORMAL  # Make it editable initially for inserting text
    )
    council_response_widget.grid(row=6, column=0, columnspan=3, sticky="nsew", padx=10, pady=10)

    # Make the rows and columns expandable
    analytics_frame.columnconfigure(0, weight=0)  # Icon column is fixed
    analytics_frame.columnconfigure(1, weight=1)  # Labels take up remaining space
    analytics_frame.columnconfigure(2, weight=1)
    analytics_frame.rowconfigure(6, weight=1)  # Allow the text widget to expand
    analytics_frame.config(borderwidth=2, relief="solid")

    def periodic_update():
        update_council_response(council_response_widget)
        root.after(3000, periodic_update)
    periodic_update()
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
    root.protocol("WM_DELETE_WINDOW", on_exit)
    atexit.register(on_exit)  # Trigger on unexpected exits
    print("Headers in database_tasks_daily:", list(database_tasks_daily.columns))
    root.mainloop()
exited = False

def on_exit():
    global exited
    if not exited:
        exited = True
        if council_process.is_alive():
            council_process.terminate()
            council_process.join()
        print("FLxCouncil process terminated.")
        root.destroy()  # Properly close the GUI

def parse_and_insert_text(widget, text):
    """
    Parses text for **bold** and *italic* formatting and inserts into the Text widget.
    """
    import re

    # Regex to match **bold** and *italic* patterns
    bold_pattern = r"\*\*(.+?)\*\*"
    italic_pattern = r"\*(.+?)\*"

    # Start inserting text into the widget
    pos = 0
    for match in re.finditer(f"{bold_pattern}|{italic_pattern}", text):
        start, end = match.span()
        tag = "bold" if match.group(1) else "italic"

        # Insert normal text before the match
        widget.insert(tk.END, text[pos:start])

        # Insert formatted text
        widget.insert(tk.END, match.group(1) or match.group(2), tag)

        pos = end

    # Insert any remaining text
    widget.insert(tk.END, text[pos:])

    # Apply tags for bold and italic
    widget.tag_configure("bold", font=("Montserrat", 12, "bold"))
    widget.tag_configure("italic", font=("Montserrat", 12, "italic"))
root = tk.Tk()
Freya_img=PhotoImage(file="/media/abhi/New Volume/git_local/The Council/The_Council_images/Icons/Freya_icon.png")
Albedo_img=PhotoImage(file="/media/abhi/New Volume/git_local/The Council/The_Council_images/Icons/Albedo_icon.png")
Anya_img=PhotoImage(file="/media/abhi/New Volume/git_local/The Council/The_Council_images/Icons/Anya_icon.png")

def update_icon_based_on_response(latest_response):
    if "Freya" in latest_response:
        image_to_display = Freya_img
    elif "Albedo" in latest_response:
        image_to_display = Albedo_img
    else:
        image_to_display = Anya_img
        
    icon_label.config(image=image_to_display)
    
def save_chat_history(latest_response):
    history_data = latest_response
    # Assuming Council_Hist is a valid file path as a string
    with open("FLxCouncil_hist.txt", 'a') as f:  # Use 'a' mode to append data
        f.write(history_data + '\n')  # Append plain text data with a newline
    print("History Appended!")


# Hardcoded Chat History file path
Council_Hist = '/media/abhi/New Volume/git_local/FLxCouncil_hist.txt'

# Function to fetch the last response from the shared file
def update_council_response(council_response_widget):
    try:
        if not response_queue.empty():
            latest_response = response_queue.get()
            save_chat_history(latest_response)
            council_response_widget.delete("1.0", tk.END)
            parse_and_insert_text(council_response_widget, latest_response)
            update_icon_based_on_response(latest_response)
            

    except Exception as e:
        council_response_widget.delete("1.0", tk.END)
        council_response_widget.insert("1.0", f"Error: {e}")
    

def notification_scheduler(temp_file_path):
    while True:
        # Use os.system to run task_notifier.py with the temp file path
        command = f"python task_notifier.py {temp_file_path}"
        os.system(command)
        time.sleep(60)

    
    # Add notification scheduler
    temp_file_path = write_tasks_to_temp_file()
    notification_thread = threading.Thread(target=notification_scheduler, args=(temp_file_path,), daemon=True)
    notification_thread.start()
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

    # Schedule initial notifications
    schedule_initial_notifications()

##NOTIFICATION SYSTEM

scheduled_notifications = {}  # Keeps track of notification IDs by task name

def notify_user(task_name, is_recurring=False):
    """Send a desktop notification to the user."""
    type_of_notification = "Reminder" if is_recurring else "Start Task"
    command = f'notify-send "{type_of_notification}: {task_name}"'
    return command

def schedule_notification(task, delay=0):
    """Schedule a notification for a task."""
    def notify():
        # Check if the task has been marked as started
        task_row = database_tasks_daily.loc[database_tasks_daily['Task'] == task['task']]
        if not task_row.empty and task_row.iloc[0]["Start_and_Sit_for_5_mins"]:
            print(f"Task '{task['task']}' marked as started. Stopping reminders.")
            stop_notifications(task['task'])  # Stop notifications for this task
            return

        # Notify user and schedule the next reminder
        print(f"Reminder notification case detected for task: {task['task']}")
        command = notify_user(task['task'], is_recurring=True)
        os.system(command)
        notification_id = root.after(7 * 60 * 1000, notify)  # Schedule next reminder in 7 minutes
        scheduled_notifications[task['task']] = notification_id

    # Schedule the initial notification after the given delay
    print(f"Initial notification scheduled for task: {task['task']}, delay: {delay} milliseconds")
    notification_id = root.after(delay, notify)
    scheduled_notifications[task['task']] = notification_id

def schedule_initial_notifications():
    """Schedule notifications for the current task list."""
    global tasks
    print("schedule_initial_notifications function called")
    for task in tasks:
        task_start_time = datetime.strptime(task['time'].split(' - ')[0].strip(), "%H:%M").time()
        now = datetime.now()
        task_datetime = datetime.combine(now.date(), task_start_time)
        delay = int((task_datetime - now).total_seconds() * 1000)

        if delay > 0:
            schedule_notification(task, delay=delay)
            print(f"Task: {task['task']}, delay: {delay} milliseconds")

def stop_notifications(task_name=None):
    """Stop notifications for a specific task or all tasks."""
    if task_name:
        if task_name in scheduled_notifications:
            root.after_cancel(scheduled_notifications[task_name])
            del scheduled_notifications[task_name]
            print(f"Notifications stopped for task: {task_name}")
    else:
        # Stop notifications for all tasks
        for notification_id in scheduled_notifications.values():
            root.after_cancel(notification_id)
        scheduled_notifications.clear()
        print("All notifications stopped.")

def load_new_tasks(task_list):
    """Load a new set of tasks, clearing old notifications."""
    global tasks
    # Replace the current task list with the new one
    tasks = task_list

    # Clear notifications for old tasks
    stop_notifications()

    # Schedule notifications for new tasks
    schedule_initial_notifications()

def generate_task_id(task):
    """Create a unique identifier for the task."""
    task_info = f"{task['task']}-{task['time']}"
    return sha256(task_info.encode()).hexdigest()

def is_task_outdated(task):
    """Check if a task is outdated."""
    current_task_ids = {generate_task_id(t) for t in tasks}
    return generate_task_id(task) not in current_task_ids

def write_tasks_to_temp_file():
    """Write tasks to a temporary JSON file."""
    global tasks
    temp_file_path = "temp_tasks.json"
    def convert_to_serializable(obj):
        if isinstance(obj, dict):
            return {k: convert_to_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [convert_to_serializable(item) for item in obj]
        elif isinstance(obj, tk.IntVar):
            return obj.get()
        else:
            return obj
    
    tasks_copy = convert_to_serializable(tasks)
    
    with open(temp_file_path, "w") as f:
        json.dump(tasks_copy, f)
    return temp_file_path
def load_tasks_from_file():
    global tasks
    file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if not file_path:
        return

    # Read and parse the file
    new_tasks = pd.read_csv(file_path).to_dict('records')
    load_new_tasks(new_tasks)

if __name__ == "__main__":
    main()


