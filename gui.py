from tkinter import *


root = Tk()

root.title("Supermarket Management System")

width = root.winfo_screenwidth()
height = root.winfo_screenheight()
root.minsize(width,height)
root.maxsize(width,height)
root.state('zoomed')
root.configure(background='#333333')
root.iconbitmap("img/download.ico")

def main():
    cust.pack_forget()
    form.pack_forget()
    dash.pack()

def customer():
    global cust,form
    dash.pack_forget()
    cust = Frame(root)
    cust.pack(anchor='nw',padx=20,pady=20)
    btn = Button(cust, text="Home",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=main)
    btn.pack()
    form = Frame(root,background='#333333')
    form.pack()
    label = Label(form, text="Customer Login",foreground="white",background="#333333",font=("Montserrat",35))
    label.pack()
    labelmno = Label(form, text="Mobile Number:",foreground="white",background="#333333",font=("Arial",15))
    labelmno.pack(pady=(25,0))
    mno = IntVar()
    mobileno = Entry(form,textvariable=mno)
    mobileno.pack(pady=20)
    labelpass = Label(form, text="Password:",foreground="white",background="#333333",font=("Arial",15))
    labelpass.pack(pady=(25,0))
    pwd = StringVar()
    paswd = Entry(form,textvariable=pwd,show='*')
    paswd.pack(pady=20)

dash = Frame(root,bg='#333333')
dash.pack()

headtext = Frame(dash,bg='#333333')
headtext.pack()
heading = Label(headtext,text="Welcome! to \n The Supermarket.",foreground="white",background="#333333",font=("Montserrat",35))
heading.pack(pady=(150,0))

btns = Frame(dash,bg='#333333')
btns.pack(pady = 50)

btn1 = Button(btns, text="Customer",padx=10,pady=10,font=('Arial',25),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=customer)
btn2 = Button(btns, text="Employee",padx=10,pady=10,font=('Arial',25),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff")
btn3 = Button(btns, text="Supplier",padx=20,pady=10,font=('Arial',25),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff")
btn4 = Button(btns, text="Admin",padx=35,pady=10,font=('Arial',25),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff")

btn1.grid(column=0,row=0,pady=10,padx=10)
btn2.grid(column=1,row=0,pady=10,padx=10)
btn3.grid(column=0,row=1,pady=10,padx=10)
btn4.grid(column=1,row=1,pady=10,padx=10)

root.mainloop()

