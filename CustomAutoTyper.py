import tkinter as tk
from tkinter import messagebox, filedialog
import pyautogui
import keyboard
import threading
import time
import sys

running = False

def start_typing():
    global running
    running = True
    text = text_input.get("1.0", tk.END).strip()  # Supports large text (5000+ characters)
    try:
        delay = float(delay_input.get())
        repeats = int(repeat_input.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for delay and repeats.")
        return

    # Warn user to switch to target application
    messagebox.showinfo("Auto Typer", "Typing will start in 3 seconds.\nPlease switch to your target window now.")
    time.sleep(3)

    def type_logic():
        for _ in range(repeats):
            if not running:
                break
            # Write text character by character
            for char in text:
                if not running:
                    break
                pyautogui.write(char)
                time.sleep(delay)
            # Optionally press Enter at the end of each repeat cycle
            pyautogui.press("enter")
        messagebox.showinfo("Auto Typer", "Typing completed or stopped.")

    threading.Thread(target=type_logic, daemon=True).start()

def stop_typing():
    global running
    running = False

def select_text_file():
    filepath = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
    if filepath:
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                file_text = file.read()
            text_input.delete("1.0", tk.END)
            text_input.insert(tk.END, file_text)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {e}")

def exit_app():
    global running
    running = False
    root.destroy()
    sys.exit()

def hotkey_listener():
    # You can customize hotkeys here:
    keyboard.add_hotkey("F8", start_typing)
    keyboard.add_hotkey("F9", stop_typing)
    keyboard.wait("esc")  # Exit if Escape is pressed

# Build GUI
root = tk.Tk()
root.title("Custom Auto Typer")
root.geometry("500x400")

# Text input box for 5000+ characters (no limit set)
tk.Label(root, text="Enter text (supports 5000+ characters):").pack(pady=5)
text_input = tk.Text(root, height=10, width=60)
text_input.pack()

# Delay input
tk.Label(root, text="Delay between keystrokes (seconds):").pack(pady=(10, 0))
delay_input = tk.Entry(root)
delay_input.insert(0, "0.01")  # Default delay (adjust as needed)
delay_input.pack()

# Repeat input
tk.Label(root, text="Number of repetitions:").pack(pady=(10, 0))
repeat_input = tk.Entry(root)
repeat_input.insert(0, "1")  # Default 1 repeat; set higher for multiple cycles
repeat_input.pack()

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=15)
tk.Button(button_frame, text="Start Typing (F8)", command=start_typing, width=18).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Stop Typing (F9)", command=stop_typing, width=18).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Load Text File", command=select_text_file, width=18).grid(row=1, column=0, padx=5, pady=(10, 0))
tk.Button(button_frame, text="Exit (ESC)", command=exit_app, width=18).grid(row=1, column=1, padx=5, pady=(10, 0))

# Inform the user about hotkeys
tk.Label(root, text="Hotkeys: F8 = Start, F9 = Stop, ESC = Exit").pack(pady=10)

# Start hotkey listener in a background thread
threading.Thread(target=hotkey_listener, daemon=True).start()

root.mainloop()