import tkinter as tk
import winsound  # Windows built-in sound module

# --- Create window ---
root = tk.Tk()
root.title("3D Orange Button Demo")
root.geometry("300x200")
root.configure(bg="#2c3e50")

# --- Function for click sound and visual feedback ---
def pop_sound():
    # Play a short popping beep (Windows only)
    winsound.MessageBeep(winsound.MB_ICONASTERISK)
    
    # Temporary 3D visual feedback
    button.config(relief="sunken", bg="#d35400")
    root.after(100, lambda: button.config(relief="raised", bg="#e67e22"))

# --- Create 3D orange button ---
button = tk.Button(
    root,
    text="POP!",
    font=("Arial", 16, "bold"),
    bg="#e67e22",        # Orange
    fg="white",
    activebackground="#d35400",  # Darker orange when pressed
    activeforeground="white",
    relief="raised",     # 3D appearance
    bd=5,                # Border depth
    padx=20, pady=10,
    command=pop_sound    # Action on click
)
button.pack(pady=50)

# --- Run GUI loop ---
root.mainloop()
