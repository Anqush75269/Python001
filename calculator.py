import tkinter
button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_counts = len(button_values) #5
column_counts = len(button_values[0]) #4


colour_light_grey = "#D4D4D2"
colour_black = "#1C1C1C"
color_dark_grey = "#505050"
color_orange = "#FF9500"
color_white = "#FFFFFF"


#Window setup
Window = tkinter.Tk() #create the window
Window.title("Calculator") #title of the window
Window.resizable(False, False) #disable resizing of the window

frame = tkinter.Frame(Window, bg=colour_black) #create a frame for the buttons
label = tkinter.Label(Window, text="", anchor="e", bg=colour_black, fg=color_white, font=("Arial", 24), width=column_counts) #create a label for the display

label.grid(row=0, column=0, columnspan=column_counts, sticky="nsew") #place the label in the grid
for row in range(row_counts):
    for column in range(column_counts):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, bg=colour_light_grey, fg=colour_black, font=("Arial", 18), height=1, width=column_counts-1,
                                command=lambda val=value: button_clicked(val)) #create a button
        if value in top_symbols:
            button.config(bg=color_dark_grey, fg=color_white) #change the color of the button if it is a top symbol
        elif value in right_symbols:
            button.config(bg=color_orange, fg=color_white) #change the color of the button if it is a right symbol
        else:
            button.config(bg=colour_light_grey, fg=colour_black) #change the color of the button if it is a number
        button.grid(row=row+1, column=column, sticky="nsew") #place the button in the grid

frame.grid(row=1, column=0, columnspan=column_counts, sticky="nsew") #place the frame in the grid

# A+B A-B A*B A/B A^B A%B
A = 0
Operator = None
B = None

def clear_all():
    global A, Operator, B
    A = "0"
    Operator = None
    B = None

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)


def button_clicked(value):
    global right_symbols, top_symbols, A, B, Operator

    if value in right_symbols:
        if value == "=":
            if A is not None and Operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)
                if Operator == "÷":
                    if numB == 0:
                        label["text"] = "Error"
                    else:
                        label["text"] = remove_zero_decimal(numA / numB)
                elif Operator == "×":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif Operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif Operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)

                clear_all()
        elif value in ["÷", "×", "-", "+"]:
            if Operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0" 
            Operator = value

    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0" 
        elif value == "+/-":
            if label["text"] not in ("", "Error"):
                result = float(label["text"]) * -1
                label["text"] = remove_zero_decimal(result)
        elif value == "%":
            if label["text"] not in ("", "Error"):
                result = float(label["text"]) / 100
                label["text"] = remove_zero_decimal(result)

    else: # digit, . or √
        if value == ".":
            if label["text"] in ("", "Error"):
                label["text"] = "0."
            elif value not in label["text"]:
                label["text"] += value 
        elif value == "√": 
            
            if label["text"] not in ("", "Error"):
                num = float(label["text"])
                if num < 0:
                    label["text"] = "Error"
                else:
                    label["text"] = remove_zero_decimal(num ** 0.5)
        elif value in "0123456789":
            if label["text"] in ("0", "Error"):
                label["text"] = value
            else:
                label["text"] += str(value) 


#center the window on the screen
Window.update_idletasks() #update the window to get the correct size
x = (Window.winfo_screenwidth() // 2) - (Window.winfo_width() // 2)
y = (Window.winfo_screenheight() // 2) - (Window.winfo_height() // 2)
#format (x, y) to be positive integers
Window.geometry(f"+{x}+{y}")

Window.mainloop() #run the window

