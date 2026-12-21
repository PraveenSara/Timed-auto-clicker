
import tkinter as tk
from tkinter import ttk, messagebox

from click_engine import ClickEngine


class AutomatedClickingApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Automated Clicking Cursor")
        self.root.geometry("450x420")
        self.root.resizable(False, False)

        self.engine = None

        self.idle_time = tk.StringVar(value="30")
        self.click_interval = tk.StringVar(value="60")
        self.status = tk.StringVar(value="STOPPED")

        self.create_widgets()

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def create_widgets(self):

        # Application heading
        heading = ttk.Label(
            self.root,
            text="AUTOMATED CLICKING CURSOR",
            font=("Arial", 16, "bold")
        )
        heading.pack(pady=20)

        # Settings section
        settings = ttk.LabelFrame(
            self.root,
            text="Clicking Settings",
            padding=15
        )
        settings.pack(fill="x", padx=25, pady=10)

        ttk.Label(
            settings,
            text="Mouse Idle Time (seconds):"
        ).pack(anchor="w")

        ttk.Entry(
            settings,
            textvariable=self.idle_time
        ).pack(fill="x", pady=5)

        ttk.Label(
            settings,
            text="Clicking Interval (seconds):"
        ).pack(anchor="w", pady=(10, 0))

        ttk.Entry(
            settings,
            textvariable=self.click_interval
        ).pack(fill="x", pady=5)

        # Status section
        status_frame = ttk.Frame(self.root)
        status_frame.pack(pady=15)

        ttk.Label(
            status_frame,
            text="Application Status: ",
            font=("Arial", 11)
        ).pack(side="left")

        self.status_label = ttk.Label(
            status_frame,
            textvariable=self.status,
            font=("Arial", 11, "bold")
        )
        self.status_label.pack(side="left")

        # Control buttons
        controls = ttk.Frame(self.root)
        controls.pack(pady=15)

        self.start_button = ttk.Button(
            controls,
            text="Start",
            command=self.start_engine
        )
        self.start_button.grid(row=0, column=0, padx=5)

        self.pause_button = ttk.Button(
            controls,
            text="Pause",
            command=self.pause_engine,
            state="disabled"
        )
        self.pause_button.grid(row=0, column=1, padx=5)

        self.resume_button = ttk.Button(
            controls,
            text="Resume",
            command=self.resume_engine,
            state="disabled"
        )
        self.resume_button.grid(row=0, column=2, padx=5)

        self.stop_button = ttk.Button(
            controls,
            text="Stop",
            command=self.stop_engine,
            state="disabled"
        )
        self.stop_button.grid(row=0, column=3, padx=5)

        # Information
        info = ttk.Label(
            self.root,
            text="Configure your settings and start the application.",
            wraplength=380
        )
        info.pack(pady=20)

    def start_engine(self):

        try:
            idle = float(self.idle_time.get())
            interval = float(self.click_interval.get())

            if idle <= 0 or interval <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Settings",
                "Please enter positive numerical values."
            )
            return

        self.engine = ClickEngine(interval, idle)
        self.engine.start()

        self.status.set("RUNNING")
        self.update_controls()

    def pause_engine(self):

        if self.engine:
            self.engine.pause()
            self.status.set(self.engine.state)
            self.update_controls()

    def resume_engine(self):

        if self.engine:
            self.engine.resume()
            self.status.set(self.engine.state)
            self.update_controls()

    def stop_engine(self):

        if self.engine:
            self.engine.stop()
            self.status.set("STOPPED")
            self.update_controls()

    def update_controls(self):

        state = self.status.get()

        self.start_button.config(
            state="normal" if state == "STOPPED" else "disabled"
        )

        self.pause_button.config(
            state="normal" if state == "RUNNING" else "disabled"
        )

        self.resume_button.config(
            state="normal" if state == "PAUSED" else "disabled"
        )

        self.stop_button.config(
            state="normal" if state != "STOPPED" else "disabled"
        )

    def close_app(self):

        if self.engine and self.engine.state != "STOPPED":
            self.engine.stop()

        self.root.destroy()


def main():

    root = tk.Tk()

    app = AutomatedClickingApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()
