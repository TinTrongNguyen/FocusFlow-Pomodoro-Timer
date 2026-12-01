import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import csv
import os


class PomodoroTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("FocusFlow - Smart Pomodoro Study Timer")
        self.root.geometry("520x780")
        self.root.resizable(False, False)

        self.work_minutes = 25
        self.short_break_minutes = 5
        self.long_break_minutes = 15

        self.demo_mode = False
        self.work_seconds = self.work_minutes * 60
        self.short_break_seconds = self.short_break_minutes * 60
        self.long_break_seconds = self.long_break_minutes * 60

        self.current_seconds = self.work_seconds
        self.total_session_seconds = self.work_seconds
        self.is_running = False
        self.session_type = "Work"
        self.completed_sessions = 0
        self.total_focus_minutes = 0
        self.timer_id = None

        self.build_gui()
        self.update_timer_display()

    def build_gui(self):
        tk.Label(self.root, text="FocusFlow", font=("Arial", 28, "bold")).pack(pady=(20, 5))
        tk.Label(self.root, text="Smart Pomodoro Study Timer", font=("Arial", 12)).pack(pady=(0, 15))

        task_frame = tk.Frame(self.root)
        task_frame.pack(pady=10)
        tk.Label(task_frame, text="Subject / Task:", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=5)
        self.task_entry = tk.Entry(task_frame, width=28, font=("Arial", 12))
        self.task_entry.grid(row=0, column=1, padx=5)
        self.task_entry.insert(0, "Python")

        goal_frame = tk.Frame(self.root)
        goal_frame.pack(pady=5)
        tk.Label(goal_frame, text="Daily Goal:", font=("Arial", 11)).grid(row=0, column=0, padx=5)
        self.goal_var = tk.IntVar(value=4)
        self.goal_spinbox = tk.Spinbox(goal_frame, from_=1, to=12, width=5, textvariable=self.goal_var, font=("Arial", 11))
        self.goal_spinbox.grid(row=0, column=1, padx=5)
        tk.Label(goal_frame, text="Pomodoros", font=("Arial", 11)).grid(row=0, column=2, padx=5)

        self.session_label = tk.Label(self.root, text="WORK SESSION", font=("Arial", 18, "bold"))
        self.session_label.pack(pady=(20, 5))

        self.timer_label = tk.Label(self.root, text="25:00", font=("Arial", 52, "bold"))
        self.timer_label.pack(pady=5)

        self.progress = ttk.Progressbar(self.root, orient="horizontal", length=380, mode="determinate", maximum=100)
        self.progress.pack(pady=10)
        self.progress_label = tk.Label(self.root, text="0%", font=("Arial", 10))
        self.progress_label.pack()

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=18)
        tk.Button(button_frame, text="Start", width=10, command=self.start_timer).grid(row=0, column=0, padx=6)
        tk.Button(button_frame, text="Pause", width=10, command=self.pause_timer).grid(row=0, column=1, padx=6)
        tk.Button(button_frame, text="Reset", width=10, command=self.reset_timer).grid(row=0, column=2, padx=6)

        stats_frame = tk.LabelFrame(self.root, text="Today's Progress", padx=15, pady=10)
        stats_frame.pack(padx=30, pady=8, fill="x")

        self.completed_label = tk.Label(stats_frame, text="Completed Sessions: 0", font=("Arial", 11))
        self.completed_label.pack(anchor="w")
        self.focus_label = tk.Label(stats_frame, text="Focus Time: 0 minutes", font=("Arial", 11))
        self.focus_label.pack(anchor="w")
        self.goal_label = tk.Label(stats_frame, text="Goal Progress: 0%", font=("Arial", 11))
        self.goal_label.pack(anchor="w")

        self.message_label = tk.Label(self.root, text="Ready to focus?", font=("Arial", 11, "italic"))
        self.message_label.pack(pady=10)

        self.demo_button = tk.Button(self.root, text="Demo Mode: OFF", width=20, command=self.toggle_demo_mode)
        self.demo_button.pack(pady=8)

        self.mode_label = tk.Label(
            self.root,
            text="25 min work / 5 min break / 15 min long break",
            font=("Arial", 10)
        )
        self.mode_label.pack(pady=4)

        tk.Button(self.root, text="View Study History", width=20, command=self.view_history).pack(pady=8)

    def format_time(self, seconds):
        minutes = seconds // 60
        remaining_seconds = seconds % 60
        return f"{minutes:02d}:{remaining_seconds:02d}"

    def update_timer_display(self):
        self.timer_label.config(text=self.format_time(self.current_seconds))
        elapsed = self.total_session_seconds - self.current_seconds
        percent = (elapsed / self.total_session_seconds) * 100 if self.total_session_seconds > 0 else 0
        self.progress["value"] = percent
        self.progress_label.config(text=f"{int(percent)}%")

    def start_timer(self):
        if self.session_type == "Work":
            task = self.task_entry.get().strip()
            if task == "":
                messagebox.showwarning("Missing Task", "Please enter a subject or task first.")
                return

        if not self.is_running:
            self.is_running = True
            self.message_label.config(text="Timer is running...")
            self.countdown()

    def pause_timer(self):
        self.is_running = False
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        self.message_label.config(text="Timer paused.")

    def reset_timer(self):
        self.pause_timer()
        self.session_type = "Work"
        self.current_seconds = self.work_seconds
        self.total_session_seconds = self.work_seconds
        self.session_label.config(text="WORK SESSION")
        self.message_label.config(text="Timer reset. Ready to focus?")
        self.update_timer_display()

    def countdown(self):
        if not self.is_running:
            return

        self.update_timer_display()

        if self.current_seconds > 0:
            self.current_seconds -= 1
            self.timer_id = self.root.after(1000, self.countdown)
        else:
            self.complete_session()

    def complete_session(self):
        self.is_running = False
        self.timer_id = None

        if self.session_type == "Work":
            self.completed_sessions += 1
            if not self.demo_mode:
                self.total_focus_minutes += self.work_minutes

            self.save_session()
            self.update_stats()

            task = self.task_entry.get().strip()
            self.message_label.config(text=f"Nice! You completed a {task} focus session.")

            if self.completed_sessions % 4 == 0:
                self.session_type = "Long Break"
                self.current_seconds = self.long_break_seconds
                self.total_session_seconds = self.long_break_seconds
                self.session_label.config(text="LONG BREAK")
            else:
                self.session_type = "Short Break"
                self.current_seconds = self.short_break_seconds
                self.total_session_seconds = self.short_break_seconds
                self.session_label.config(text="SHORT BREAK")
        else:
            self.session_type = "Work"
            self.current_seconds = self.work_seconds
            self.total_session_seconds = self.work_seconds
            self.session_label.config(text="WORK SESSION")
            self.message_label.config(text="Break finished. Ready to focus again?")

        self.update_timer_display()
        self.is_running = True
        self.countdown()

    def update_stats(self):
        self.completed_label.config(text=f"Completed Sessions: {self.completed_sessions}")
        self.focus_label.config(text=f"Focus Time: {self.total_focus_minutes} minutes")

        try:
            goal = int(self.goal_var.get())
        except ValueError:
            goal = 4

        if goal <= 0:
            goal = 1

        goal_percent = min(int((self.completed_sessions / goal) * 100), 100)
        self.goal_label.config(text=f"Goal Progress: {goal_percent}%")

    def save_session(self):
        filename = "focus_history.csv"
        file_exists = os.path.exists(filename)
        task = self.task_entry.get().strip()

        row = {
            "Date": datetime.now().strftime("%Y-%m-%d"),
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Task": task,
            "Session": self.completed_sessions,
            "Focus Minutes": 0 if self.demo_mode else self.work_minutes
        }

        with open(filename, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["Date", "Time", "Task", "Session", "Focus Minutes"]
            )
            if not file_exists:
                writer.writeheader()
            writer.writerow(row)

    def view_history(self):
        filename = "focus_history.csv"

        if not os.path.exists(filename):
            messagebox.showinfo("Study History", "No completed study sessions yet.")
            return

        history_window = tk.Toplevel(self.root)
        history_window.title("Study History")
        history_window.geometry("650x350")

        text_box = tk.Text(history_window, wrap="none", font=("Courier", 10))
        text_box.pack(fill="both", expand=True, padx=10, pady=10)

        with open(filename, "r", encoding="utf-8") as file:
            text_box.insert("1.0", file.read())

        text_box.config(state="disabled")

    def toggle_demo_mode(self):
        self.pause_timer()
        self.demo_mode = not self.demo_mode

        if self.demo_mode:
            self.work_seconds = 10
            self.short_break_seconds = 5
            self.long_break_seconds = 8
            self.demo_button.config(text="Demo Mode: ON")
            self.mode_label.config(text="Demo: 10 sec work / 5 sec break / 8 sec long break")
        else:
            self.work_seconds = self.work_minutes * 60
            self.short_break_seconds = self.short_break_minutes * 60
            self.long_break_seconds = self.long_break_minutes * 60
            self.demo_button.config(text="Demo Mode: OFF")
            self.mode_label.config(text="25 min work / 5 min break / 15 min long break")

        self.session_type = "Work"
        self.current_seconds = self.work_seconds
        self.total_session_seconds = self.work_seconds
        self.session_label.config(text="WORK SESSION")
        self.message_label.config(text="Mode changed. Ready to focus?")
        self.update_timer_display()


def main():
    root = tk.Tk()
    PomodoroTimer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
