# clock_gui.py
import tkinter as tk
import customtkinter as ctk
import threading
import pygame
from timezone import get_current_time, TIMEZONES
from styles import get_seasonal_style

class DigitalClock:
    def __init__(self, root):
        self.root = root
        self.root.title("8086 Digital Clock")
        self.root.geometry("900x600")
        ctk.set_appearance_mode("dark")

        # Variables
        self.timezone = tk.StringVar(value="IST (India)")
        self.alarm_time = None
        self.timer_running = False
        self.timer_seconds = 0

        # Top bar (Alarm + Timer buttons)
        self.top_frame = ctk.CTkFrame(root, fg_color="transparent")
        self.top_frame.pack(side="top", anchor="ne", padx=20, pady=20)

        self.alarm_entry = ctk.CTkEntry(self.top_frame, placeholder_text="Alarm (HH:MM:SS)", width=150)
        self.alarm_entry.grid(row=0, column=0, padx=5)

        self.alarm_button = ctk.CTkButton(self.top_frame, text="Set Alarm", command=self.set_alarm, width=100)
        self.alarm_button.grid(row=0, column=1, padx=5)

        self.timer_entry = ctk.CTkEntry(self.top_frame, placeholder_text="Timer (sec)", width=100)
        self.timer_entry.grid(row=0, column=2, padx=5)

        self.timer_button = ctk.CTkButton(self.top_frame, text="Start Timer", command=self.toggle_timer, width=120)
        self.timer_button.grid(row=0, column=3, padx=5)

        # Center frame (Date + Time + Season)
        self.center_frame = ctk.CTkFrame(root, fg_color="transparent")
        self.center_frame.pack(expand=True)

        self.date_label = ctk.CTkLabel(self.center_frame, text="", font=("Arial", 20))
        self.date_label.pack(pady=5)

        self.label = ctk.CTkLabel(self.center_frame, text="", font=("DS-Digital", 120))
        self.label.pack(pady=10)

        self.season_label = ctk.CTkLabel(self.center_frame, text="", font=("Arial", 22))
        self.season_label.pack(pady=5)

        # Bottom (Timezone dropdown)
        self.dropdown = ctk.CTkOptionMenu(root, variable=self.timezone, values=list(TIMEZONES.keys()))
        self.dropdown.pack(side="bottom", pady=20)

        # Init pygame
        pygame.mixer.init()

        # Start update loop
        self.update_time()

    def set_alarm(self):
        """Set the alarm time"""
        self.alarm_time = self.alarm_entry.get()

    def play_alarm(self):
        """Play alarm sound"""
        try:
            pygame.mixer.music.load("assets/alarm.wav")
            pygame.mixer.music.play()
        except Exception as e:
            print(f"Error playing alarm: {e}")

    def toggle_timer(self):
        """Start or stop the countdown timer"""
        if not self.timer_running:
            try:
                self.timer_seconds = int(self.timer_entry.get())
                if self.timer_seconds > 0:
                    self.timer_running = True
                    self.timer_button.configure(text="Stop Timer")
                    threading.Thread(target=self.run_timer, daemon=True).start()
            except ValueError:
                print("Invalid timer value")
        else:
            self.timer_running = False
            self.timer_button.configure(text="Start Timer")

    def run_timer(self):
        """Run the countdown timer"""
        while self.timer_running and self.timer_seconds > 0:
            self.timer_seconds -= 1
            self.label.configure(text=f"⏳ {self.timer_seconds}s")
            if self.timer_seconds == 0:
                self.play_alarm()
                self.label.configure(text="⏰ TIME UP!", text_color="red")
                self.timer_running = False
                self.timer_button.configure(text="Start Timer")
                break
            self.root.after(1000)

    def update_time(self):
        """Update real-time clock with seasonal theme"""
        current_time, now = get_current_time(self.timezone.get())

        # Update seasonal style
        style = get_seasonal_style()
        self.root.configure(bg=style["bg"])
        self.label.configure(text=current_time, text_color=style["fg"])
        self.season_label.configure(text=style["season"], text_color=style["fg"])

        # Update date
        self.date_label.configure(text=now.strftime("%d %B %Y"), text_color=style["fg"])

        # Check alarm
        if self.alarm_time == current_time:
            threading.Thread(target=self.play_alarm, daemon=True).start()
            self.label.configure(text_color="red")

        if not self.timer_running:  # Avoid overwriting timer display
            self.root.after(1000, self.update_time)


if __name__ == "__main__":
    root = ctk.CTk()
    app = DigitalClock(root)
    root.mainloop()
