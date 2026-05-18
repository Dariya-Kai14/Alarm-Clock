from tkinter import *
import random
window = Tk()
window.title("Alarm Clock")
window.geometry("300x600")
window.resizable(False, False)
def generate_alarms():
    alarms = list()
    a = 0
    b = 5
    string = ""
    for i in range(10):
        hour = random.randint(a, b)
        minute = random.randint(a, b)
        string = "0" + str(hour) +":"+"0" + str(minute)
        a +=6
        b +=6
        if b>=24:
            a = 0
            b = 5
        if minute >= 10 and hour >= 10:
            string = str(hour) +":" + str(minute)
        if minute < 10 and hour>=10:
            string = str(hour) +":"+"0" + str(minute)
        if minute >=10 and hour < 10:
            string = "0" + str(hour) +":" + str(minute)
        alarms.append(string)
    Listbox.insert(END, *alarms)
    Label.config(text=f'Number of alarmclocks: {Listbox.size()}')
def remove():
    indexes = Listbox.curselection()
    length = len(indexes)
    for i in range(length):
        Listbox.delete(indexes[1-i])
    Label1.config(text=f'Number of alarmclocks: {Listbox.size()}')
def new_window():
    new = Toplevel()
    new.title("Save")
    new.geometry("400x200")
    Label_save = Label(new, text="Enter new time")
    Label_save.pack()
    newalarm = Entry(new)
    newalarm.pack(padx=20, pady=10)
    button_change = Button(new, text="Save", padx = 60, pady= 5)
    button_change.pack(padx = 20, pady = 10)
    
Label1 = Label(window)
Label1.pack()
Listbox = Listbox(width = 30, height = 10, justify = CENTER, selectmode=EXTENDED)
Listbox.pack(padx=30, pady=7)
Button_random = Button(window, text="Random", padx=70, command = generate_alarms)
Button_random.pack()
Button_delete = Button(window, text="Delete an alarm", padx=50, command = remove)
Button_delete.pack(pady = 8)
Button_create = Button(window, text = "Create new alarm", command=new_window, padx = 50)
Button_create.pack()
window.mainloop()
