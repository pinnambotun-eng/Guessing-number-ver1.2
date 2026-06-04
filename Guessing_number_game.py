import tkinter as tk
import random

#Backend
random_number = random.randint(1, 100)
def check_number(event = None):
    global random_number
    text = entry.get()
    if not text:
        return
    number = int(text)
    if(number < random_number):
        list_box.insert (tk.END, text + '\n')
        entry.delete (0, tk.END)
        list_box.insert (tk.END, 'Your input is smaller than the correct number\n')
    elif(number > random_number):
        list_box.insert (tk.END, text + '\n')
        entry.delete (0, tk.END)
        list_box.insert (tk.END, 'Your input is larger than the correct number\n')
    else:
        list_box.insert (tk.END, text + '\n')
        entry.delete (0, tk.END)
        list_box.insert (tk.END, 'Correct number !!!')
            
#UI/UX
color_black = '#1C1C1C'

window = tk.Tk()
window.title('Guessing game')

frame = tk.Frame(window)
frame.grid (column = 0, row = 0, columnspan = 2, rowspan = 2, sticky = 'nsew')

entry = tk.Entry(frame)
entry.grid(column = 0, row = 0)

button = tk.Button(frame, width = 13, height = 2)
button.grid(column = 1, row = 0)
button.config(text = 'Check Number', command = check_number)

list_box = tk.Listbox(frame)
list_box.grid(row = 1, column = 0, columnspan = 2, sticky = 'ew')

window.mainloop()
