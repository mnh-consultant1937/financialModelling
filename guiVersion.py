import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

# ---------------- Core Logic ---------------- #
def nestEggVariable(salary, save, growthRates):
    annual = salary * (save / 100)
    fund = 0
    values = []
    for r in growthRates:
        fund = fund + (fund * r / 100) + annual
        values.append(fund)
    return values


def postRetirement(savings, growthRates, expenses):
    fund = savings
    values = []
    for r in growthRates:
        fund = fund + (fund * r / 100) - expenses
        values.append(fund)
    return values


def findMaxExpenses(salary, save, preRates, postRates, epsilon):
    pre = nestEggVariable(salary, save, preRates)
    savings = pre[-1]
    low, high = 0, savings
    guesses = []
    while True:
        mid = (low + high) / 2
        guesses.append(mid)
        post = postRetirement(savings, postRates, mid)
        final_amt = post[-1]
        if abs(final_amt) < epsilon:
            return mid, savings, pre, post, guesses
        if final_amt > 0:
            low = mid
        else:
            high = mid

# ---------------- GUI ---------------- #
root = tk.Tk()
root.title('Retirement Finance Pro (Tkinter)')
root.geometry('1200x800')
root.configure(bg='#f4f6f8')

style = ttk.Style()
style.theme_use('clam')
style.configure('TLabel', font=('Arial', 11))
style.configure('TButton', font=('Arial', 11, 'bold'))
style.configure('Header.TLabel', font=('Arial', 18, 'bold'))

# Header
header = ttk.Label(root, text='💰 Retirement Finance Pro Dashboard', style='Header.TLabel')
header.pack(pady=10)

# Input Frame
input_frame = ttk.Frame(root)
input_frame.pack(fill='x', padx=20)

fields = {}
labels = [
    ('Salary', '100000'),
    ('Save %', '10'),
    ('Pre Growth Rates', '3,4,5,0,3'),
    ('Post Growth Rates', '5,4,3,2,1'),
    ('Epsilon', '0.01')
]

for i, (label, default) in enumerate(labels):
    ttk.Label(input_frame, text=label).grid(row=i, column=0, sticky='w', pady=5)
    entry = ttk.Entry(input_frame, width=30)
    entry.insert(0, default)
    entry.grid(row=i, column=1, pady=5, padx=10)
    fields[label] = entry

# Results label
result_var = tk.StringVar()
result_label = ttk.Label(root, textvariable=result_var, font=('Arial', 14, 'bold'))
result_label.pack(pady=10)

# Chart area
chart_frame = ttk.Frame(root)
chart_frame.pack(fill='both', expand=True, padx=20, pady=10)

canvas_widget = None

def draw_chart(pre, post, guesses):
    global canvas_widget
    if canvas_widget:
        canvas_widget.get_tk_widget().destroy()

    fig = Figure(figsize=(10, 6), dpi=100)

    ax1 = fig.add_subplot(311)
    ax1.plot(range(1, len(pre)+1), pre, marker='o')
    ax1.set_title('Pre-Retirement Savings Growth')
    ax1.set_ylabel('$')

    ax2 = fig.add_subplot(312)
    ax2.plot(range(1, len(post)+1), post, marker='o')
    ax2.axhline(0, linestyle='--')
    ax2.set_title('Post-Retirement Drawdown')
    ax2.set_ylabel('$')

    ax3 = fig.add_subplot(313)
    ax3.plot(range(1, len(guesses)+1), guesses, marker='o')
    ax3.set_title('Binary Search Expense Guesses')
    ax3.set_xlabel('Iteration')
    ax3.set_ylabel('$')

    fig.tight_layout()

    canvas_widget = FigureCanvasTkAgg(fig, master=chart_frame)
    canvas_widget.draw()
    canvas_widget.get_tk_widget().pack(fill='both', expand=True)


def run_calculation():
    try:
        salary = float(fields['Salary'].get())
        save = float(fields['Save %'].get())
        preRates = [float(x.strip()) for x in fields['Pre Growth Rates'].get().split(',')]
        postRates = [float(x.strip()) for x in fields['Post Growth Rates'].get().split(',')]
        epsilon = float(fields['Epsilon'].get())

        max_exp, savings, pre, post, guesses = findMaxExpenses(
            salary, save, preRates, postRates, epsilon
        )

        result_var.set(
            f'Savings at Retirement: ${savings:,.2f}    |    Max Safe Annual Expense: ${max_exp:,.2f}'
        )

        draw_chart(pre, post, guesses)

    except Exception as e:
        messagebox.showerror('Error', str(e))

# Button
btn = ttk.Button(root, text='Calculate', command=run_calculation)
btn.pack(pady=10)

root.mainloop()


# Professional Finance App GUI (Tkinter / Streamlit)
# Version 2 Tkinter Pro Max:
# Add:
# Dark theme
# Sidebar navigation
# Export PDF reports
# Save user profiles
# Multi-window dashboard
# Tax estimator
# Superannuation planner (Australia)
# Inflation calculator
# Monthly cashflow planner
# SQLite database
# Login system
# Modern custom widgets (ttkbootstrap)














