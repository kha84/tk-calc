import tkinter as tk

def calculate():
    try:
        entry.config(state='normal')
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")
    finally:
        entry.config(state='disabled')

def add_char(char):
    entry.config(state='normal')
    entry.insert(tk.END, char)
    entry.config(state='disabled')

def clear():
    entry.config(state='normal')
    entry.delete(0, tk.END)
    entry.config(state='disabled')

# Create the main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")

# Entry widget for input (non-editable)
entry = tk.Entry(root, font=('Arial', 20), justify='right', state='disabled')
entry.grid(row=0, column=0, columnspan=4, sticky="nsew", ipadx=8, ipady=8)

# Button layout
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+',
    'C'
]

row = 1
col = 0

for btn in buttons:
    if btn == '=':
        tk.Button(root, text=btn, command=calculate, font=('Arial', 16), bg='orange').grid(
            row=row, column=col, sticky="nsew", ipadx=10, ipady=10)
    elif btn == 'C':
        tk.Button(root, text=btn, command=clear, font=('Arial', 16), bg='red', fg='white').grid(
            row=row, column=col, sticky="nsew", ipadx=10, ipady=10)
    else:
        tk.Button(root, text=btn, command=lambda b=btn: add_char(b),
                  font=('Arial', 16)).grid(
            row=row, column=col, sticky="nsew", ipadx=10, ipady=10)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Configure grid to expand properly
for i in range(5):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

# Run the application
root.mainloop()
