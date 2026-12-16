from tkinter import *
from main import *
root = Tk()

root.title("Rosy's Calculator ♡")
root.geometry("360x550")
root.configure(bg="#FCE7F0")
root.resizable(False, False)


def button_click(value):
    if value == "C":
        txt.delete(0, END)
        return

    elif value == "⌫":
        current = txt.get()
        if current:
            txt.delete(len(current) - 1, END)
        return

    elif value == "=":
        # We will implement the calculation here next.
        expression = txt.get()
        result = main(expression)
        txt.delete(0,END)
        txt.insert(END, str(result))
        return

    elif value == "Prev":
        prev = return_prev()
        print(prev)
        txt.delete(0,END)
        txt.insert(END, str(prev))
        return

    else:
        txt.insert(END, value)


# COLOR PALETTE
BACKGROUND = "#FCE7F0"
DISPLAY_BG = "#FFF9FC"
NUMBER_PINK = "#FFF7FA"
OPERATOR_PINK = "#E9A9C1"
ACTION_PINK = "#D982A5"
EQUALS_PINK = "#B94F78"
TEXT_DARK = "#71364F"
TEXT_WHITE = "#FFFFFF"

# DISPLAY
txt = Entry(
    root,
    font=("Arial", 25),
    bg=DISPLAY_BG,
    fg=TEXT_DARK,
    justify="right",
    relief="flat",
    bd=0
)
txt.grid(
    row=2,
    column=0,
    columnspan=4,
    padx=15,
    pady=(0, 15),
    ipady=15,
    sticky="nsew"
)

# BUTTON FUNCTION
def create_button(text, row, column, color, fg=TEXT_DARK):
    btn = Button(
        root,
        text=text,
        font=("Arial", 15, "bold"),
        bg=color,
        fg=fg,
        activebackground=ACTION_PINK,
        activeforeground=TEXT_WHITE,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=lambda: button_click(text)
    )

    btn.grid(
        row=row,
        column=column,
        padx=5,
        pady=5,
        ipady=12,
        sticky="nsew"
    )

    return btn


# BUTTON LAYOUT
buttons = [
    ["C", "⌫", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "+"],
    ["Prev", "0", ".", "="]
]

for r, row_buttons in enumerate(buttons):
    for c, text in enumerate(row_buttons):

        if text == "=":
            color = EQUALS_PINK
            fg = TEXT_WHITE

        elif text in ["C", "⌫", "%", "÷", "×", "−", "+", "="]:
            color = OPERATOR_PINK
            fg = TEXT_DARK

        else:
            color = NUMBER_PINK
            fg = TEXT_DARK

        create_button(text, r + 3, c, color, fg)


# GRID CONFIGURATION
for column in range(4):
    root.grid_columnconfigure(column, weight=1)

for row in range(8):
    root.grid_rowconfigure(row, weight=1)

root.mainloop()
