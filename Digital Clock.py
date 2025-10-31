from tkinter import *
from time import strftime

# Create main window
root = Tk()
root.title("Digital Clock")
root.geometry("350x100")
root.resizable(False, False)
root.configure(bg='black')

# Define label to display time
label = Label(root, font=('Arial', 40, 'bold'), background='black', foreground='lime')
label.pack(anchor='center', pady=20)

# Function to update the time
def time():
    current_time = strftime('%H:%M:%S')
    label.config(text=current_time)
    label.after(1000, time)  # Update every 1 second

time()
root.mainloop()
