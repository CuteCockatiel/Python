# Activity 1 # cool # cool bird window # bird

from tkinter import *

root = Tk()
root.geometry("400x300")    
root.title("BottomBird")

def topwin():
    top = Toplevel()
    top.geometry("260x200")
    top.title("TopBird")

    l2 = Label(top, text="This is main bird window")
    l2.pack()

l = Label(root, text="This is main bird window")
btn = Button(root, text="""Click here for top bird window 
YEEEPPPPPPPPIIIEEEEEEEE""", command=topwin)
l.pack()
btn.pack()

root.mainloop()

 