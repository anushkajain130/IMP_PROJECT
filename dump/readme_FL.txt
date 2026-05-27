run_fl.sh
	Runs the main process useful to assign shortcut to feynlist (Super+F)

FL_workdraft.py - Main process 
	FL_analytics_master.csv - Database
	FL_hrmaster - Database
	FL_tasks_daily.csv - Database where tasklist from Gemini is updated
	FL_tasks_master.csv - Database where tasklist from FL_tasks_daily is stored
	FLxCouncil_hist.txt - saves history of queue retreived from FLxCouncil.py
	task_notifier.py - (Notification purpose) temp file created to save list of current tasks with id 
	temp_tasks.json - (Notification purpose) saves list of current tasks with id
	task_status.txt - saves last saved date of task_status.txt (USELESS SHOULD BE REMOVED)


FLxCouncil.py - Background process     
	FLxCouncil_hist.txt - loads histrory for the council

The Council/The_Council_images
	contains icon of albedo, freya, and anya


