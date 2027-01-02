import tkinter

#ボタンを定義する
button_values = [
    ["C", "AC", "%", "÷"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["+/-", "0", ".", "="]
]

right_symbols = ["+", "-", "x", "÷", "="]
top_symbols = ["C", "AC", "%"]

row_count = len(button_values) #5
column_count = len(button_values[0]) #4

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)

label = tkinter.Label(frame, text="0", font=("Arial", 45), background=color_black,
                      foreground=color_white, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

#ボタンレイアウト
for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width = column_count-1, height=1,
                                command=lambda value=value: button_clicked(value))
        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white,background=color_dark_gray)
        button.grid(row=row+1, column=column)

frame.pack()

A = "0"
operator = None
B = None

#クリア機能
def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None
    label["text"] = "0"

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

#ボタンを押した際の処理
def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator

    if value in right_symbols:
        pass
    elif value in top_symbols:
        if value == "AC":
            clear_all()
        elif value == "C":
            if len(label["text"]) > 1:
                label["text"] = label["text"][:-1]
            else:
                label["text"] = "0"
        elif value =="%":
            result = float(label["text"]) * 100
            label["text"] = remove_zero_decimal(result)
    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":    #0であれば上書き
                label["text"] = value
            else:
                label["text"] += value  #0以外であれば続き
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)

window.mainloop()
