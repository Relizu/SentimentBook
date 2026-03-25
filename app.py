import tkinter as tk
from tkinter import filedialog, messagebox
from main import *
import math

model = sentimodel()

def percentage_to_hex_color(p1, p2, p3):
    """
    Convert 3 percentages to a mixed color in hex.
    - p1 controls green (0-1)
    - p2 controls grey (0-1)
    - p3 controls red (0-1)
    """
    # Base colors in RGB
    green = (0, 255, 0)
    grey  = (128, 128, 128)
    red   = (255, 0, 0)
    
    # Normalize percentages
    total = p1 + p2 + p3
    if total == 0:
        return "#000000"  # default black
    p1 /= total
    p2 /= total
    p3 /= total
    
    # Weighted average of RGB
    r = int(p1 * green[0] + p2 * grey[0] + p3 * red[0])
    g = int(p1 * green[1] + p2 * grey[1] + p3 * red[1])
    b = int(p1 * green[2] + p2 * grey[2] + p3 * red[2])
    
    # Convert to hex
    return f'#{r:02X}{g:02X}{b:02X}'

def on_text_change(event):
    # Check if the text was modified
    if text_area.edit_modified():  # Returns True if modified


        log_pa = math.log(model.posP)
        log_pb = math.log(model.neuP)
        log_pc = math.log(model.negP)

        for word in text_area.get("1.0", tk.END).split():
            log_pa += math.log(model.get_pos(word))
            log_pb += math.log(model.get_neu(word))
            log_pc += math.log(model.get_neg(word))

        # Now we can safely compare them without multiplying
        max_log = max(log_pa, log_pb, log_pc)

        # Optional: convert back to normal probabilities if you really need them
        pa = math.exp(log_pa - max_log)
        pb = math.exp(log_pb - max_log)
        pc = math.exp(log_pc - max_log)
        summ = pa + pb + pc

        color = percentage_to_hex_color(pa/summ,pb/summ,pc/summ)
        text_area.config(bg=color)
        # Reset the modified flag, otherwise the event keeps firing
        text_area.edit_modified(False)


# Create main window
root = tk.Tk()
root.title("Simple Text Editor")
root.geometry("600x400")

# Add a Text widget with custom background and text color
text_area = tk.Text(root, wrap="word", bg="#ffffff", fg="black")
text_area.pack(fill="both", expand=True)

text_area.bind("<<Modified>>", on_text_change)

# Functions for menu commands
def new_file():
    text_area.delete(1.0, tk.END)

def open_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file_path:
        with open(file_path, "r") as file:
            text_area.delete(1.0, tk.END)
            text_area.insert(tk.END, file.read())

def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if file_path:
        with open(file_path, "w") as file:
            file.write(text_area.get(1.0, tk.END))
        messagebox.showinfo("Saved", "File saved successfully!")

# Create Menu
menu_bar = tk.Menu(root)
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)

root.config(menu=menu_bar)

root.mainloop()