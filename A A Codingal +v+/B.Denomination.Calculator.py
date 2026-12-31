# activty 2

from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Bird Denomination Calculator")
root.configure(bg="lightyellow")
root.geometry("650x400")

upload = Image.open("cockatiel_pied.jpg")
upload = upload.resize((300, 100))
image = ImageTk.PhotoImage(upload)   

label = Label(root, image=image, bg = "light blue")
label.place(x=180, y=20)

label1 = Label(
    root,
    text="Hey user Welcome to the Bird Denomination Calculator",
    bg="light blue",
)
label1.place(relx=0.5, y=340, anchor = CENTER)

def msg():
    MsgBox = messagebox.showinfo(
        "ELLO",
        "do you want thr smart birby to calcolate your bird denomination?"

    )
    if MsgBox == "ok" or "sure" or "yes":
        topwin()

button1 = Button(
    root,
    text="Let the smart birby calculate the bird denomination",
    command=msg,
    bg = "light grey",
    fg = "white"
)
button1.place (x=260, y=360)

def topwin():
    top = Toplevel()
    top.title("Bird Denomination Calculator")
    top.configure(bg="yellow")
    top.geometry("600x350+50+50")

    label = Label(top, text=("""Enter the number amount all of birds your 
    birds cost in total 
    and with the power of average prices let this smart birby guess 
    how many pf each bird you have"""), bg="light blue")
    entry = Entry (top)
    lbl = Label(
        top,
        text ="here are the notes for each types of bird",
        bg = "grey"
    )

    l1 = Label(top, text="Macaw", bg = "red")
    l2 = Label(top, text="Cockatiel", bg = "light yellow" or "light grey")
    l3 = Label(top, text="Lovebird", bg = "blue")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    
    def calculator():
        try:
            amount =int(entry.get())

            note2000 = amount // 2000
            amount %= 2000

            note500 = amount // 500
            amount %= 500

            note100 = amount // 100
            amount %= 100

            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)

            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a valid integer.")

    btn = Button(
        top,
        text="Calculate",
        command=calculator,
        bg = "grey",
        fg = "white"

    )


    label.place(x=230,y=50)
    entry.place(x=200,y=80)
    btn.place(x=240,y=120)
    lbl.place(x=140,y=170)

    l1.place(x=180,y=200)
    l2.place(x=180,y=230)
    l3.place(x=180,y=260)

    t1.place(x=270,y=200)
    t2.place(x=270,y=230)
    t3.place(x=270,y=260)

    top.mainloop()
root.mainloop()