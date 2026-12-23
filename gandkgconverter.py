from tkinter import *

window=Tk()
window.geometry("600x600")
window.title("Kg and G converter")
window.config(background="light green")


def converter():
    kg = int(kginput.get())
    result = kg*1000
    kgoutput.config(text = str (result))
title = Label(window, text="converter", font=("arial", 30))
heading = Label(window, text="Kg to g", font=("arial", 30))
heading.place(x=50, y=100)
kginput = Entry(window, width=20, font=("arial", 20))
kginput.place(x=50, y=175)
kgbutton = Button(window, text="submit", font=("arial", 10), command=converter)
kgbutton.place(x=50, y=210)
kgoutput = Label(window, text="", font=("arial",20))
kgoutput.place(x=50, y= 240)

window = mainloop()