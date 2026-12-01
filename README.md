# FocusFlow - Smart Pomodoro Study Timer

**Course:** CS 3080 - Python Programming  
**Student:** Tin Nguyen

FocusFlow is a desktop Pomodoro timer made with Python and Tkinter. The goal is to help students focus on one subject or task and keep track of completed study sessions.

## Features

- 25-minute work sessions
- 5-minute short breaks
- 15-minute long break after every 4 work sessions
- Start, Pause, and Reset buttons
- Subject / task input
- Daily Pomodoro goal
- Progress bar
- Completed session and focus-time tracking
- Study history saved to `focus_history.csv`
- Demo Mode for a short live presentation demo

## How to run

1. Make sure Python 3 is installed.
2. Open the project folder in VS Code.
3. Run:

```bash
python3 FocusFlow.py
```

FocusFlow uses Python standard-library modules, so no extra package installation is required on a normal Python installation with Tkinter available.

## Project files

- `FocusFlow.py` - main Python program
- `FocusFlow_Presentation.pptx` - semester project presentation
- `focus_history.csv` - created automatically after a work session is completed

## Demo Mode

Demo Mode changes the timer to short sessions so the Work -> Break behavior can be shown during the class presentation without waiting 25 minutes.
