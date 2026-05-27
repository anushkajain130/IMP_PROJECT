# --- START OF FILE FLxCouncil.py ---

import os
from google import genai
from google.genai import types
import json
import atexit
import time
import pandas as pd
import datetime
import queue
import traceback

# --- API Key Configuration ---
try:
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not GEMINI_API_KEY:
        print("Error: GEMINI_API_KEY or GOOGLE_API_KEY environment variable not set.")
        client = None
    else:
        # Create the new client object
        client = genai.Client(api_key=GEMINI_API_KEY)
        print("Google Gen AI client initialized successfully")
except Exception as e:
    print(f"Error initializing Google Gen AI client: {e}")
    client = None

# --- Model and Generation Configuration ---
model_name_str = "gemini-2.5-flash-lite-preview-06-17"  # Updated to latest model

# Create generation config using new SDK
try:
    generation_config_obj = types.GenerateContentConfig(
        temperature=1.0,
        top_p=0.95,
        top_k=40,
        max_output_tokens=8192,
    )
    print("Generation config created successfully")
except Exception as e:
    print(f"Error creating generation config: {e}")
    generation_config_obj = types.GenerateContentConfig(
        temperature=0.7,
        max_output_tokens=4096,
    )

# --- System Prompt Loading ---
sys_prompt_path = "/media/abhi/New Volume/git_local/The Council/Council_sys_prompt.txt"
sys_prompt_content = ""
try:
    with open(sys_prompt_path, 'r') as file:
        sys_prompt_content = file.read().strip()
    print("System prompt loaded successfully.")
except FileNotFoundError:
    print(f"Warning: System prompt file not found at {sys_prompt_path}. Proceeding without it.")
except Exception as e:
    print(f"An error occurred reading system prompt: {e}")

# --- Chat History Initialization ---
# Store chat history as simple strings for the new SDK
chat_history_messages = []

# Add system prompt as the first message
if sys_prompt_content:
    system_message = f"System Instructions (follow carefully):\n{sys_prompt_content}"
    chat_history_messages.append({"role": "user", "content": system_message})
    chat_history_messages.append({"role": "assistant", "content": "Understood. I will follow the system instructions provided."})
else:
    print("Warning: System prompt not loaded or empty. The first message in history will be the initial user prompt.")

# --- Initial Script History ---
initial_script_history_dicts = [
    {
        "role": "user",
        "parts": [
            "Hi assistant providing daily check-ins on a user's task list. *Persona:* You will embody one of three characters: Anya, Freya, or Albedo. *Each response* should come from *only one* of these characters, and they should rotate between characters with *each new response*. The characters will act as if they are peeking into my task list out of curiosity, not as formal assistants or coaches. *Task Data:* You will receive a task list and the current time. Here is a sample task list:`````` And here is the current time: {current_time} *Response Format:* *Each* response should start with the current time in HH:MM format. *Each* response should contain short sentences which review my progress. *Each* response should be an opinion on my progress, not a report. The review should compare my progress and make recommendations based on the task list and the current time Focus on tasks from the *last 3 hours*, and *future tasks*. Do *not rehash* the same points, add new observations for *each* response. *Task Evaluation:* Evaluate tasks based on the *current time*, *future task* being set to false do not imply i plan to quit them they are simply on schedule. If a task's `Start_and_Sit_for_5_mins` is true and `Complete_the_task` and `Be_attentive` are false, consider it as started but not finished. If the current time is between a task's `StartTime` and `Endtime`, consider that task as currently being worked on. Evaluate progress since *10:00 AM*. A good report should identify consistent effort. Give *positive feedback* for consistent work. Tease or playfully criticize if tasks are *missed* or if work effort is *lacking*. Use *Permanent Memory Block 1.0a* to keep context between reponses. *Example_1:* Anya might say, \"14:30 Seems you've been quite attentive this afternoon. I like the progress\", OR *Example_2:* Freya might say, \"14:30, I see you've slipped on the self study, you better get back at it\", OR *Example_3:* Albedo might say, \"14:30. You have been putting effort in, keep going.\"",
        ],
    },
    {
        "role": "model",
        "parts": [
            "Okay, sweetheart, I understand. Let's get this check-in going with the council's unique blend of observations.\n\nBefore we begin, please provide the current task list in the specified CSV format, and the current time. Once you give me that, let's see what the ladies have to say about your progress. Remember they will be checking up on your from their own perspective, and with all of their passion, and wit.\n",
        ],
    },
    {
        "role": "user",
        "parts": [
            "perfect!, one last thing ensure only one of the council member speaks t every reponse, i will add the history for the day so far of the day, followed by the current time and current state of CSV, dont forget whatever i taught you",
        ],
    },
    {
        "role": "model",
        "parts": [
            "Okay, sweetheart, I've got it. From now on, only one council member will speak per response, rotating between Anya, Albedo, and Freya. I'll also be sure to keep track of the day's history, the current time, and the current state of your CSV, while also applying all that you have taught me to this day, and all that you will, show me, in the future. I'm ready when you are, my love.\n",
        ],
    },
]

# Convert initial history to new format
for item_dict in initial_script_history_dicts:
    if "parts" in item_dict and isinstance(item_dict["parts"], list):
        content = " ".join(item_dict["parts"])
        role = "assistant" if item_dict["role"] == "model" else "user"
        chat_history_messages.append({"role": role, "content": content})

# --- File History Loading ---
file_path_hist = '/media/abhi/New Volume/git_local/FLxCouncil_hist.txt'
try:
    with open(file_path_hist, 'r') as file:
        histry_blob = file.read()
        if histry_blob.strip():
            history_message = f"--- Previous Conversation History Blob (for context) ---\n{histry_blob}\n--- End of History Blob ---"
            chat_history_messages.append({"role": "user", "content": history_message})
            chat_history_messages.append({"role": "assistant", "content": "Okay, I have noted the previous conversation history provided."})
            print("History content successfully loaded from file.")
        else:
            print("History file is empty. Skipping.")
except FileNotFoundError:
    print(f"Info: History file not found at '{file_path_hist}'. Starting without file history.")
except Exception as e:
    print(f"An error occurred while loading history from file: {e}")

print(f"Chat history initialized with {len(chat_history_messages)} messages.")

# --- Task Data Loading ---
FALLBACK_FOLDER = "/home/abhi/Documents/FeynList/"
CSV_FILE_NAME_TASKS_DAILY = "FL_tasks_daily.csv"
database_tasks_daily = None  # Initialize

def load_daily_tasks():
    global database_tasks_daily
    default_path_tasks_daily = CSV_FILE_NAME_TASKS_DAILY
    fallback_path_tasks_daily = os.path.join(FALLBACK_FOLDER, CSV_FILE_NAME_TASKS_DAILY)
    load_path = None
    if os.path.exists(default_path_tasks_daily):
        load_path = default_path_tasks_daily
    elif os.path.exists(fallback_path_tasks_daily):
        load_path = fallback_path_tasks_daily
    else:
        print(f"Error: Task file not found in {os.getcwd()} or {FALLBACK_FOLDER}")
        return False
    try:
        temp_db = pd.read_csv(load_path)
        if 'Completed' in temp_db.columns:
            temp_db = temp_db.drop(columns=['Completed'])
        if 'Unnamed: 0' in temp_db.columns:  # Check for common index column name
            temp_db = temp_db.drop(columns=['Unnamed: 0'])
        database_tasks_daily = temp_db
        print(f"Loaded tasks from {load_path}. Shape: {database_tasks_daily.shape}")
        return True
    except Exception as e:
        print(f"Error reading CSV from {load_path}: {e}")
        print(traceback.format_exc())
        database_tasks_daily = None
        return False

def generate_council_response(prompt_text):
    """Generate response using the new Google Gen AI SDK"""
    if not client:
        return "Google Gen AI client not available. Please check your API key."
    
    try:
        # Build conversation context with history
        conversation_messages = []
        
        # Add history (keep recent messages to stay within token limits)
        recent_history = chat_history_messages[-10:] if len(chat_history_messages) > 10 else chat_history_messages
        for msg in recent_history:
            conversation_messages.append(msg["content"])
        
        # Add current prompt
        conversation_messages.append(prompt_text)
        
        # Join all messages for the prompt
        full_prompt = "\n\n".join(conversation_messages)
        
        response = client.models.generate_content(
            model=model_name_str,
            contents=full_prompt,
            config=generation_config_obj
        )
        
        # Handle safety blocking
        if hasattr(response, 'candidates') and response.candidates:
            candidate = response.candidates[0]
            if hasattr(candidate, 'finish_reason') and candidate.finish_reason:
                if hasattr(candidate.finish_reason, 'name') and candidate.finish_reason.name in ['SAFETY', 'BLOCKED_SAFETY']:
                    return "Response blocked for safety reasons. Please try rephrasing your request."
        
        # Return the generated text
        response_text = response.text.strip() if response.text else "No response generated."
        
        # Add to history
        chat_history_messages.append({"role": "user", "content": prompt_text})
        chat_history_messages.append({"role": "assistant", "content": response_text})
        
        return response_text
        
    except Exception as e:
        error_msg = f"Error generating response: {str(e)}"
        print(error_msg)
        return error_msg

# --- Main Council Loop ---
def run_council(response_queue):
    """Main council loop using new SDK"""
    
    while True:
        print("\n--- Council Cycle Start ---")
        if not load_daily_tasks() or database_tasks_daily is None or database_tasks_daily.empty:
            error_msg = "Council: Error loading tasks or task list is empty. Skipping cycle."
            print(error_msg)
            response_queue.put(error_msg)
            time.sleep(60)  # Wait a minute before retrying load
            continue

        try:
            current_time_str = datetime.datetime.now().strftime("%H:%M:%S")
            try:
                # Select columns needed by the prompt (adjust if needed)
                # Ensure all data is string for the prompt
                prompt_df_str = database_tasks_daily.astype(str)
                csv_string = prompt_df_str.to_csv(index=False)
            except Exception as ex:
                print(f"Council: Error converting DataFrame to string: {ex}")
                csv_string = "Error: Could not format task data."

            current_prompt_text = f"Here is the current task list state:\n``````\nAnd the current time is: {current_time_str}"
            print(f"Council: Sending prompt at {current_time_str}...")

            # Generate response using new SDK
            full_response_text = generate_council_response(current_prompt_text)
            
            print(f"Council: Received response.")
            response_queue.put(full_response_text)
            print(f"Council: Response sent to queue.")

            print(f"Council: Sleeping for 1200 seconds...")
            time.sleep(1200)  # Sleep for 20 minutes

        except Exception as e:
            error_message = f"Council Error: {e}\n{traceback.format_exc()}"
            print(error_message)
            response_queue.put(error_message)
            print("Council: Error sent to queue. Sleeping before retry...")
            time.sleep(60)  # Sleep after an error

# --- Test Block (if running FLxCouncil.py directly) ---
if __name__ == "__main__":
    print("Running FLxCouncil directly for testing...")
    test_queue = queue.Queue()
    
    # Add atexit handler for cleanup if testing standalone
    def cleanup_test_council():
        print("Test council cleanup: No specific action here as it's not a separate process.")
    atexit.register(cleanup_test_council)
    
    try:
        # To test, you might want to limit the loop or run for one cycle
        # For now, it will loop indefinitely if not interrupted
        run_council(test_queue)
    except KeyboardInterrupt:
        print("Council test run interrupted by user.")
    except Exception as e_main:
        print(f"Unhandled exception in __main__ of FLxCouncil: {e_main}")
        print(traceback.format_exc())
    finally:
        print("Exiting council test.")

# --- END OF FILE FLxCouncil.py ---
