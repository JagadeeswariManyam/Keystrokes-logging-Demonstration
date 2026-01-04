import tkinter as tk
import json
from datetime import datetime

key_events = []

# ---------- Logging Functions ----------
def log_event(event_type, key):
    event = {
        "event": event_type,
        "key": key,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    key_events.append(event)

    # Write to text file
    with open("logs.txt", "a") as f:
        f.write(f"{event}\n")

    # Write to json file
    with open("logs.json", "w") as jf:
        json.dump(key_events, jf, indent=4)


# ---------- Key Handlers ----------
def key_pressed(event):
    log_event("Pressed", event.keysym)

def key_released(event):
    log_event("Released", event.keysym)


# ---------- GUI ----------
root = tk.Tk()
root.title("Keystroke Logging Demonstration (Educational)")
root.geometry("400x250")

label = tk.Label(
    root,
    text="Keystroke Logging Demo\n(Works ONLY inside this window)",
    font=("Arial", 12),
    fg="blue"
)
label.pack(pady=10)

text_box = tk.Text(root, height=6, width=40)
text_box.pack()
text_box.focus()

text_box.bind("<KeyPress>", key_pressed)
text_box.bind("<KeyRelease>", key_released)

note = tk.Label(
    root,
    text="⚠ Educational purpose only\nUser consent required",
    fg="red"
)
note.pack(pady=10)

root.mainloop()
