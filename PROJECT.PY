import tkinter as tk
root = tk.Tk()
root.title("Button Example")
root.geometry("300x200")
# Define what happens when button is clicked
def on_button_click():
    print("HELLO WORLD")

# Create a button
button = tk.Button(root, text="Click Me", command=on_button_click)

# Place the button in the window
button.pack(pady=20)

# Run the Tkinter event loop
root.mainloop()


