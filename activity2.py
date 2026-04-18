from tkinter import *

root=Tk()
root.title("Hello")
root.geometry("300x300")

def btn_command():
    txt.delete("1.0","end")
lbl=Label(root,text="why do you want to get in to Harvard?",bg="pink")

txt=Text(root,bg="pink")

btn=Button(root,text="Submit",command=btn_command,bg="pink")

lbl.pack()
txt.pack()
btn.pack()

root.mainloop()