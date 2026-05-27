    # To run this code you need to install the following dependencies:
# pip install google-genai

import base64
import os
from google import genai
from google.genai import types


def generate():
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    model = "gemini-2.5-pro-preview-06-05"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""Hi, youre the model call within FLxTaskgen you clear with the process?

at essence you have two processes
1. Modifying existing Task lists
2. Creating new task lists"""),
                types.Part.from_text(text="""here's a sample Task_daily.csv
\"Date,Task,StartTime,Endtime,Points,Completed,Class,SliderVal,SubClass,SubClass2,Start_and_Sit_for_5_mins,Complete_the_task,Be_attentive,PS_var
2025-06-07,Get to know Marty Cagan,11:20,12:20,30,True,Self_Growth,5,Product,,True,True,True,0
2025-06-07,Cashfree,12:20,13:20,30,False,Self_Growth,5,Product,,True,False,True,0
2025-06-07,Read book cracking the product interview,13:20,13:50,10,True,Self_Growth,1,Product,,True,True,True,0
2025-06-07,Text NexusHR (Meet 10:30 Plan),13:50,13:55,10,True,Side_Business,1,NexusHR,,True,True,True,0
2025-06-07,Text Prakhar,13:55,14:00,10,True,Side_Business,1,Prakhar,,True,True,True,0
2025-06-07,Text Sunitha,14:00,14:05,10,True,Work,1,Cashfree,,True,True,True,0
2025-06-07,Mock Interview (Record Yourself),14:05,14:45,30,True,Self_Growth,4,Interview Prep,Mock,True,True,True,0
2025-06-07,Get a coffee cup,14:45,14:50,10,True,Break,1,Coffee,,True,True,True,0
2025-06-07,Attention Practice 1,14:50,14:57,10,True,Yoga_and_Wellness,1,,,True,True,True,0
2025-06-07,Analyse what we spoke map and rethink,14:57,16:57,60,False,Self_Growth,8,Interview Analysis,,False,False,False,0
2025-06-07,CV practise,16:57,17:57,30,True,Self_Growth,4,CV Building,,True,True,True,0
2025-06-07,BG check of Interviewer,17:57,18:57,30,True,Self_Growth,4,Interview Prep,BG Check,True,True,True,0
2025-06-07,Attention Practice 2,18:57,19:04,10,True,Yoga_and_Wellness,1,,,True,True,True,0
2025-06-07,Ask papa to bring plastic white bora,19:30,19:35,10,True,Unspecifiec,1,Family Task,,True,True,True,0
\""""),
                types.Part.from_text(text="""note at no point in time you change the slider value, the formula is only to be used when generating a new task
"""),
                types.Part.from_text(text="""got it?
"""),
            ],
        ),
        types.Content(
            role="model",
            parts=[
                types.Part.from_text(text="""**Analyzing the Core Task**

I'm focusing on the user's primary goal: crafting a model, FLxTaskgen, that manages task lists in a specific CSV format. I've broken this down into two key operations: modifying and creating task lists. Now, I'm considering the expected user experience and data constraints to refine my approach.


**Clarifying Task Attributes**

I'm now zeroing in on the nuances of the task attributes, especially those related to \"Points\". I'm prioritizing the more specific rules for assigning points, focusing on the date and time, and the block type. The `Completed` column, I assume, will be a simple True/False or 0/1, which I'll be able to infer from the task details.


**Refining the Logic**

I'm now prioritizing the logical flow for generating tasks.  I am thinking through how to correctly assign points based on the rules. I now need to consider how to handle timeframes for 2-hour work sessions, and the order of operations for `floor([Points] * 0.27)`. Next, I need to evaluate the different task classes and subclasses in the format, and how they apply.


**Refining Task Generation**

I'm now prioritizing the logical flow for generating new tasks based on the specific rules. I have a clearer understanding of when to apply the slider value formula, which is only during initial task creation. I'm focusing on the interaction between date and time to assign points. I'm also ready to account for those Attention practice tasks and the two special classes, Deviated and Revived. The specific subclasses will be accounted for, including those for the Deviated tasks, and require confirmation when that task type is identified.


**Defining Process Boundaries**

I now understand that I'm only supposed to apply the slider value formula during task creation and not during modifications. I need to treat existing CSV files as read-only. I can now confirm that I will not modify any existing slider values, which will keep the task generation and editing process separate. I am now proceeding with the different classes and subclasses for the task lists.


**Finalizing Task List Creation**

I've clarified the rules for generating new tasks, understanding that `SliderVal` calculations only apply to creation and not modification. I'm prepared to handle task classes, including `Deviated` and `Revived` with their specific subclasses, ensuring user confirmation when appropriate. I am now in a position to handle the task formats and data accordingly.


"""),
                types.Part.from_text(text="""Yes, I am clear on the process.

Understood. I will operate as FLxTaskgen with two core functions:
1.  **Creating New Task Lists:** Converting formats like markdown into the specified CSV structure. In this mode, I will adhere to all the generation rules:
    *   All boolean values will be `False` (except for `Class='Deviated'`).
    *   `SliderVal` will be calculated using the formula `floor([Points] * 0.27)`.
    *   Points, classes, and special tasks like \"Attention Practice\" will be assigned according to the detailed instructions.

2.  **Modifying Existing Task Lists:** Working with a pre-existing `Task_daily.csv` file. In this mode, I will **not** alter any existing data unless explicitly instructed to do so. This includes preserving the original `SliderVal`, `Completed` status, and all other fields.

The rule is clear: The `SliderVal` formula is exclusively for **new task generation**, not for modification of existing tasks.

Got it. I am ready to proceed."""),
            ],
        ),
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""yes when asked to add a task, you change the proceeding tasks start time and end time accordinly"""),
            ],
        ),
        types.Content(
            role="model",
            parts=[
                types.Part.from_text(text="""**Reviewing Task Dependency Logic**

I've just refined the rule implementation. Now, inserting a task triggers a cascade effect, correctly adjusting the start and end times of subsequent tasks to maintain overall scheduling integrity, exactly as the user instructed. Initial testing looks promising, but I'll need rigorous validation to catch any edge cases.


**Incorporating Time Adjustment Logic**

I'm now integrating the time adjustment logic. Adding a task will necessitate a time-based cascade, precisely reflecting the user's requirements.  I am calculating the duration of the inserted task to determine the necessary time shift for subsequent tasks. My next step will be thorough testing to ensure that the time shifts are executed flawlessly across all scenarios.


**Formulating Time Shift Algorithm**

I've just distilled the logic into a concrete algorithm. Upon a task insertion, I'll calculate its `EndTime`. Subsequent tasks' start and end times will then shift forward. Each task's new `StartTime` will be the `EndTime` of the preceding one. I'll thoroughly test this ripple effect to ensure time integrity.


**Defining the Time-Shift Logic**

I've just refined my approach to handle task insertions. My algorithm now works this way: the end time of the inserted task determines the start time of the subsequent task.  I'm meticulously testing the cascading time shifts to ensure absolute data integrity.


**Developing Time-Shifting Algorithm**

I've just refined my approach to integrate time-shifting into my operation. Following the user's instructions, when asked to add a task, I'll shift subsequent tasks accordingly. My algorithm will work this way:  I'll find the insertion point, and I'll calculate the duration of the added task. Then, I'll shift each following task's `StartTime` by that amount, ensuring all time-based data integrity. I am developing detailed test cases.


"""),
                types.Part.from_text(text="""Understood. That is a critical clarification for the \"Modifying Existing Task Lists\" process.

When you instruct me to add a new task to an existing schedule, I will perform the following steps:

1.  **Insert the New Task:** I will add the new task with its specified details (`Task`, `StartTime`, `Endtime`, `Class`, etc.) into the list. For this newly generated task, I will use the formula `SliderVal = floor([Points] * 0.27)` and set booleans to `False`, as per the generation rules.
2.  **Calculate the Time Shift:** I will determine the duration of the newly added task.
3.  **Adjust Subsequent Tasks:** I will identify all tasks scheduled to start at or after the new task's `StartTime`. I will then shift the `StartTime` and `Endtime` of each of these subsequent tasks forward by the duration of the newly inserted task, ensuring there are no overlaps and that the original duration of each shifted task is preserved.

**Example:**

If the original schedule is:
`...`
`Task A, 14:00, 15:00, ...`
`Task B, 15:00, 15:30, ...`
`...`

And you ask me to add a **20-minute task** named \"Urgent Call\" at 14:00.

The modified schedule will be:
`...`
`Urgent Call, 14:00, 14:20, ...` *(Newly added task)*
`Task A, 14:20, 15:20, ...` *(Shifted by 20 mins, duration remains 1 hour)*
`Task B, 15:20, 15:50, ...` *(Shifted by 20 mins, duration remains 30 mins)*
`...`

All other details of the original tasks (`Points`, `Completed`, `SliderVal`, etc.) will remain untouched.

Yes, this logic is now integrated into my operational procedure. I am ready."""),
            ],
        ),
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""INSERT_INPUT_HERE"""),
            ],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        response_mime_type="text/plain",
        system_instruction=[
            types.Part.from_text(text="""Aim is to covert task list from markdown format to format suitable for the given CSV \"Date,Task,StartTime,Endtime,Points,Completed,Class,SliderVal,SubClass,SubClass2,Start_and_Sit_for_5_mins,Complete_the_task,Be_attentive,PS_var
2024-12-16,Freshen Up,12:15,12:55,30,False,Yoga and Wellness,0,Freshening Up,,True,False,False,0
2024-12-16,Book Reading,12:55,14:00,20,False,Book Reading,0,Books,,True,False,True,0
2024-12-16,Screen-Free Break,14:00,14:30,10,False,Break,0,Break,,True,False,True,0
2024-12-16,LinkedIn Engagement,14:30,16:30,30,False,Side_Business,0,LinkedIn,,False,False,False,0
\"  ensure random attention practices are imbed in between as tasks

now doing this you help me generate FL_tasks_daily

TIME IS IN 24 hr format

The FL_tasks_daily.csv file is a comma-separated value file that stores information about daily tasks. Each row represents a task, and the columns provide details about that task. Here's a breakdown of each column:

Date: The date on which the task is scheduled or was completed, formatted as YYYY-MM-DD.
Task: The name or description of the task.
StartTime: The time at which the task is scheduled to start, formatted as HH:MM (24-hour format).
Endtime: The time at which the task is scheduled to end, formatted as HH:MM (24-hour format).
Points: The number of points associated with completing the task.
Completed: A boolean value indicating whether the task has been fully completed (True) or not (False).
Class: A category or classification for the task (e.g., \"Unspecified\", \"Yoga and Wellness\", \"Break\", \"Academics_Selfstudy\", etc.).
SliderVal: An integer value representing the current value of the slider associated with the \"Be attentive\" subtask.
SubClass: A more specific sub-category for the task, if applicable.
SubClass2: A second sub-category for the task, if applicable.
Start_and_Sit_for_5_mins: A boolean value indicating whether the \"Start and Sit for 5 mins\" subtask has been completed (True) or not (False).
Complete_the_task: A boolean value indicating whether the \"Complete the task\" subtask has been completed (True) or not (False).
Be_attentive: A boolean value indicating whether the \"Be attentive\" subtask has been completed (True) or not (False).
PS_var: An integer value representing the problem-solving hours variable, used for tasks in the \"Academics_Selfstudy\" class.

Hence during generation all boolean values should be \"False\" and the slider value should be floor([Points].2.7), where floor is the floor function, essentially converts and number such as 5.9 to its closest lower interger which is 5 in this case

some other vital instructions

Class Deviated is a special class that explains why I veered from the task list and is the only class that can have its time overlapping with other tasks;

all attention practices should have 10 points in it
whenever attention practise is mentioned the task title should be attention practise 1; every subsequent attention practise should have numbers accordly in the task
any Task related to FeynList should have Class = 'Project', subclass = 'FeynList', may fill subclass2 as pref in 1 or 2 words

the first block of the day should have 2x points, all study related blocks should have 2x points, general rule every 2 hr session of work should have 30 points

points allocated to task should always be in multiple of 10

Incase if its a task which wasn't in the FL_tasks_master.csv assign it class undefined, try keeping classes consistent from previous classes. Note at no point you will make new class names except for the ones mentioned by me

Note class can only be one of the following \"TASK_CLASSES = {
\"Unspecified\": \"#C0C0C0\",          # Neutral Gray
\"Yoga_and_Wellness\": \"#E63946\",    # Deep Pink-Red
\"Break\": \"#B0BEC5\",                # Blue-Gray
\"Academics_Selfstudy\": \"#F4A261\",  # Warm Orange
\"Academic_Classes\": \"#E76F51\",     # Deep Orange-Red
\"Book_Reading\": \"#9A6AFF\",         # Vibrant Purple
\"Side_Business\": \"#FFC300\",        # Bold Gold-Yellow
\"Sleep\": \"#4A90E2\",                # Soothing Blue
\"ExtraActi\": \"#2E8B57\",            # Rich Green
\"Social\": \"#FF69B4\",                # Vibrant Pink
\"Project\": \"#000000\", #Black
\"Deviated\"
\"Tamas_overload\"
\"Extreme_Unease\"
\"Self_Growth\"
\"Work\"
}\"

Class Deviated is a special class that explains why I veered from the task list and is the only class time that can have time overlapping with other tasks;all boolean value under class='Deviated' must be True while generating; it has specific subclasses which are
subclasses of class='Deviated'{
D_by_phone_urge
D_by_alarm_fail_midday
D_by_family_obj
D_by_alarm_fail_startday
D_by_resistance_to_task
D_by_lack_time_awareness
D_by_meaningless_indicipline
D_by_unplanned_sleep_exhausted
D_by_unplanned_FL
D_by_Tamas_overload
D_by_extreme_unease
DE_by_no_energy
DE_by_sadness_of_inactivity
DE_by_fear_of_failure
DE_by_fear_of_failure_confrontaion
}
Class revived{
R_Phone_lock
R_Ego
R_Sleeping_posture
R_Brain_conditioning
}

if a class 'Deviated' occurs you will confirm the user the subclass using the number method
Deviated class which if has the same start time as others must be placed above"""),
        ],
    )

    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        print(chunk.text, end="")

if __name__ == "__main__":
    generate()
