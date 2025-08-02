import tkinter as tk

def press(num):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(num))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = str(eval(entry.get()))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry widget for input
entry = tk.Entry(root, font=("Arial", 20), borderwidth=2, relief="ridge", justify='right')
entry.pack(fill="both", padx=10, pady=10, ipady=10)

# Frame for buttons
btn_frame = tk.Frame(root)
btn_frame.pack()

# Button layout
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

for i, row in enumerate(buttons):
    for j, btn_text in enumerate(row):
        if btn_text == "=":
            btn = tk.Button(btn_frame, text=btn_text, width=5, height=2, font=("Arial", 16), command=calculate)
        else:
            btn = tk.Button(btn_frame, text=btn_text, width=5, height=2, font=("Arial", 16), 
                            command=lambda txt=btn_text: press(txt))
        btn.grid(row=i, column=j, padx=5, pady=5)

# Clear button
clear_btn = tk.Button(root, text="Clear", font=("Arial", 16), bg="red", fg="white", command=clear)
clear_btn.pack(fill="both", padx=10, pady=10)

# Start the main loop
root.mainloop()
