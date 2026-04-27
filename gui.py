import tkinter as tk
from tkinter import messagebox
import threading
from src.detector import start_detection, stop_detection

class DrowsinessApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Drowsiness Detection System")
        self.root.geometry("500x350")
        self.root.configure(bg="#1e1e2f")
        self.root.resizable(False, False)

        title = tk.Label(
            root,
            text="Drowsiness Detection System",
            font=("Arial", 18, "bold"),
            bg="#1e1e2f",
            fg="white"
        )
        title.pack(pady=20)

        subtitle = tk.Label(
            root,
            text="Monitor eye closure and get an alert when drowsiness is detected",
            font=("Arial", 10),
            bg="#1e1e2f",
            fg="lightgray",
            wraplength=420,
            justify="center"
        )
        subtitle.pack(pady=5)

        self.status_label = tk.Label(
            root,
            text="Status: Idle",
            font=("Arial", 12, "bold"),
            bg="#1e1e2f",
            fg="cyan"
        )
        self.status_label.pack(pady=20)

        self.start_btn = tk.Button(
            root,
            text="Start Detection",
            font=("Arial", 12, "bold"),
            bg="green",
            fg="white",
            width=18,
            command=self.start_clicked
        )
        self.start_btn.pack(pady=10)

        self.stop_btn = tk.Button(
            root,
            text="Stop Detection",
            font=("Arial", 12, "bold"),
            bg="orange",
            fg="white",
            width=18,
            command=self.stop_clicked
        )
        self.stop_btn.pack(pady=10)

        self.exit_btn = tk.Button(
            root,
            text="Exit",
            font=("Arial", 12, "bold"),
            bg="red",
            fg="white",
            width=18,
            command=self.exit_clicked
        )
        self.exit_btn.pack(pady=10)

    def update_status(self, text):
        self.status_label.config(text=f"Status: {text}")

    def start_clicked(self):
        self.update_status("Starting...")
        threading.Thread(
            target=start_detection,
            kwargs={"status_callback": self.update_status},
            daemon=True
        ).start()

    def stop_clicked(self):
        stop_detection()
        self.update_status("Stopping...")

    def exit_clicked(self):
        stop_detection()
        self.root.destroy()

root = tk.Tk()
app = DrowsinessApp(root)
root.mainloop()