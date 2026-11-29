
import tkinter as tk
from time import perf_counter


class Stopwatch:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Stopwatch")
        self.root.geometry("500x350")
        self.root.resizable(False, False)
        self.root.configure(bg="#151923")

        self.running = False
        self.start_time = 0
        self.elapsed = 0
        self.after_id = None

        # Heading
        tk.Label(
            root,
            text="STOPWATCH",
            font=("Arial", 22, "bold"),
            fg="#ffffff",
            bg="#151923"
        ).pack(pady=(35, 10))

        tk.Label(
            root,
            text="A simple Python stopwatch",
            font=("Arial", 10),
            fg="#929bad",
            bg="#151923"
        ).pack()

        # Timer display
        self.timer_label = tk.Label(
            root,
            text="00:00:00.00",
            font=("Consolas", 38, "bold"),
            fg="#42d9a0",
            bg="#151923"
        )
        self.timer_label.pack(pady=35)

        # Button container
        button_frame = tk.Frame(root, bg="#151923")
        button_frame.pack()

        self.start_button = tk.Button(
            button_frame,
            text="START",
            command=self.start,
            width=10,
            font=("Arial", 11, "bold"),
            bg="#16875f",
            fg="white",
            activebackground="#20a875",
            relief="flat",
            cursor="hand2"
        )
        self.start_button.grid(row=0, column=0, padx=7)

        self.pause_button = tk.Button(
            button_frame,
            text="PAUSE",
            command=self.pause,
            width=10,
            font=("Arial", 11, "bold"),
            bg="#b7791f",
            fg="white",
            activebackground="#d69e36",
            relief="flat",
            cursor="hand2",
            state="disabled"
        )
        self.pause_button.grid(row=0, column=1, padx=7)

        self.reset_button = tk.Button(
            button_frame,
            text="RESET",
            command=self.reset,
            width=10,
            font=("Arial", 11, "bold"),
            bg="#bd4141",
            fg="white",
            activebackground="#dc5555",
            relief="flat",
            cursor="hand2"
        )
        self.reset_button.grid(row=0, column=2, padx=7)

        tk.Label(
            root,
            text="Built with Python and Tkinter",
            font=("Arial", 9),
            fg="#687386",
            bg="#151923"
        ).pack(side="bottom", pady=15)

    def update_timer(self):
        if not self.running:
            return

        current_time = self.elapsed + (perf_counter() - self.start_time)

        centiseconds = int(current_time * 100)
        hours = centiseconds // 360000
        minutes = (centiseconds // 6000) % 60
        seconds = (centiseconds // 100) % 60
        milliseconds = centiseconds % 100

        self.timer_label.config(
            text=f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"
        )

        self.after_id = self.root.after(10, self.update_timer)

    def start(self):
        if not self.running:
            self.start_time = perf_counter()
            self.running = True

            self.start_button.config(state="disabled")
            self.pause_button.config(state="normal")

            self.update_timer()

    def pause(self):
        if self.running:
            self.elapsed += perf_counter() - self.start_time
            self.running = False

            if self.after_id is not None:
                self.root.after_cancel(self.after_id)
                self.after_id = None

            self.start_button.config(state="normal")
            self.pause_button.config(state="disabled")

            # Update display with the exact paused time
            centiseconds = int(self.elapsed * 100)
            hours = centiseconds // 360000
            minutes = (centiseconds // 6000) % 60
            seconds = (centiseconds // 100) % 60
            milliseconds = centiseconds % 100

            self.timer_label.config(
                text=f"{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"
            )

    def reset(self):
        self.running = False
        self.elapsed = 0

        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        self.timer_label.config(text="00:00:00.00")

        self.start_button.config(state="normal")
        self.pause_button.config(state="disabled")


# Start application
if __name__ == "__main__":
    root = tk.Tk()
    app = Stopwatch(root)
    root.mainloop()
