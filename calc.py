import tkinter as tk
def click(event):
    global expression
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(expression))
            display.set(result)
            expression = result
        except:
            display.set("Error")
            expression = ""
    elif text == "C":
        expression = ""
        display.set("")
    else:
        expression += text
        display.set(expression)
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
expression = ""
display = tk.StringVar()
entry = tk.Entry(root, textvar=display, font="Arial 20", justify="right")
entry.pack(fill=tk.BOTH, ipadx=8, pady=10, padx=10)
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]
for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for btn in row:
        button = tk.Button(frame, text=btn, font="Arial 18")
        button.pack(side="left", expand=True, fill="both")
        button.bind("<Button-1>", click)
root.mainloop()