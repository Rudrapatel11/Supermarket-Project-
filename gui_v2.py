from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import tkinter
from PIL import Image, ImageTk
import password

class Main(Tk):
    def __init__(self):
        super().__init__()
        self.title("Supermarket Management System")

        width = self.winfo_screenwidth()
        height = self.winfo_screenheight()
        self.minsize(width,height)
        self.maxsize(width,height)
        self.state('zoomed')
        self.configure(background='#333333')
        self.iconbitmap("img/download.ico")
        self.dash = None
        self.cust = None
        self.form = None
        self.btn = None
        self.homepage = None
        self.table = None
        self.product = None
        self.checkout_frame = None
        self.menu = None
        self.order = None
        self.customers = None
        self.customer_manage = None
        self.search_page = None
        self.account = None

    def dashboard(self):
        if self.btn:
            self.btn.destroy()
        if self.homepage:
            self.homepage.destroy()
        if self.table:
            self.table.destroy()
        if self.product:
            self.product.destroy()
        if self.cust:
            self.cust.destroy()
        if self.form:
            self.form.destroy()
        if self.checkout_frame:
            self.checkout_frame.destroy()
        if self.menu:
            self.menu.destroy()
        if self.order:
            self.order.destroy()
        if self.table:
            self.table.destroy()
        if self.customers:
            self.customers.destroy()
        if self.search_page:
            self.search_page.destroy()
        if self.account:
            self.account.destroy()
        self.dash = Frame(self,bg='#333333')
        self.dash.pack()

        headtext = Frame(self.dash,bg='#333333')
        headtext.pack()
        heading = Label(headtext,text="Welcome! to \n MARTIX",foreground="white",background="#333333",font=("Montserrat",35))
        heading.pack(pady=(150,0))
        img = Image.open("img/logo.png")
        img = img.resize((200, 200))
        self.photo = ImageTk.PhotoImage(img)
        img_label = Label(headtext, image=self.photo, background="#333333")
        img_label.pack(pady=10, anchor='center')
        btns = Frame(self.dash,bg='#333333')
        btns.pack(pady = 10)

        btn1 = Button(btns, text="Customer",padx=10,pady=10,font=('Arial',25),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=self.customer)
        btn2 = Button(btns, text="Employee",padx=10,pady=10,font=('Arial',25),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=self.employee)
        btn3 = Button(btns, text="Supplier",padx=20,pady=10,font=('Arial',25),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=self.supplier)
        btn4 = Button(btns, text="Admin",padx=35,pady=10,font=('Arial',25),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=self.admin)

        btn1.grid(column=0,row=0,pady=10,padx=10)
        btn2.grid(column=1,row=0,pady=10,padx=10)
        btn3.grid(column=0,row=1,pady=10,padx=10)
        btn4.grid(column=1,row=1,pady=10,padx=10)

    def customer(self):
        if self.dash:
            self.dash.destroy()
        if self.form:
            self.form.destroy()
        if self.cust:
            self.cust.destroy()
        self.cust = Frame(self)
        self.cust.pack(anchor='nw',padx=20,pady=20)
        btn = Button(self.cust, text="Home",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=self.dashboard)
        btn.pack()
        self.form = Frame(self,background='#333333')
        self.form.pack()
        label = Label(self.form, text="Customer Login",foreground="white",background="#333333",font=("Montserrat",35))
        label.pack()
        labelmno = Label(self.form, text="Mobile Number:",foreground="white",background="#333333",font=("Arial",15))
        labelmno.pack(pady=(25,0))
        self.mno = StringVar()
        mobileno = Entry(self.form,textvariable=self.mno,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        mobileno.pack(pady=20)
        labelpass = Label(self.form, text="Password:",foreground="white",background="#333333",font=("Arial",15))
        labelpass.pack(pady=(25,0))
        self.pwd = StringVar()
        paswd = Entry(self.form,textvariable=self.pwd,show='*',font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        paswd.pack(pady=25)
        btn_login = Button(self.form,text="Login",font=('Arial', 16, 'bold'),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",cursor="hand2",command=lambda : Customer_login().login(self))
        btn_login.pack(pady=(40, 15), ipadx=50, ipady=8, fill='x')

        register_frame = Frame(self.form, bg='#333333')
        register_frame.pack(pady=10)

        lbl_register = Label(register_frame, text="Don't have an account? ", foreground="#aaaaaa", background="#333333", font=("Arial", 11))
        lbl_register.pack(side=LEFT)

        link_register = Label(register_frame, text="Create Account", foreground="#004cff",background="#333333", font=("Arial", 11, "underline"), cursor="hand2")
        link_register.pack(side=LEFT)

        def on_enter(e):
            link_register.config(foreground="#6694ff")

        def on_leave(e):
            link_register.config(foreground="#004cff")

        link_register.bind("<Enter>", on_enter)
        link_register.bind("<Leave>", on_leave)
        link_register.bind("<Button-1>", lambda e: Customer_login().register(self))
    
    def employee(self):
        if self.dash:
            self.dash.destroy()
        if self.cust:
            self.cust.destroy()
        if self.form:
            self.form.destroy()
        if self.order:
            self.order.destroy()

        if self.homepage:
            self.homepage.destroy()

        if self.menu:
            self.menu.destroy()
        if self.customers:
            self.customers.destroy()
        if self.account:
            self.account.destroy()

        self.cust = Frame(self)
        self.cust.pack(anchor='nw',padx=20,pady=20)
        btn = Button(self.cust, text="Home",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=self.dashboard)
        btn.pack()
        self.form = Frame(self,background='#333333')
        self.form.pack()
        label = Label(self.form, text="Employee Login",foreground="white",background="#333333",font=("Montserrat",35))
        label.pack()
        labelmno = Label(self.form, text="Employee ID:",foreground="white",background="#333333",font=("Arial",15))
        labelmno.pack(pady=(25,0))
        self.emp = StringVar()
        empid = Entry(self.form,textvariable=self.emp,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        empid.pack(pady=25)
        labelpass = Label(self.form, text="Password:",foreground="white",background="#333333",font=("Arial",15))
        labelpass.pack(pady=(25,0))
        self.pwd = StringVar()
        paswd = Entry(self.form,textvariable=self.pwd,show='*',font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        paswd.pack(pady=25)
        btn_login = Button(self.form,text="Login",font=('Arial', 16, 'bold'),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",cursor="hand2", command= lambda: Employee_login().login(self))
        btn_login.pack(pady=(40, 15), ipadx=50, ipady=8, fill='x')
        register_frame = Frame(self.form, bg='#333333')
        register_frame.pack(pady=10)

        lbl_register = Label(register_frame, text="Don't have your employee login? \n Please contact the Admin.", foreground="#aaaaaa", background="#333333", font=("Arial", 11))
        lbl_register.pack(side=LEFT)
    
    def supplier(self):
        if self.dash:
            self.dash.destroy()
        if self.cust:
            self.cust.destroy()
        if self.form:
            self.form.destroy()

        self.cust = Frame(self)
        self.cust.pack(anchor='nw', padx=20, pady=20)

        btn = Button(
            self.cust, text="Home", padx=5, pady=5,
            font=('Arial', 15), bg='#004cff',
            foreground='white', relief='flat', bd=0,
            activebackground="#6694ff",
            command=self.dashboard
        )
        btn.pack()

        self.form = Frame(self, background='#333333')
        self.form.pack()

        label = Label(
            self.form, text="Supplier Login",
            foreground="white", background="#333333",
            font=("Montserrat", 35)
        )
        label.pack()

        Label(
            self.form, text="Supplier ID:",
            foreground="white", background="#333333",
            font=("Arial", 15)
        ).pack(pady=(25, 0))

        # Store these on the Main window so login can access them
        self.sup = StringVar()

        Entry(
            self.form, textvariable=self.sup,
            font=('Arial', 14), bg='#444444',
            fg='white', insertbackground='white',
            relief='flat', bd=0
        ).pack(pady=20)

        Label(
            self.form, text="Password:",
            foreground="white", background="#333333",
            font=("Arial", 15)
        ).pack(pady=(15, 0))

        self.pwd = StringVar()

        Entry(
            self.form, textvariable=self.pwd,
            show='*', font=('Arial', 14),
            bg='#444444', fg='white',
            insertbackground='white',
            relief='flat', bd=0
        ).pack(pady=20)

        btn_login = Button(
            self.form, text="Login",
            font=('Arial', 16, 'bold'),
            bg='#004cff', foreground='white',
            relief='flat', bd=0,
            activebackground="#6694ff",
            cursor="hand2",
            command=lambda: Supplier_login().login(self)
        )
        btn_login.pack(pady=(30, 15), ipadx=50, ipady=8, fill='x')

        register_frame = Frame(self.form, bg='#333333')
        register_frame.pack(pady=10)

        Label(
            register_frame, text="New Supplier? ",
            foreground="#aaaaaa", background="#333333",
            font=("Arial", 11)
        ).pack(side=LEFT)

        link_register = Label(
            register_frame, text="Register",
            foreground="#004cff", background="#333333",
            font=("Arial", 11, "underline"),
            cursor="hand2"
        )
        link_register.pack(side=LEFT)

        link_register.bind(
            "<Enter>",
            lambda e: link_register.config(foreground="#6694ff")
        )
        link_register.bind(
            "<Leave>",
            lambda e: link_register.config(foreground="#004cff")
        )
        link_register.bind(
            "<Button-1>",
            lambda e: Supplier_login().register(self)
        )
        
    def admin(self):
        if self.dash:
            self.dash.destroy()
        self.cust = Frame(self)
        self.cust.pack(anchor='nw',padx=20,pady=20)
        btn = Button(self.cust, text="Home",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=self.dashboard)
        btn.pack()
        self.form = Frame(self,background='#333333')
        self.form.pack()
        label = Label(self.form, text="Admin Login",foreground="white",background="#333333",font=("Montserrat",35))
        label.pack()
        labelmno = Label(self.form, text="Username:",foreground="white",background="#333333",font=("Arial",15))
        labelmno.pack(pady=(25,0))
        self.mno = StringVar()
        mobileno = Entry(self.form,textvariable=self.mno,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        mobileno.pack(pady=25)
        labelpass = Label(self.form, text="Password:",foreground="white",background="#333333",font=("Arial",15))
        labelpass.pack(pady=(25,0))
        self.pwd = StringVar()
        paswd = Entry(self.form,textvariable=self.pwd,show='*',font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        paswd.pack(pady=25)
        btn_login = Button(self.form,text="Login",font=('Arial', 16, 'bold'),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",cursor="hand2", command= lambda: Admin_login().login(self))
        btn_login.pack(pady=(40, 15), ipadx=50, ipady=8, fill='x')


class Customer_login:
    def register(self,customer):
        if customer.cust:
            customer.cust.destroy()
        if customer.form:
            customer.form.destroy()
        customer.cust = Frame(customer)
        customer.cust.pack(anchor='nw',padx=20,pady=20)
        btn = Button(customer.cust, text="< Back",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command= lambda: customer.customer())
        btn.pack()
        customer.form = Frame(customer, background='#333333')
        customer.form.pack()
        label = Label(customer.form, text="Create Account", foreground="white", background="#333333", font=("Montserrat", 35))
        label.pack(pady=5)
        labelnme = Label(customer.form, text="Name:",foreground="white",background="#333333",font=("Arial",15))
        labelnme.pack(pady=5)
        self.name = StringVar()
        custname = Entry(customer.form,textvariable=self.name,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        custname.pack(pady=5)
        labelage = Label(customer.form, text="Age:",foreground="white",background="#333333",font=("Arial",15))
        labelage.pack(pady=5)
        self.age = StringVar()
        custage = Entry(customer.form,textvariable=self.age,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        custage.pack(pady=5)
        radio_container = Frame(customer.form, bg="#333333")
        radio_container.pack(pady=5)
        self.gender_var = StringVar(value="Male") # "Male" is set as the default choice
        
        gender_label = Label(radio_container, text="Select Gender:", foreground="white", background="#333333", font=("Arial", 15))
        gender_label.pack(pady=5)
        gender_options = [("Male", "M"), ("Female", "F"), ("Other", "O")]
        for text, value in gender_options:
            rb = Radiobutton(
                radio_container, 
                text=text, 
                variable=self.gender_var, 
                value=value,              
                font=('Arial', 12),
                bg='#333333',
                fg='white',
                activebackground='#333333',
                activeforeground='white',
                selectcolor='#444444', 
                indicatoron=0,                    
                padx=20,
                pady=8,
                bd=0,
                relief='sunken',
                highlightthickness=0    
            )
            rb.pack(anchor='w', padx=50, pady=2, side=LEFT)
        labelcty = Label(customer.form, text="City:",foreground="white",background="#333333",font=("Arial",15))
        labelcty.pack(pady=5)
        self.city = StringVar()
        custcity = Entry(customer.form,textvariable=self.city,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        custcity.pack(pady=5) 
        labelmno = Label(customer.form, text="Mobile Number:",foreground="white",background="#333333",font=("Arial",15))
        labelmno.pack(pady=5)
        self.mno = StringVar()
        mobileno = Entry(customer.form,textvariable=self.mno,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        mobileno.pack(pady=5)
        labelpass = Label(customer.form, text="Password:",foreground="white",background="#333333",font=("Arial",15))
        labelpass.pack(pady=5)
        self.pwd = StringVar()
        paswd = Entry(customer.form,textvariable=self.pwd,show='*',font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        paswd.pack(pady=5)
        labelpass = Label(customer.form, text="Re-enter Password:",foreground="white",background="#333333",font=("Arial",15))
        labelpass.pack(pady=5)
        self.repwd = StringVar()
        repaswd = Entry(customer.form,textvariable=self.repwd,show='*',font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        repaswd.pack(pady=5)
        
        btn_reg = Button(customer.form, text="Submit", font=('Arial', 16, 'bold'), bg='#004cff', foreground='white', relief='flat', bd=0, command=lambda:self.get_reg(customer))
        btn_reg.pack(pady=5, ipadx=50)
        
    def get_reg(self,wind):
        if self.name.get() == '' or self.gender_var.get()== '' or self.age.get()== '' or self.mno.get()=='' or self.city.get()=='':
            messagebox.showerror("Empty fields.","All Fields are required.")
        elif self.pwd.get() != self.repwd.get():
            messagebox.showerror("Incorrect Password.","The passwords do not match!")
        elif len(self.mno.get()) != 10:
            messagebox.showerror("Invalid Mobile Number.","The Mobile Number is not valid!")
        else:
            import password
            passwd = password.encrypt(self.pwd.get())
            import database
            database.insertcust(self.name.get(),self.gender_var.get(),self.age.get(),self.mno.get(),self.city.get(),passwd)
            messagebox.showinfo("Successful","Account created successfully. Please Login.")
            wind.customer()

    def login(self,window):
        if window.mno.get().isalpha():
            messagebox.showerror("ERROR!", "Invalid mobile number!")
        else:
            import password
            paswd = password.encrypt(window.pwd.get())
            import database
            if database.auth_cust(window.mno.get(),paswd)== "success":
                messagebox.showinfo("Successful", "Login Successful!")
                Customer().dashboard(window)
            else:
                messagebox.showerror("ERROR!", "Login Failed!")

class Employee_login:
    def login(self,window):
            if window.emp.get().isalpha():
                messagebox.showerror("ERROR!", "Invalid employee ID!")
            else:
                import password
                paswd = password.encrypt(window.pwd.get())
                import database
                if database.auth_emp(window.emp.get(),paswd)== "success":
                    messagebox.showinfo("Successful", "Login Successful!")
                    Employee().dashboard(window)
                else:
                    messagebox.showerror("ERROR!", "Login Failed!")

class Supplier_login:

    def register(self, window):

        if window.cust:
            window.cust.destroy()
        if window.form:
            window.form.destroy()

        window.cust = Frame(window)
        window.cust.pack(anchor='nw', padx=20, pady=20)

        Button(
            window.cust, text="< Back",
            padx=5, pady=5, font=('Arial', 15),
            bg='#004cff', foreground='white',
            relief='flat', bd=0,
            command=lambda: window.supplier()
        ).pack()

        window.form = Frame(window, background='#333333')
        window.form.pack()

        Label(
            window.form, text="Supplier Registration",
            foreground="white", background="#333333",
            font=("Montserrat", 30)
        ).pack(pady=10)

        def create_field(label_text, show=None):
            Label(
                window.form, text=label_text,
                foreground="white", background="#333333",
                font=("Arial", 13)
            ).pack(pady=(8, 2))

            variable = StringVar()

            Entry(
                window.form, textvariable=variable,
                show=show, font=('Arial', 13),
                bg='#444444', fg='white',
                insertbackground='white',
                relief='flat', bd=0, width=30
            ).pack(pady=5)

            return variable

        self.name = create_field("Supplier / Company Name:")
        self.contact = create_field("Contact Person:")
        self.phone = create_field("Phone Number:")
        self.email = create_field("Email Address:")
        self.city = create_field("City:")
        self.pwd = create_field("Password:", show='*')
        self.repwd = create_field("Confirm Password:", show='*')

        Button(
            window.form, text="Register",
            font=('Arial', 14, 'bold'),
            bg='#004cff', foreground='white',
            relief='flat', bd=0,
            cursor="hand2",
            command=lambda: self.get_reg(window)
        ).pack(pady=20, ipadx=35, ipady=6)

    def get_reg(self, window):

        name = self.name.get().strip()
        contact = self.contact.get().strip()
        phone = self.phone.get().strip()
        email = self.email.get().strip()
        city = self.city.get().strip()
        pwd = self.pwd.get()
        repwd = self.repwd.get()

        if not all([name, contact, phone, email, city, pwd, repwd]):
            messagebox.showerror(
                "Empty Fields",
                "Please fill in all the fields."
            )
            return

        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror(
                "Invalid Phone Number",
                "Enter a valid 10-digit phone number."
            )
            return

        if "@" not in email or "." not in email:
            messagebox.showerror(
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        if pwd != repwd:
            messagebox.showerror(
                "Password Error",
                "The passwords do not match."
            )
            return

        if len(pwd) < 6:
            messagebox.showerror(
                "Weak Password",
                "Please use a password with at least 6 characters."
            )
            return

        try:
            import password
            import database

            encrypted_pwd = password.encrypt(pwd)

            supplier_id = database.register_supplier(
                name,
                contact,
                int(phone),
                email,
                city,
                encrypted_pwd
            )

            messagebox.showinfo(
                "Registration Successful",
                f"Your Supplier Account has been created!\n\n"
                f"Your Supplier ID is: {supplier_id}\n\n"
                f"Please save this ID for login."
            )

            window.supplier()

        except Exception as e:
            messagebox.showerror(
                "Registration Failed",
                f"Could not create your account.\n\n{e}"
            )

    def login(self, window):

        supplier_id = window.sup.get().strip()
        raw_pwd = window.pwd.get()

        if not supplier_id.isdigit():
            messagebox.showerror(
                "Invalid Supplier ID",
                "Supplier ID must be numeric."
            )
            return

        if not raw_pwd:
            messagebox.showerror(
                "Missing Password",
                "Please enter your password."
            )
            return

        try:
            import password
            import database

            encrypted_pwd = password.encrypt(raw_pwd)

            result = database.auth_supplier(
                int(supplier_id),
                encrypted_pwd
            )

            if result == "success":
                messagebox.showinfo(
                    "Successful",
                    "Supplier Login Successful!"
                )

                Supplier().dashboard(window, int(supplier_id))

            else:
                messagebox.showerror(
                    "Login Failed",
                    "Incorrect Supplier ID or Password."
                )

        except Exception as e:
            messagebox.showerror(
                "Login Error",
                str(e)
            )

class Admin_login:
    def login(self, window):

        username = window.mno.get().strip()
        pwd = window.pwd.get()

        if not username or not pwd:
            messagebox.showerror(
                "Login Error",
                "Please enter both username and password."
            )
            return
        import database
        try:
            admin_id = database.auth_admin(
                username.strip(),
                pwd
            )

            if admin_id:
                self.admin_id = admin_id
                Admin().dashboard(window, username)
            else:
                messagebox.showerror(
                    "Login Failed",
                    "Incorrect username or password."
                )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )


class Customer:
    
    def dashboard(self,window):
        if window.cust:
            window.cust.destroy()
        if window.form:
            window.form.destroy()
        import database
        window.btn = Frame(window)
        window.btn.pack(anchor='nw',padx=20,pady=20)
        btn = Button(window.btn, text="Logout",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=lambda: window.dashboard())
        btn.pack()
        window.homepage = Frame(window,bg = "#333333")
        window.homepage.pack()
        label = Label(window.homepage, text="Welcome!",foreground="white",background="#333333",font=("Montserrat",35))
        label.pack()
        label2 = Label(window.homepage, text=database.custname(window.mno.get()),foreground="white",background="#333333",font=("Montserrat",35))
        label2.pack()
        window.product = Frame(window,background="#333333")
        window.product.pack(pady=10)
        p_id = Label(window.product, text="Product ID:", foreground="white", background="#333333")
        p_id.grid(column=0,row=0, padx=10)
        pid = StringVar()
        p_id = Entry(window.product,textvariable=pid,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        p_id.grid(column=1,row=0, padx=10)
        p_nme = Label(window.product, text="Product Name:", foreground="white", background="#333333")
        p_nme.grid(column=2,row=0, padx=10)
        pnme = StringVar()
        p_nme = Entry(window.product,textvariable=pnme,font=('Arial', 14),bg='#444444',fg='white',insertbackground='white',relief='flat',bd=0)
        p_nme.grid(column=3,row=0, padx=10)
        add = Button(window.product, text="Add...",padx=5,pady=0,font=('Arial',14),bg="#00ff00",foreground='white',relief='flat',bd=0,activebackground="#66ff66",activeforeground="#ffffff",command=lambda: add_values())
        add.grid(column=4,row=0, padx=10)
        remove_btn = Button(window.product, text="Remove", padx=5, pady=0, font=('Arial', 14), bg="#ff0000", foreground='white', relief='flat', bd=0, activebackground="#ff6666", activeforeground="#ffffff", command=lambda: remove_values())
        remove_btn.grid(column=5, row=0, padx=10)
        self.status = StringVar()
        self.status.set("Status: ")
        stats = Label(window.product, textvariable=self.status, foreground="white", background="#333333")
        stats.grid(column=0,row=1,columnspan=5)
        window.table = Frame(window)
        window.table.pack(anchor="center")
        self.tble = ttk.Treeview(window.table, columns=("id","name","rate","qty","amt"), show="headings")
        self.tble.heading("id",text="Product ID")
        self.tble.column("id",width=100,anchor="w")
        self.tble.heading("name",text="Product Name")
        self.tble.column("name",width=250,anchor="w")
        self.tble.heading("rate",text="Rate")
        self.tble.column("rate",width=70,anchor="w")
        self.tble.heading("qty",text="Qty.")
        self.tble.column("qty",width=50,anchor="w")
        self.tble.heading("amt",text="Amount")
        self.tble.column("amt",width=130,anchor="w")

        
        def add_values():
            val = None
            
            # 1. Fetch data from database based on inputs
            if pid.get().strip() != "":
                val = database.cart(pid.get().strip())
            elif pnme.get().strip() != "":
                val = database.cart(None, pnme.get().strip())
                
            if not val:
                self.status.set("Status: Product not found!")
                pid.set("")
                pnme.set("")
                return
            #print(val)
            p_id_val = val[0][0]
            p_name_val = val[0][1]
            p_rate_val = float(val[0][2])
            

            # 2. Check if product already exists in the Treeview
            for item in self.tble.get_children():
                current_values = self.tble.item(item, 'values')
                
                # Match found by Product ID
                if str(current_values[0]) == str(p_id_val):
                    new_qty = int(current_values[3]) + 1
                    new_amt = p_rate_val * new_qty
                    self.tble.item(item, values=(p_id_val, p_name_val, p_rate_val, new_qty, f"{new_amt:.2f}"))
                    self.status.set(f"Status: Updated quantity for {p_name_val}")
                
                    # Clear inputs
                    pid.set("")
                    pnme.set("")
                    self.update_subtotal()
                    return

            # 3. If product does not exist, add it as a new row
            initial_qty = 1
            initial_amt = p_rate_val * initial_qty
            self.tble.insert("", tkinter.END, values=(p_id_val, p_name_val, p_rate_val, initial_qty, f"{initial_amt:.2f}"))
            self.status.set(f"Status: Added {p_name_val} to cart")
            
            
            # Clear entry boxes for the next entry
            pid.set("")
            pnme.set("")
            self.update_subtotal()

        
        def remove_values():
        # Check if user manually selected a row in the table
            selected_item = self.tble.selection()
            
            if selected_item:
                # Case 1: Item is highlighted in table, remove it or decrease quantity
                current_values = self.tble.item(selected_item, 'values')
                p_id_val = current_values[0]
                p_name_val = current_values[1]
                p_rate_val = float(current_values[2])
                current_qty = int(current_values[3])
                
                if current_qty > 1:
                    # Reduce quantity by 1
                    new_qty = current_qty - 1
                    new_amt = p_rate_val * new_qty
                    self.tble.item(selected_item, values=(p_id_val, p_name_val, p_rate_val, new_qty, f"{new_amt:.2f}"))
                    self.status.set(f"Status: Reduced quantity for {p_name_val}")
                else:
                    self.tble.delete(selected_item)
                    self.status.set(f"Status: Removed {p_name_val} from cart")
            
            elif pid.get().strip() != "" or pnme.get().strip() != "":
                # Case 2: No item selected, but user typed an ID/Name into entry boxes to remove
                search_id = pid.get().strip()
                search_name = pnme.get().strip()
                
                for item in self.tble.get_children():
                    current_values = self.tble.item(item, 'values')
                    
                    # Match by typed ID or typed Name
                    if (search_id and str(current_values[0]) == search_id) or (search_name and str(current_values[1]).lower() == search_name.lower()):
                        current_qty = int(current_values[3])
                        p_rate_val = float(current_values[2])
                        
                        if current_qty > 1:
                            new_qty = current_qty - 1
                            new_amt = p_rate_val * new_qty
                            self.tble.item(item, values=(current_values[0], current_values[1], p_rate_val, new_qty, f"{new_amt:.2f}"))
                        else:
                            self.tble.delete(item)
                        
                        self.status.set("Status: Item updated/removed via text input")
                        break
                else:
                    self.status.set("Status: Item not found in cart to remove")
            else:
                self.status.set("Status: Please select an item or enter ID/Name to remove")
            pid.set("")
            pnme.set("")
            self.update_subtotal()

        self.tble.pack(fill="both", expand=True, padx=10, pady=10)
        
        # --- ADD THIS: Sub Total UI Section ---
        window.summary_frame = Frame(window.table, bg="#333333")
        window.summary_frame.pack(fill="x", anchor="e", padx=10, pady=(5, 10))

        # Variables to track text states
        self.subtotal_val = StringVar()
        self.cgst_val = StringVar()
        self.sgst_val = StringVar()
        self.total_val = StringVar()
        
        # Initialize values
        self.subtotal_val.set("0.00")
        self.cgst_val.set("0.00")
        self.sgst_val.set("0.00")
        self.total_val.set("0.00")

        lbl_sub_title = Label(window.summary_frame, text="Sub Total: $", font=('Arial', 12), fg='white', bg='#333333')
        lbl_sub_title.grid(row=0, column=0, sticky="e")
        lbl_sub_val = Label(window.summary_frame, textvariable=self.subtotal_val, font=('Arial', 12), fg='white', bg='#333333')
        lbl_sub_val.grid(row=0, column=1, sticky="e", padx=(10, 0))

        lbl_cgst_title = Label(window.summary_frame, text="CGST (9%): $", font=('Arial', 12), fg='#aaaaaa', bg='#333333')
        lbl_cgst_title.grid(row=1, column=0, sticky="e")
        lbl_cgst_val = Label(window.summary_frame, textvariable=self.cgst_val, font=('Arial', 12), fg='#aaaaaa', bg='#333333')
        lbl_cgst_val.grid(row=1, column=1, sticky="e", padx=(10, 0))

        lbl_sgst_title = Label(window.summary_frame, text="SGST (9%): $", font=('Arial', 12), fg='#aaaaaa', bg='#333333')
        lbl_sgst_title.grid(row=2, column=0, sticky="e")
        lbl_sgst_val = Label(window.summary_frame, textvariable=self.sgst_val, font=('Arial', 12), fg='#aaaaaa', bg='#333333')
        lbl_sgst_val.grid(row=2, column=1, sticky="e", padx=(10, 0))

        lbl_tot_title = Label(window.summary_frame, text="Total: $", font=('Arial', 14, 'bold'), fg='white', bg='#333333')
        lbl_tot_title.grid(row=3, column=0, sticky="e", pady=(5, 0))
        lbl_tot_val = Label(window.summary_frame, textvariable=self.total_val, font=('Arial', 14, 'bold'), fg='#00ff00', bg='#333333')
        lbl_tot_val.grid(row=3, column=1, sticky="e", padx=(10, 0), pady=(5, 0))

        window.summary_frame.columnconfigure(0, weight=1)

        window.checkout_frame = Frame(window, bg="#333333")
        window.checkout_frame.pack(pady=15)

        # Checkout Button
        checkout_btn = Button(
            window.checkout_frame, 
            text="PROCEED TO CHECKOUT", 
            padx=15, pady=8, 
            font=('Arial', 14, 'bold'), 
            bg="#ffff00", foreground='black', 
            relief='flat', bd=0, 
            activebackground="#ffff66",
            command=lambda: self.checkout(window)
        )
        checkout_btn.pack()

    def update_subtotal(self):
                sub_total = 0.0
                for item in self.tble.get_children():
                    values = self.tble.item(item, 'values')
                    try:
                        sub_total += float(values[4]) # index 4 is the 'amt' column
                    except (IndexError, ValueError):
                        continue
                
                # Calculate standard 9% CGST and 9% SGST (Adjust percentages if needed)
                cgst = sub_total * 0.09
                sgst = sub_total * 0.09
                grand_total = sub_total + cgst + sgst
                
                # Update UI labels
                self.subtotal_val.set(f"{sub_total:.2f}")
                self.cgst_val.set(f"{cgst:.2f}")
                self.sgst_val.set(f"{sgst:.2f}")
                self.total_val.set(f"{grand_total:.2f}")

    def checkout(self,window):
        cart_rows = self.tble.get_children()
        if not cart_rows:
            self.status.set("Status: Cannot checkout an empty cart!")
            return

        # 2. Gather master data info
        # Assumes window.mno.get() gives you the user identity token
        user_mno = window.mno.get() 
        grand_total = float(self.total_val.get())

        # 3. Restructure Treeview rows into a clean Python list of tuples
        items_list = []
        for row in cart_rows:
            vals = self.tble.item(row, 'values')
            p_id = int(vals[0])
            qty = int(vals[3])
            rate = float(vals[2])
            # print(vals)
            items_list.append((p_id, qty, rate))
            # print(items_list)
        try:
                import database
                # Call database function (we will create this in Step 3)
                order_id = database.save_order(user_mno, grand_total, items_list)
                
                # 5. Success cleanup
                self.status.set(f"Status: Order #{order_id} generated successfully!")
                
                # Clear all rows from the Treeview layout 
                for row in cart_rows:
                    self.tble.delete(row)
                
                # Reset billing layout numbers
                
                self.update_subtotal()
        except Exception as e:
                self.status.set(f"Status: Transaction Failed! {e}")

class Employee:
    def dashboard(self, window):

        import database

        # ==========================================
        # REMOVE OLD CONTENT PAGES
        # ==========================================

        pages = [
            "cust",
            "form",
            "order",
            "homepage",
            "customers",
            "search_page",
            "account",
            "stock",
            "customer_manage",
            "menu"
        ]

        for page in pages:

            widget = getattr(window, page, None)

            if widget:
                widget.destroy()
                setattr(window, page, None)

        window.menu = Frame(window, bg="#004cff")
        window.menu.pack(anchor='nw',ipadx=70,ipady=50, fill= BOTH, side=LEFT)
        head = Label(window.menu, text="Menu", pady= 15, foreground= "white", bg= "#002b8f", font=('Arial',15))
        head.pack(side= TOP, fill = X)
        home = Button(window.menu, text="Home",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff", command=lambda: self.dashboard(window))
        home.pack(fill = X, pady= 20, side=TOP)
        orders = Button(window.menu, text="Orders",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff", command=lambda: self.order(window))
        orders.pack(fill = X, pady= 20, side=TOP)
        customers = Button(window.menu, text="Customers",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff", command= lambda: self.customers(window))
        customers.pack(fill = X, pady=20, side=TOP)
        search = Button(window.menu, text="Search",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff", command = lambda: self.search(window))
        search.pack(fill = X, pady= 20, side=TOP)
        acc = Button(window.menu, text="My Account",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff", command= lambda: self.my_account(window))
        acc.pack(fill = X, pady= 20, side=TOP)
        btn = Button(window.menu, text="Logout",padx=5,pady=5,font=('Arial',15),bg='#004cff',foreground='white',relief='flat',bd=0,activebackground="#6694ff",activeforeground="#ffffff",command=lambda: window.dashboard())
        btn.pack(fill = X, pady= (0,20), side=BOTTOM)

        # ==========================================
        # DASHBOARD
        # ==========================================

        window.homepage = Frame(
            window,
            bg="#252525"
        )

        window.homepage.pack(
            fill=BOTH,
            expand=True,
            padx=30,
            pady=25
        )

        # ==========================================
        # WELCOME HEADER
        # ==========================================

        Label(
            window.homepage,
            text="Employee Dashboard",
            fg="white",
            bg="#252525",
            font=("Montserrat", 27, "bold")
        ).pack(anchor="w")

        Label(
            window.homepage,
            text=f"Welcome back, {database.empname(window.emp.get())}!",
            fg="#aaaaaa",
            bg="#252525",
            font=("Arial", 13)
        ).pack(anchor="w", pady=(5, 25))

        # ==========================================
        # FETCH ORDERS
        # ==========================================

        orders = database.orders()

        orders = sorted(
            orders,
            key=lambda x: int(x[0]),
            reverse=True
        )

        pending = 0
        completed = 0

        order_details = []

        for row in orders:

            order_id = row[0]
            customer = row[1]
            amount = row[2]

            order_status = database.get_order_status(order_id)

            order_details.append((
                order_id,
                customer,
                amount,
                order_status
            ))

            if str(order_status).lower() in [
                "packed",
                "delivered",
                "completed"
            ]:
                completed += 1

            elif str(order_status).lower() != "cancelled":
                pending += 1

        total_orders = len(orders)

        # ==========================================
        # SUMMARY CARDS
        # ==========================================

        cards = Frame(
            window.homepage,
            bg="#252525"
        )

        cards.pack(
            fill=X,
            pady=10
        )

        def create_card(parent, heading, value, colour):

            card = Frame(
                parent,
                bg="#383838",
                padx=20,
                pady=18
            )

            card.pack(
                side=LEFT,
                fill=BOTH,
                expand=True,
                padx=7
            )

            Label(
                card,
                text=heading,
                fg="#bbbbbb",
                bg="#383838",
                font=("Arial", 12)
            ).pack(anchor="w")

            Label(
                card,
                text=str(value),
                fg=colour,
                bg="#383838",
                font=("Montserrat", 25, "bold")
            ).pack(anchor="w", pady=(8, 0))

        create_card(
            cards,
            "Total Orders",
            total_orders,
            "#ffffff"
        )

        create_card(
            cards,
            "Pending Orders",
            pending,
            "#ffbd4a"
        )

        create_card(
            cards,
            "Completed Orders",
            completed,
            "#45d483"
        )

        # ==========================================
        # LATEST ORDERS
        # ==========================================

        Label(
            window.homepage,
            text="Latest Orders",
            fg="white",
            bg="#252525",
            font=("Montserrat", 19, "bold")
        ).pack(
            anchor="w",
            pady=(30, 15)
        )

        order_frame = Frame(
            window.homepage,
            bg="#252525"
        )

        order_frame.pack(
            fill=BOTH,
            expand=True
        )

        # TABLE HEADER

        header = Frame(
            order_frame,
            bg="#002b8f"
        )

        header.pack(fill=X)

        headings = [
            ("Order ID", 12),
            ("Customer", 25),
            ("Amount", 15),
            ("Status", 18)
        ]

        for heading, width in headings:

            Label(
                header,
                text=heading,
                fg="white",
                bg="#002b8f",
                font=("Arial", 11, "bold"),
                width=width,
                anchor="w"
            ).pack(
                side=LEFT,
                padx=8,
                pady=10
            )

        # ORDER ROWS

        if not order_details:

            Label(
                order_frame,
                text="No orders have been placed yet.",
                fg="#aaaaaa",
                bg="#252525",
                font=("Arial", 12)
            ).pack(pady=25)

        else:

            for order_id, customer, amount, order_status in order_details[:5]:

                row = Frame(
                    order_frame,
                    bg="#383838"
                )

                row.pack(
                    fill=X,
                    pady=2
                )

                Label(
                    row,
                    text=str(order_id),
                    fg="white",
                    bg="#383838",
                    width=12,
                    anchor="w",
                    font=("Arial", 10)
                ).pack(side=LEFT, padx=8, pady=10)

                Label(
                    row,
                    text=str(customer),
                    fg="white",
                    bg="#383838",
                    width=25,
                    anchor="w",
                    font=("Arial", 10)
                ).pack(side=LEFT, padx=8)

                Label(
                    row,
                    text=f"₹{float(amount):.2f}",
                    fg="white",
                    bg="#383838",
                    width=15,
                    anchor="w",
                    font=("Arial", 10)
                ).pack(side=LEFT, padx=8)

                Label(
                    row,
                    text=str(order_status),
                    fg="#ffbd4a" if str(order_status).lower() != "packed"
                    else "#45d483",
                    bg="#383838",
                    width=18,
                    anchor="w",
                    font=("Arial", 10, "bold")
                ).pack(side=LEFT, padx=8)

                Button(
                    row,
                    text="Manage",
                    font=("Arial", 9),
                    bg="#004cff",
                    fg="white",
                    relief="flat",
                    bd=0,
                    padx=12,
                    cursor="hand2",
                    command=lambda oid=order_id: self.order(window, oid)
                ).pack(
                    side=RIGHT,
                    padx=15
                )
    
    def order(self, window, selected_order_id=None):
        def add_order_row(window, order_id, customer_name, amount):
        
            # ---------------------------------------------------------
            # CREATE ONE COMPLETE ROW
            # ---------------------------------------------------------
        
                    row_frame = Frame(
                        self.rows_container,
                        bg="#444444"
                    )
        
                    row_frame.pack(
                        fill="x",
                        pady=1
                    )
        
                    # ---------------------------------------------------------
                    # ORDER ID
                    # ---------------------------------------------------------
        
                    Label(
                        row_frame,
                        text=order_id,
                        bg="#444444",
                        fg="white",
                        font=("Arial", 11),
                        width=12,
                        anchor="w"
                    ).grid(
                        row=0,
                        column=0,
                        padx=10,
                        pady=8
                    )
        
                    # ---------------------------------------------------------
                    # CUSTOMER
                    # ---------------------------------------------------------
        
                    Label(
                        row_frame,
                        text=customer_name,
                        bg="#444444",
                        fg="white",
                        font=("Arial", 11),
                        width=25,
                        anchor="w"
                    ).grid(
                        row=0,
                        column=1,
                        padx=10,
                        pady=8
                    )
        
                    # ---------------------------------------------------------
                    # AMOUNT
                    # ---------------------------------------------------------
        
                    Label(
                        row_frame,
                        text=f"₹{amount:.2f}",
                        bg="#444444",
                        fg="white",
                        font=("Arial", 11),
                        width=15,
                        anchor="w"
                    ).grid(
                        row=0,
                        column=2,
                        padx=10,
                        pady=8
                    )
        
                    # ---------------------------------------------------------
                    # MANAGE
                    # ---------------------------------------------------------
        
                    manage = Label(
                        row_frame,
                        text="Manage...",
                        bg="#444444",
                        fg="blue",
                        font=("Arial", 11, "underline"),
                        cursor="hand2",
                        width=15,
                        anchor="w"
                    )
        
                    manage.grid(
                        row=0,
                        column=3,
                        padx=10,
                        pady=8
                    )
        
                    # ---------------------------------------------------------
                    # CLICK EVENT
                    # ---------------------------------------------------------
        
                    manage.bind(
                        "<Button-1>",
                        lambda event:
                        manage_order(
                            window,
                            order_id,
                            customer_name,
                            amount
                        )
                    )
        
                    # ---------------------------------------------------------
                    # STORE ROW
                    # ---------------------------------------------------------
        
                    self.order_rows.append(
                        row_frame
                    )
        
        def clear_order_rows():

            for row in self.order_rows:
                row.destroy()

            self.order_rows.clear()
    
        def manage_order(window, order_id, customer_name, total):

            import database

            # Destroy order list
            if window.order:
                window.order.destroy()

            if window.table:
                window.table.destroy()

            # ---------------------------------------------------------
            # MAIN MANAGEMENT FRAME
            # ---------------------------------------------------------

            window.order = Frame(
                window,
                bg="#333333"
            )

            window.order.pack(
                pady=35,
                padx=50,
                fill="both",
                expand=True
            )

            # ---------------------------------------------------------
            # HEADER
            # ---------------------------------------------------------

            Label(
                window.order,
                text=f"Manage Order #{order_id}",
                fg="white",
                bg="#333333",
                font=("Montserrat", 26, "bold")
            ).pack(
                pady=(10, 5)
            )

            Label(
                window.order,
                text=f"Customer: {customer_name}",
                fg="white",
                bg="#333333",
                font=("Arial", 14)
            ).pack(
                pady=3
            )

            Label(
                window.order,
                text=f"Order Total: ₹{float(total):.2f}",
                fg="white",
                bg="#333333",
                font=("Arial", 14)
            ).pack(
                pady=3
            )

            # ---------------------------------------------------------
            # ORDER STATUS
            # ---------------------------------------------------------

            current_status = database.get_order_status(order_id)

            self.order_status = StringVar()

            self.order_status.set(
                f"Order Status: {current_status}"
            )

            Label(
                window.order,
                textvariable=self.order_status,
                fg="#00ff00",
                bg="#333333",
                font=("Arial", 14, "bold")
            ).pack(
                pady=15
            )

            # ---------------------------------------------------------
            # ITEMS TABLE
            # ---------------------------------------------------------

            table_frame = Frame(
                window.order,
                bg="#333333"
            )

            table_frame.pack(
                fill="both",
                expand=True,
                padx=80,
                pady=10
            )

            self.item_table = ttk.Treeview(
                table_frame,
                columns=(
                    "product_id",
                    "product",
                    "quantity",
                    "price",
                    "packing"
                ),
                show="headings",
                height=10
            )

            self.item_table.heading(
                "product_id",
                text="Product ID"
            )

            self.item_table.heading(
                "product",
                text="Product"
            )

            self.item_table.heading(
                "quantity",
                text="Quantity"
            )

            self.item_table.heading(
                "price",
                text="Price / Unit"
            )

            self.item_table.heading(
                "packing",
                text="Packing Status"
            )

            self.item_table.column(
                "product_id",
                width=100,
                anchor="center"
            )

            self.item_table.column(
                "product",
                width=300,
                anchor="w"
            )

            self.item_table.column(
                "quantity",
                width=100,
                anchor="center"
            )

            self.item_table.column(
                "price",
                width=130,
                anchor="center"
            )

            self.item_table.column(
                "packing",
                width=150,
                anchor="center"
            )

            self.item_table.pack(
                fill="both",
                expand=True
            )

            # ---------------------------------------------------------
            # LOAD ORDER ITEMS
            # ---------------------------------------------------------

            items = database.get_order_items(order_id)

            for item in items:

                # Expected:
                # product_id, product_name, quantity,
                # price_per_unit, packed

                packed = item[4]

                if packed:
                    packing_status = "✓ Packed"
                else:
                    packing_status = "Pending"

                self.item_table.insert(
                    "",
                    tkinter.END,
                    values=(
                        item[0],
                        item[1],
                        item[2],
                        f"₹{float(item[3]):.2f}",
                        packing_status
                    )
                )

            # ---------------------------------------------------------
            # BUTTON AREA
            # ---------------------------------------------------------

            button_frame = Frame(
                window.order,
                bg="#333333"
            )

            button_frame.pack(
                pady=20
            )

            # Mark individual item packed
            Button(
                button_frame,
                text="Mark Item Packed",
                padx=15,
                pady=8,
                font=("Arial", 13),
                bg="#0099ff",
                fg="white",
                relief="flat",
                bd=0,
                activebackground="#66bbff",
                command=lambda:
                mark_item_packed(order_id)
            ).grid(
                row=0,
                column=0,
                padx=10
            )

            # Mark entire order packed
            Button(
                button_frame,
                text="📦 Mark Order Packed",
                padx=15,
                pady=8,
                font=("Arial", 13, "bold"),
                bg="#00cc00",
                fg="white",
                relief="flat",
                bd=0,
                activebackground="#66ff66",
                command=lambda:
                mark_order_packed(
                    window,
                    order_id,
                    customer_name,
                    total)
            ).grid(
                row=0,
                column=1,
                padx=10
            )

            # Back button
            Button(
                button_frame,
                text="← Back to Orders",
                padx=15,
                pady=8,
                font=("Arial", 13),
                bg="#555555",
                fg="white",
                relief="flat",
                bd=0,
                activebackground="#777777",
                command=lambda:
                self.order(window)
            ).grid(
                row=0,
                column=2,
                padx=10
            )
        
        def mark_item_packed(order_id):

            import database

            selected = self.item_table.selection()

            if not selected:
                messagebox.showwarning(
                    "No Item Selected",
                    "Please select an item first."
                )
                return

            selected_item = selected[0]

            values = self.item_table.item(
                selected_item,
                "values"
            )

            product_id = values[0]

            if values[4] == "✓ Packed":
                messagebox.showinfo(
                    "Already Packed",
                    "This item has already been packed."
                )
                return

            # Update database and check the result
            result = database.mark_item_packed(
                order_id,
                product_id
            )

            if result == "insufficient_stock":
                messagebox.showwarning(
                    "Insufficient Stock",
                    "Not enough stock available to pack this item."
                )
                return

            elif result == "already_packed":
                messagebox.showinfo(
                    "Already Packed",
                    "This item has already been packed."
                )
                return

            elif result == "item_not_found":
                messagebox.showerror(
                    "Error",
                    "Order item not found."
                )
                return

            elif result == "product_not_found":
                messagebox.showerror(
                    "Error",
                    "Product not found in inventory."
                )
                return

            elif result != "success":
                messagebox.showerror(
                    "Error",
                    "Something went wrong while packing the item."
                )
                return

            # Update GUI only after successful database update
            self.item_table.item(
                selected_item,
                values=(
                    values[0],
                    values[1],
                    values[2],
                    values[3],
                    "✓ Packed"
                )
            )

        def mark_order_packed(window, order_id, customer_name, total):

            import database

            # Check whether every item is packed
            if not database.all_items_packed(order_id):

                messagebox.showwarning(
                    "Items Still Pending",
                    "Please pack all items before marking the order as packed."
                )

                return

            database.update_order_status(
                order_id,
                "Packed"
            )

            self.order_status.set(
                "Order Status: Packed"
            )

            messagebox.showinfo(
                "Order Packed",
                f"Order #{order_id} has been packed successfully."
            )
        
        import database

        self.current_window = window

        if window.homepage:
            window.homepage.destroy()

        if window.order:
            window.order.destroy()

        if window.table:
            window.table.destroy()
        if window.customers:
            window.customers.destroy()
        if window.search_page:
            window.search_page.destroy()
        if window.account:
            window.account.destroy()

        # =========================================================
        # MAIN ORDER FRAME
        # =========================================================

        window.order = Frame(
            window,
            bg="#333333"
        )
        window.order.pack(
            fill="both",
            expand=True,
            padx=50,
            pady=40
        )

        # =========================================================
        # SEARCH AREA
        # =========================================================

        search_frame = Frame(
            window.order,
            bg="#333333"
        )
        search_frame.pack(
            pady=(0, 10)
        )

        Label(
            search_frame,
            text="Order ID:",
            fg="white",
            bg="#333333",
            font=("Arial", 11)
        ).grid(
            row=0,
            column=0,
            padx=10
        )

        oid = StringVar()

        Entry(
            search_frame,
            textvariable=oid,
            font=("Arial", 14),
            bg="#444444",
            fg="white",
            insertbackground="white",
            relief="flat",
            bd=0
        ).grid(
            row=0,
            column=1,
            padx=10
        )

        # =========================================================
        # STATUS
        # =========================================================

        self.status = StringVar()
        self.status.set("Status: ")

        Label(
            window.order,
            textvariable=self.status,
            fg="white",
            bg="#333333",
            font=("Arial", 11)
        ).pack(
            pady=(0, 15)
        )

        # =========================================================
        # ORDER LIST CONTAINER
        # =========================================================

        window.table = Frame(
            window.order,
            bg="#333333"
        )

        window.table.pack(
            fill="both",
            expand=True
        )

        # This stores the actual order-row Frames
        self.order_rows = []

        # =========================================================
        # HEADER
        # =========================================================

        header = Frame(
            window.table,
            bg="#222222"
        )
        header.pack(
            fill="x"
        )

        Label(
            header,
            text="Order ID",
            bg="#222222",
            fg="white",
            font=("Arial", 11, "bold"),
            width=12,
            anchor="w"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=8
        )

        Label(
            header,
            text="Customer Name",
            bg="#222222",
            fg="white",
            font=("Arial", 11, "bold"),
            width=25,
            anchor="w"
        ).grid(
            row=0,
            column=1,
            padx=10,
            pady=8
        )

        Label(
            header,
            text="Amount",
            bg="#222222",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15,
            anchor="w"
        ).grid(
            row=0,
            column=2,
            padx=10,
            pady=8
        )

        Label(
            header,
            text="Action",
            bg="#222222",
            fg="white",
            font=("Arial", 11, "bold"),
            width=15,
            anchor="w"
        ).grid(
            row=0,
            column=3,
            padx=10,
            pady=8
        )

        # =========================================================
        # ROW CONTAINER
        # =========================================================

        self.rows_container = Frame(
            window.table,
            bg="#333333"
        )

        self.rows_container.pack(
            fill="both",
            expand=True
        )

        # =========================================================
        # FUNCTIONS
        # =========================================================

        def search_val():

            value = oid.get().strip()

            if value == "":
                self.status.set(
                    "Status: Please enter an Order ID!"
                )
                return

            try:
                search_id = int(value)
            except ValueError:
                self.status.set(
                    "Status: Invalid Order ID!"
                )
                return

            # Remove old rows
            clear_order_rows()

            found = False

            for row in orders:

                if int(row[0]) == search_id:

                    add_order_row(
                        window,
                        row[0],
                        row[1],
                        float(row[2])
                    )

                    self.status.set(
                        "Status: Order Found!"
                    )

                    found = True
                    break

            if not found:

                self.status.set(
                    "Status: Order Not Found!"
                )

        def clear_val():

            oid.set("")

            clear_order_rows()

            for row in orders:

                add_order_row(
                    window,
                    row[0],
                    row[1],
                    float(row[2])
                )

            self.status.set(
                "Status: "
            )

        # =========================================================
        # SEARCH BUTTON
        # =========================================================

        Button(
            search_frame,
            text="Search...",
            padx=5,
            pady=0,
            font=("Arial", 14),
            bg="#00ff00",
            fg="white",
            relief="flat",
            bd=0,
            activebackground="#66ff66",
            activeforeground="white",
            command=search_val
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        # =========================================================
        # CLEAR BUTTON
        # =========================================================

        Button(
            search_frame,
            text="Clear",
            padx=5,
            pady=0,
            font=("Arial", 14),
            bg="#ff0000",
            fg="white",
            relief="flat",
            bd=0,
            activebackground="#ff6666",
            activeforeground="white",
            command=clear_val
        ).grid(
            row=0,
            column=3,
            padx=10
        )

        # =========================================================
        # LOAD ALL ORDERS
        # =========================================================

        orders = database.orders()

        for row in orders:
            add_order_row(
                window,
                row[0],
                row[1],
                float(row[2])
            )

                # Open a specific order directly if requested
        if selected_order_id is not None:

            for row in orders:

                if str(row[0]) == str(selected_order_id):

                    manage_order(
                        window,
                        row[0],
                        row[1],
                        float(row[2])
                    )

                    break

    def customers(self, window, selected_cust_id=None):

        import database

        # ---------------------------------------------------------
        # REMOVE PREVIOUS PAGE
        # ---------------------------------------------------------

        if window.homepage:
            window.homepage.destroy()

        if window.order:
            window.order.destroy()

        if window.customers:
            window.customers.destroy()
        if window.search_page:
            window.search_page.destroy()
        if window.account:
            window.account.destroy()

        # ---------------------------------------------------------
        # MAIN CUSTOMER FRAME
        # ---------------------------------------------------------

        window.customers = Frame(
            window,
            bg="#333333"
        )

        window.customers.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=30
        )


        # ----------------------------------------
        # Title
        # ----------------------------------------

        Label(
            window.customers,
            text="Manage Customers",
            font=("Arial", 24, "bold"),
            fg="white",
            bg="#333333"
        ).pack(
            pady=(0, 20)
        )


        # ----------------------------------------
        # Search Area
        # ----------------------------------------

        search_frame = Frame(
            window.customers,
            bg="#333333"
        )

        search_frame.pack(
            fill="x",
            pady=(0, 15)
        )


        Label(
            search_frame,
            text="Search by:",
            font=("Arial", 12),
            fg="white",
            bg="#333333"
        ).pack(
            side="left",
            padx=(0, 8)
        )


        search_type = StringVar()
        search_type.set("Customer ID")


        search_box = ttk.Combobox(
            search_frame,
            textvariable=search_type,
            values=[
                "Customer ID",
                "Name",
                "Mobile Number"
            ],
            state="readonly",
            font=("Arial", 12),
            width=18
        )

        search_box.pack(
            side="left",
            padx=5
        )


        search_value = StringVar()


        search_entry = Entry(
            search_frame,
            textvariable=search_value,
            font=("Arial", 13),
            bg="#444444",
            fg="white",
            insertbackground="white",
            relief="flat",
            bd=0,
            width=25
        )

        search_entry.pack(
            side="left",
            padx=10,
            ipady=5
        )


        # ----------------------------------------
        # Customer Status
        # ----------------------------------------

        self.status = StringVar()
        self.status.set("Status: ")


        Label(
            window.customers,
            textvariable=self.status,
            font=("Arial", 11),
            fg="#cccccc",
            bg="#333333",
            anchor="w"
        ).pack(
            fill="x",
            pady=(0, 10)
        )


        # ----------------------------------------
        # Customer Table
        # ----------------------------------------

        table_frame = Frame(
            window.customers,
            bg="#333333"
        )

        table_frame.pack(
            fill="both",
            expand=True
        )


        # ----------------------------------------
        # Table Header
        # ----------------------------------------

        header = Frame(
            table_frame,
            bg="#222222",
            height=45
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)


        Label(
            header,
            text="Customer ID",
            font=("Arial", 11, "bold"),
            fg="white",
            bg="#222222",
            width=15,
            anchor="w"
        ).pack(
            side="left",
            padx=15
        )


        Label(
            header,
            text="Customer Name",
            font=("Arial", 11, "bold"),
            fg="white",
            bg="#222222",
            width=30,
            anchor="w"
        ).pack(
            side="left",
            padx=15
        )


        Label(
            header,
            text="Mobile Number",
            font=("Arial", 11, "bold"),
            fg="white",
            bg="#222222",
            width=20,
            anchor="w"
        ).pack(
            side="left",
            padx=15
        )


        Label(
            header,
            text="Action",
            font=("Arial", 11, "bold"),
            fg="white",
            bg="#222222",
            width=15,
            anchor="center"
        ).pack(
            side="right",
            padx=15
        )


        # ----------------------------------------
        # Scrollable Customer Area
        # ----------------------------------------

        list_frame = Frame(
            table_frame,
            bg="#333333"
        )

        list_frame.pack(
            fill="both",
            expand=True
        )


        # Keep track of customer rows
        self.customer_rows = []


        # ----------------------------------------
        # Clear Customer Rows
        # ----------------------------------------

        def clear_customer_rows():

            for row_frame in self.customer_rows:
                row_frame.destroy()

            self.customer_rows.clear()


        # ----------------------------------------
        # Add Customer Row
        # ----------------------------------------

        def add_customer_row(cust_id, name, mno):

            row_frame = Frame(
                list_frame,
                bg="#444444",
                height=45
            )

            row_frame.pack(
                fill="x",
                pady=1
            )

            row_frame.pack_propagate(False)


            # Customer ID
            Label(
                row_frame,
                text=str(cust_id),
                font=("Arial", 11),
                fg="white",
                bg="#444444",
                width=15,
                anchor="w"
            ).pack(
                side="left",
                padx=15
            )


            # Customer Name
            Label(
                row_frame,
                text=str(name),
                font=("Arial", 11),
                fg="white",
                bg="#444444",
                width=30,
                anchor="w"
            ).pack(
                side="left",
                padx=15
            )


            # Mobile Number
            Label(
                row_frame,
                text=str(mno),
                font=("Arial", 11),
                fg="white",
                bg="#444444",
                width=20,
                anchor="w"
            ).pack(
                side="left",
                padx=15
            )


            # Manage
            manage_button = Button(
                row_frame,
                text="Manage...",
                font=("Arial", 10, "underline"),
                fg="#00aaff",
                bg="#444444",
                activebackground="#444444",
                activeforeground="#66ccff",
                relief="flat",
                bd=0,
                cursor="hand2",
                command=lambda: manage_customer(cust_id)
            )

            manage_button.pack(
                side="right",
                padx=15
            )


            # Store row
            self.customer_rows.append(row_frame)


        # ----------------------------------------
        # Search Customer
        # ----------------------------------------

        def search_customer():

            value = search_value.get().strip()
            method = search_type.get()


            if value == "":

                self.status.set(
                    "Status: Please enter a search value!"
                )

                return


            # Remove current rows
            clear_customer_rows()


            customer_list = database.customers()

            found = False


            for row in customer_list:

                cust_id = row[0]
                name = row[1]
                mno = row[4]


                # ----------------------------
                # Search by Customer ID
                # ----------------------------

                if method == "Customer ID":

                    if str(cust_id) == value:

                        add_customer_row(
                            cust_id,
                            name,
                            mno
                        )

                        found = True

                        break


                # ----------------------------
                # Search by Name
                # ----------------------------

                elif method == "Name":

                    if name.lower() == value.lower():

                        add_customer_row(
                            cust_id,
                            name,
                            mno
                        )

                        found = True


                # ----------------------------
                # Search by Mobile
                # ----------------------------

                elif method == "Mobile Number":

                    if str(mno) == value:

                        add_customer_row(
                            cust_id,
                            name,
                            mno
                        )

                        found = True

                        break


            # --------------------------------
            # Search Status
            # --------------------------------

            if found:

                self.status.set(
                    "Status: Customer Found!"
                )

            else:

                self.status.set(
                    "Status: Customer Not Found!"
                )


        # ----------------------------------------
        # Clear Search
        # ----------------------------------------

        def clear_customer_search():

            search_value.set("")

            clear_customer_rows()


            customer_list = database.customers()


            for row in customer_list:

                add_customer_row(
                    row[0],
                    row[1],
                    row[4]
                )


            self.status.set(
                "Status: "
            )


        # ----------------------------------------
        # Search Button
        # ----------------------------------------

        Button(
            search_frame,
            text="Search...",
            padx=12,
            pady=4,
            font=("Arial", 11),
            bg="#00aa00",
            fg="white",
            relief="flat",
            bd=0,
            activebackground="#00cc00",
            activeforeground="white",
            cursor="hand2",
            command=search_customer
        ).pack(
            side="left",
            padx=5
        )


        # ----------------------------------------
        # Clear Button
        # ----------------------------------------

        Button(
            search_frame,
            text="Clear",
            padx=12,
            pady=4,
            font=("Arial", 11),
            bg="#cc0000",
            fg="white",
            relief="flat",
            bd=0,
            activebackground="#ee0000",
            activeforeground="white",
            cursor="hand2",
            command=clear_customer_search
        ).pack(
            side="left",
            padx=5
        )


        # ----------------------------------------
        # Load Customers Initially
        # ----------------------------------------
        import database
        customer_list = database.customers()


        for row in customer_list:

            add_customer_row(
                row[0],
                row[1],
                row[4]
            )
            # ----------------------------------------
    # Manage Customer
    # ----------------------------------------

        def manage_customer(cust_id):

            # Remove customer list page
            window.customers.destroy()
            window.customers = None


            # ----------------------------------------
            # Main Manage Customer Page
            # ----------------------------------------

            window.customer_manage = Frame(
                window,
                bg="#333333"
            )

            window.customer_manage.pack(
                fill="both",
                expand=True,
                padx=60,
                pady=40
            )


            # ----------------------------------------
            # Title
            # ----------------------------------------

            Label(
                window.customer_manage,
                text="Manage Customer",
                font=("Arial", 25, "bold"),
                fg="white",
                bg="#333333"
            ).pack(
                pady=(0, 30)
            )


            # ----------------------------------------
            # Get Customer Data
            # ----------------------------------------

            customer_list = database.customers()

            customer = None

            for row in customer_list:

                if str(row[0]) == str(cust_id):

                    customer = row
                    break


            if customer is None:

                self.status.set(
                    "Status: Customer not found!"
                )

                return


            # ----------------------------------------
            # Customer Data
            #
            # row[0] = ID
            # row[1] = Name
            # row[2] = Gender
            # row[3] = Age
            # row[4] = Mobile
            # row[5] = City
            # ----------------------------------------


            # ----------------------------------------
            # Form
            # ----------------------------------------

            form = Frame(
                window.customer_manage,
                bg="#333333"
            )

            form.pack()


            # ----------------------------------------
            # Customer ID
            # ----------------------------------------

            Label(
                form,
                text="Customer ID:",
                font=("Arial", 13),
                fg="white",
                bg="#333333",
                width=18,
                anchor="e"
            ).grid(
                row=0,
                column=0,
                padx=10,
                pady=10
            )


            Label(
                form,
                text=str(customer[0]),
                font=("Arial", 13),
                fg="#aaaaaa",
                bg="#333333",
                width=25,
                anchor="w"
            ).grid(
                row=0,
                column=1,
                padx=10,
                pady=10
            )


            # ----------------------------------------
            # Name
            # ----------------------------------------

            Label(
                form,
                text="Name:",
                font=("Arial", 13),
                fg="white",
                bg="#333333",
                width=18,
                anchor="e"
            ).grid(
                row=1,
                column=0,
                padx=10,
                pady=10
            )


            name_var = StringVar()
            name_var.set(customer[1])


            Entry(
                form,
                textvariable=name_var,
                font=("Arial", 13),
                bg="#444444",
                fg="white",
                insertbackground="white",
                relief="flat",
                bd=0,
                width=25
            ).grid(
                row=1,
                column=1,
                padx=10,
                pady=10
            )


            # ----------------------------------------
            # Gender
            # ----------------------------------------

            Label(
                form,
                text="Gender:",
                font=("Arial", 13),
                fg="white",
                bg="#333333",
                width=18,
                anchor="e"
            ).grid(
                row=2,
                column=0,
                padx=10,
                pady=10
            )


            gender_var = StringVar()

            gender_var.set(customer[2])


            gender_box = ttk.Combobox(
                form,
                textvariable=gender_var,
                values=["M", "F", "O"],
                state="readonly",
                font=("Arial", 13),
                width=23
            )

            gender_box.grid(
                row=2,
                column=1,
                padx=10,
                pady=10
            )


            # ----------------------------------------
            # Age
            # ----------------------------------------

            Label(
                form,
                text="Age:",
                font=("Arial", 13),
                fg="white",
                bg="#333333",
                width=18,
                anchor="e"
            ).grid(
                row=3,
                column=0,
                padx=10,
                pady=10
            )


            age_var = StringVar()
            age_var.set(customer[3])


            Entry(
                form,
                textvariable=age_var,
                font=("Arial", 13),
                bg="#444444",
                fg="white",
                insertbackground="white",
                relief="flat",
                bd=0,
                width=25
            ).grid(
                row=3,
                column=1,
                padx=10,
                pady=10
            )


            # ----------------------------------------
            # Mobile Number
            # ----------------------------------------

            Label(
                form,
                text="Mobile Number:",
                font=("Arial", 13),
                fg="white",
                bg="#333333",
                width=18,
                anchor="e"
            ).grid(
                row=4,
                column=0,
                padx=10,
                pady=10
            )


            mno_var = StringVar()
            mno_var.set(customer[4])


            Entry(
                form,
                textvariable=mno_var,
                font=("Arial", 13),
                bg="#444444",
                fg="white",
                insertbackground="white",
                relief="flat",
                bd=0,
                width=25
            ).grid(
                row=4,
                column=1,
                padx=10,
                pady=10
            )


            # ----------------------------------------
            # City
            # ----------------------------------------

            Label(
                form,
                text="City:",
                font=("Arial", 13),
                fg="white",
                bg="#333333",
                width=18,
                anchor="e"
            ).grid(
                row=5,
                column=0,
                padx=10,
                pady=10
            )


            city_var = StringVar()
            city_var.set(customer[5])


            Entry(
                form,
                textvariable=city_var,
                font=("Arial", 13),
                bg="#444444",
                fg="white",
                insertbackground="white",
                relief="flat",
                bd=0,
                width=25
            ).grid(
                row=5,
                column=1,
                padx=10,
                pady=10
            )


            # ----------------------------------------
            # Status
            # ----------------------------------------

            manage_status = StringVar()
            manage_status.set("")


            Label(
                window.customer_manage,
                textvariable=manage_status,
                font=("Arial", 11),
                fg="white",
                bg="#333333"
            ).pack(
                pady=15
            )


            # ----------------------------------------
            # Save Changes
            # ----------------------------------------

            def save_customer():

                name = name_var.get().strip()
                gender = gender_var.get().strip()
                age = age_var.get().strip()
                mno = mno_var.get().strip()
                city = city_var.get().strip()


                # Check empty fields

                if (
                    name == ""
                    or gender == ""
                    or age == ""
                    or mno == ""
                    or city == ""
                ):

                    manage_status.set(
                        "Status: All fields are required!"
                    )

                    return


                # Check age

                try:

                    age = int(age)

                except ValueError:

                    manage_status.set(
                        "Status: Age must be a number!"
                    )

                    return


                # Check mobile number

                if not mno.isdigit() or len(mno) != 10:

                    manage_status.set(
                        "Status: Invalid mobile number!"
                    )

                    return


                try:

                    import database

                    database.update_customer(
                        cust_id,
                        name,
                        gender,
                        age,
                        mno,
                        city
                    )


                    manage_status.set(
                        "Status: Customer updated successfully!"
                    )


                except Exception as e:

                    manage_status.set(
                        f"Status: Update failed! {e}"
                    )


            # ----------------------------------------
            # Buttons
            # ----------------------------------------

            button_frame = Frame(
                window.customer_manage,
                bg="#333333"
            )

            button_frame.pack(
                pady=25
            )


            Button(
                button_frame,
                text="Save Changes",
                font=("Arial", 13),
                bg="#00aa00",
                fg="white",
                activebackground="#00cc00",
                activeforeground="white",
                relief="flat",
                bd=0,
                padx=15,
                pady=7,
                cursor="hand2",
                command=save_customer
            ).pack(
                side="left",
                padx=10
            )


            Button(
                button_frame,
                text="Back",
                font=("Arial", 13),
                bg="#555555",
                fg="white",
                activebackground="#777777",
                activeforeground="white",
                relief="flat",
                bd=0,
                padx=20,
                pady=7,
                cursor="hand2",
                command=lambda: back_to_customers()
            ).pack(
                side="left",
                padx=10
            )


            # ----------------------------------------
            # Back to Customers
            # ----------------------------------------

            def back_to_customers():

                window.customer_manage.destroy()
                window.customer_manage = None

                self.customers(window)

        if selected_cust_id is not None:
            manage_customer(selected_cust_id)

    def search(self, window):

        import database

        # =========================================================
        # REMOVE OLD EMPLOYEE PAGES
        # =========================================================

        if window.homepage:
            window.homepage.destroy()

        if window.order:
            window.order.destroy()

        if window.customers:
            window.customers.destroy()

        if window.search_page:
            window.search_page.destroy()
        if window.account:
            window.account.destroy()

        # =========================================================
        # MAIN SEARCH PAGE
        # =========================================================

        window.search_page = Frame(window, bg="#333333")
        window.search_page.pack(fill=BOTH, expand=True)

        title = Label(
            window.search_page,
            text="Search",
            fg="white",
            bg="#333333",
            font=("Montserrat", 30)
        )
        title.pack(pady=(25, 20))

        # =========================================================
        # SEARCH FRAME
        # =========================================================

        search_frame = Frame(
            window.search_page,
            bg="#333333"
        )
        search_frame.pack(pady=10)

        Label(
            search_frame,
            text="Search in:",
            fg="white",
            bg="#333333",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=5)

        search_type = StringVar()
        search_type.set("Everything")

        search_box = ttk.Combobox(
            search_frame,
            textvariable=search_type,
            values=[
                "Everything",
                "Products",
                "Customers",
                "Orders"
            ],
            state="readonly",
            width=15,
            font=("Arial", 12)
        )
        search_box.grid(row=0, column=1, padx=5)

        search_value = StringVar()

        search_entry = Entry(
            search_frame,
            textvariable=search_value,
            font=("Arial", 14),
            bg="#444444",
            fg="white",
            insertbackground="white",
            relief="flat",
            bd=0,
            width=30
        )
        search_entry.grid(row=0, column=2, padx=5)

        # =========================================================
        # STATUS
        # =========================================================

        status = StringVar()
        status.set("Status: ")

        status_label = Label(
            window.search_page,
            textvariable=status,
            fg="white",
            bg="#333333",
            font=("Arial", 11)
        )
        status_label.pack(pady=5)

        # =========================================================
        # RESULTS FRAME
        # =========================================================

        results_frame = Frame(
            window.search_page,
            bg="#333333"
        )
        results_frame.pack(
            fill=BOTH,
            expand=True,
            padx=30,
            pady=20
        )

        # =========================================================
        # CLEAR RESULTS
        # =========================================================

        def clear_results():

            for widget in results_frame.winfo_children():
                widget.destroy()

        # =========================================================
        # ADD PRODUCT RESULT
        # =========================================================

        def add_product_result(product_id, product_name, rate):

            row = Frame(
                results_frame,
                bg="#444444"
            )
            row.pack(
                fill=X,
                pady=2
            )

            Label(
                row,
                text=str(product_id),
                width=12,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT, padx=10)

            Label(
                row,
                text=str(product_name),
                width=30,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT)

            Label(
                row,
                text=f"₹{float(rate):.2f}",
                width=15,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT)

            # Button(
            #     row,
            #     text="Manage...",
            #     font=("Arial", 10),
            #     fg="#004cff",
            #     bg="#444444",
            #     relief="flat",
            #     bd=0
            # ).pack(side=RIGHT, padx=10)

        # =========================================================
        # ADD CUSTOMER RESULT
        # =========================================================

        def add_customer_result(cust_id, name, mno):

            row = Frame(
                results_frame,
                bg="#444444"
            )
            row.pack(
                fill=X,
                pady=2
            )

            Label(
                row,
                text=str(cust_id),
                width=12,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT, padx=10)

            Label(
                row,
                text=str(name),
                width=30,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT)

            Label(
                row,
                text=str(mno),
                width=20,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT)

            Button(
                row,
                text="Manage...",
                font=("Arial", 10),
                fg="#004cff",
                bg="#444444",
                relief="flat",
                bd=0,
                command=lambda: self.customers(window, cust_id)
            ).pack(side=RIGHT, padx=10)

        # =========================================================
        # ADD ORDER RESULT
        # =========================================================

        def add_order_result(order_id, customer_name, amount):

            row = Frame(
                results_frame,
                bg="#444444"
            )
            row.pack(
                fill=X,
                pady=2
            )

            Label(
                row,
                text=str(order_id),
                width=12,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT, padx=10)

            Label(
                row,
                text=str(customer_name),
                width=30,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT)

            Label(
                row,
                text=f"₹{float(amount):.2f}",
                width=15,
                anchor="w",
                fg="white",
                bg="#444444",
                font=("Arial", 11)
            ).pack(side=LEFT)

            Button(
                row,
                text="Manage...",
                font=("Arial", 10),
                fg="#004cff",
                bg="#444444",
                relief="flat",
                bd=0,
                command=lambda: self.order(window, order_id)
            ).pack(side=RIGHT, padx=10)

        # =========================================================
        # SEARCH
        # =========================================================

        def perform_search():

            value = search_value.get().strip()
            selected_type = search_type.get()

            clear_results()

            if value == "":
                status.set("Status: Enter something to search.")
                return

            found = False

            # =====================================================
            # PRODUCTS
            # =====================================================

            if selected_type in ["Everything", "Products"]:

                products = database.products()

                product_matches = []

                for row in products:

                    product_id = row[0]
                    product_name = row[1]
                    rate = row[2]

                    if (
                        value.lower() in str(product_id).lower()
                        or value.lower() in str(product_name).lower()
                    ):
                        product_matches.append(row)

                if product_matches:

                    found = True

                    Label(
                        results_frame,
                        text="PRODUCTS",
                        fg="white",
                        bg="#002b8f",
                        font=("Arial", 13, "bold")
                    ).pack(
                        fill=X,
                        pady=(5, 5)
                    )

                    for row in product_matches:

                        add_product_result(
                            row[0],
                            row[1],
                            row[2]
                        )

            # =====================================================
            # CUSTOMERS
            # =====================================================

            if selected_type in ["Everything", "Customers"]:

                customers = database.customers()

                customer_matches = []

                for row in customers:

                    cust_id = row[0]
                    name = row[1]
                    mno = row[4]

                    if (
                        value.lower() in str(cust_id).lower()
                        or value.lower() in str(name).lower()
                        or value.lower() in str(mno).lower()
                    ):
                        customer_matches.append(row)

                if customer_matches:

                    found = True

                    Label(
                        results_frame,
                        text="CUSTOMERS",
                        fg="white",
                        bg="#002b8f",
                        font=("Arial", 13, "bold")
                    ).pack(
                        fill=X,
                        pady=(15, 5)
                    )

                    for row in customer_matches:

                        add_customer_result(
                            row[0],
                            row[1],
                            row[4]
                        )

            # =====================================================
            # ORDERS
            # =====================================================

            if selected_type in ["Everything", "Orders"]:

                orders = database.orders()

                order_matches = []

                for row in orders:

                    order_id = row[0]
                    customer_name = row[1]
                    amount = row[2]

                    if (
                        value.lower() in str(order_id).lower()
                        or value.lower() in str(customer_name).lower()
                    ):
                        order_matches.append(row)

                if order_matches:

                    found = True

                    Label(
                        results_frame,
                        text="ORDERS",
                        fg="white",
                        bg="#002b8f",
                        font=("Arial", 13, "bold")
                    ).pack(
                        fill=X,
                        pady=(15, 5)
                    )

                    for row in order_matches:

                        add_order_result(
                            row[0],
                            row[1],
                            row[2]
                        )

            # =====================================================
            # FINAL STATUS
            # =====================================================

            if found:
                status.set("Status: Search results found.")
            else:
                status.set("Status: Nothing found.")

        # =========================================================
        # CLEAR
        # =========================================================

        def clear_search():

            search_value.set("")
            clear_results()
            status.set("Status: ")

        # =========================================================
        # BUTTONS
        # =========================================================

        Button(
            search_frame,
            text="Search...",
            padx=8,
            pady=2,
            font=("Arial", 12),
            bg="#00ff00",
            fg="white",
            relief="flat",
            bd=0,
            activebackground="#66ff66",
            command=perform_search
        ).grid(
            row=0,
            column=3,
            padx=5
        )

        Button(
            search_frame,
            text="Clear",
            padx=8,
            pady=2,
            font=("Arial", 12),
            bg="#ff0000",
            fg="white",
            relief="flat",
            bd=0,
            activebackground="#ff6666",
            command=clear_search
        ).grid(
            row=0,
            column=4,
            padx=5
        )

        search_entry.bind(
            "<Return>",
            lambda event: perform_search()
        )

    def my_account(self, window):

        import database
        from PIL import Image, ImageTk
        from io import BytesIO

        # Destroy previous employee workspace
        for frame_name in ["homepage", "order", "customers",
                        "search_page", "stock", "account", "table"]:

            frame = getattr(window, frame_name, None)

            if frame:
                frame.destroy()
                setattr(window, frame_name, None)

        window.account = Frame(window, bg="#333333")
        window.account.pack(fill="both", expand=True, padx=40, pady=25)

        emp_id = window.emp.get()

        details = database.get_employee_details(emp_id)

        if not details:
            messagebox.showerror(
                "Account Error",
                "Employee details could not be found."
            )
            return

        emp_id, name, gender, age, mno, city, salary, photo = details

        # ---------------- PROFILE HEADER ----------------

        Label(
            window.account,
            text="My Account",
            font=("Montserrat", 28, "bold"),
            fg="white",
            bg="#333333"
        ).pack(pady=(5, 25))

        profile_frame = Frame(
            window.account,
            bg="#444444",
            padx=30,
            pady=25
        )

        profile_frame.pack(fill="x", padx=30)

        # ---------------- EMPLOYEE PHOTO ----------------

        photo_frame = Frame(profile_frame, bg="#444444")
        photo_frame.pack(side=LEFT, padx=(10, 35))

        if photo:

            try:
                image = Image.open(BytesIO(photo))
                image = image.convert("RGB")
                image.thumbnail((170, 170))

                self.employee_photo = ImageTk.PhotoImage(image)

                Label(
                    photo_frame,
                    image=self.employee_photo,
                    bg="#444444"
                ).pack()

            except Exception:
                Label(
                    photo_frame,
                    text="Photo unavailable",
                    fg="white",
                    bg="#444444",
                    font=("Arial", 12)
                ).pack(padx=20, pady=50)

        else:
            Label(
                photo_frame,
                text="No Photo",
                fg="white",
                bg="#555555",
                font=("Arial", 14),
                width=15,
                height=7
            ).pack()

        # ---------------- EMPLOYEE DETAILS ----------------

        details_frame = Frame(profile_frame, bg="#444444")
        details_frame.pack(side=LEFT, fill="both", expand=True)

        Label(
            details_frame,
            text=name,
            font=("Montserrat", 23, "bold"),
            fg="white",
            bg="#444444"
        ).pack(anchor="w", pady=(5, 15))

        profile_details = [
            ("Employee ID", emp_id),
            ("Gender", gender),
            ("Age", age),
            ("Mobile Number", mno),
            ("City", city),
            ("Salary", f"₹{float(salary):.2f}")
        ]

        for label_text, value in profile_details:

            Label(
                details_frame,
                text=f"{label_text}:  {value}",
                font=("Arial", 12),
                fg="white",
                bg="#444444"
            ).pack(anchor="w", pady=4)

        # ---------------- CHANGE PASSWORD ----------------

        password_frame = Frame(
            window.account,
            bg="#444444",
            padx=30,
            pady=10
        )

        password_frame.pack(fill="x", padx=30, pady=15)

        Label(
            password_frame,
            text="Change Password",
            font=("Montserrat", 19, "bold"),
            fg="white",
            bg="#444444"
        ).pack(anchor="w", pady=(0, 5))

        current_password = StringVar()
        new_password = StringVar()
        confirm_password = StringVar()

        def create_password_field(label_text, variable):

            Label(
                password_frame,
                text=label_text,
                font=("Arial", 11),
                fg="white",
                bg="#444444"
            ).pack(anchor="w", pady=(8, 4))

            Entry(
                password_frame,
                textvariable=variable,
                show="*",
                font=("Arial", 13),
                bg="#555555",
                fg="white",
                insertbackground="white",
                relief="flat",
                bd=0,
                width=35
            ).pack(anchor="w", ipady=7)

        create_password_field("Current Password", current_password)
        create_password_field("New Password", new_password)
        create_password_field("Confirm New Password", confirm_password)

        def update_password():

            current = current_password.get()
            new = new_password.get()
            confirm = confirm_password.get()

            if not current or not new or not confirm:
                messagebox.showwarning(
                    "Missing Information",
                    "Please fill in all password fields."
                )
                return

            if new != confirm:
                messagebox.showwarning(
                    "Password Mismatch",
                    "The new passwords do not match."
                )
                return

            if len(new) < 8:
                messagebox.showwarning(
                    "Weak Password",
                    "Your new password must contain at least 8 characters."
                )
                return

            if new == current:
                messagebox.showwarning(
                    "Invalid Password",
                    "Your new password must be different from your current password."
                )
                return
            import password
            result = database.change_employee_password(
                emp_id,
                password.encrypt(current),
                new
            )

            if result == "success":

                messagebox.showinfo(
                    "Password Updated",
                    "Your password has been changed successfully."
                )

                current_password.set("")
                new_password.set("")
                confirm_password.set("")

            elif result == "wrong_password":

                messagebox.showerror(
                    "Incorrect Password",
                    "Your current password is incorrect."
                )

            else:

                messagebox.showerror(
                    "Error",
                    "Unable to update your password."
                )

        Button(
            password_frame,
            text="Update Password",
            command=update_password,
            font=("Arial", 12, "bold"),
            bg="#004cff",
            fg="white",
            activebackground="#6694ff",
            relief="flat",
            bd=0,
            padx=18,
            pady=5
        ).pack(anchor="w", pady=10)

class Supplier:

    def dashboard(self, window, supplier_id):

        import database

        self.window = window
        self.supplier_id = supplier_id

        if window.cust:
            window.cust.destroy()
        if window.form:
            window.form.destroy()
        if window.btn:
            window.btn.destroy()
        if window.homepage:
            window.homepage.destroy()

        window.btn = Frame(window, bg='#333333')
        window.btn.pack(anchor='nw', padx=20, pady=20)

        Button(
            window.btn,
            text="Logout",
            padx=10,
            pady=5,
            font=('Arial', 14),
            bg='#004cff',
            fg='white',
            relief='flat',
            command= lambda: self.logout(window)
        ).pack()

        self.main = Frame(window, bg='#333333')
        self.main.pack(fill='both', expand=True)

        self.sidebar = Frame(
            self.main,
            bg='#222222',
            width=220
        )
        self.sidebar.pack(side=LEFT, fill='y')

        self.content = Frame(
            self.main,
            bg='#333333'
        )
        self.content.pack(
            side=LEFT,
            fill='both',
            expand=True
        )

        supplier_name = database.supplier_name(supplier_id)

        Label(
            self.sidebar,
            text="SUPPLIER",
            bg='#222222',
            fg='white',
            font=('Arial', 22, 'bold')
        ).pack(pady=(30, 5))

        self.supplier_name_label = Label(
            self.sidebar,
            text=supplier_name,
            bg='#222222',
            fg='#6694ff',
            font=('Arial', 13)
        )

        self.supplier_name_label.pack(pady=(0, 30))

        self.nav_button("Dashboard", self.show_dashboard)
        self.nav_button("New Requests", self.show_new_requests)
        self.nav_button("My Quotations", self.show_quotations)
        self.nav_button("Active Deliveries", self.show_active_deliveries)
        self.nav_button("Delivery History", self.show_history)
        self.nav_button("My Account", self.show_account)
       

        self.show_dashboard()

    def nav_button(self, text, command):

        Button(
            self.sidebar,
            text=text,
            font=('Arial', 13),
            bg='#004cff',
            fg='white',
            activebackground='#6694ff',
            relief='flat',
            bd=0,
            cursor='hand2',
            command=command
        ).pack(fill='x', padx=12, pady=7, ipady=9)

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    def heading(self, title):

        Label(
            self.content,
            text=title,
            bg='#333333',
            fg='white',
            font=('Montserrat', 27, 'bold')
        ).pack(pady=25)

    def show_dashboard(self):

        import database

        self.clear_content()
        self.heading("Supplier Dashboard")

        pending, active, delivered, rejected = (
            database.get_supplier_request_counts(self.supplier_id)
        )

        stats = Frame(self.content, bg='#333333')
        stats.pack(pady=40)

        cards = [
            ("New Requests", pending),
            ("Active Deliveries", active),
            ("Delivered", delivered),
            ("Rejected", rejected)
        ]

        for index, (title, count) in enumerate(cards):

            card = Frame(
                stats,
                bg='#444444',
                padx=30,
                pady=25
            )

            card.grid(
                row=0,
                column=index,
                padx=12
            )

            Label(
                card,
                text=title,
                bg='#444444',
                fg='#aaaaaa',
                font=('Arial', 12)
            ).pack()

            Label(
                card,
                text=str(count),
                bg='#444444',
                fg='white',
                font=('Arial', 25, 'bold')
            ).pack(pady=8)

        Label(
            self.content,
            text="Manage your supply requests and deliveries here.",
            bg='#333333',
            fg='#aaaaaa',
            font=('Arial', 14)
        ).pack(pady=20)

    def create_request_table(self, title, statuses, actions):

        import database

        self.clear_content()
        self.heading(title)

        columns = (
            "request_id",
            "product_id",
            "product",
            "quantity",
            "type",
            "status",
            "date"
        )

        table_frame = Frame(self.content, bg='#333333')
        table_frame.pack(fill='both', expand=True, padx=30, pady=10)

        table = ttk.Treeview(
            table_frame,
            columns=columns,
            show='headings',
            height=14
        )

        headings = {
            "request_id": "Request ID",
            "product_id": "Product ID",
            "product": "Product",
            "quantity": "Quantity",
            "type": "Request Type",
            "status": "Status",
            "date": "Created At"
        }

        widths = {
            "request_id": 90,
            "product_id": 90,
            "product": 200,
            "quantity": 90,
            "type": 120,
            "status": 110,
            "date": 160
        }

        for column in columns:
            table.heading(column, text=headings[column])
            table.column(
                column,
                width=widths[column],
                anchor='center'
            )

        rows = database.get_supplier_requests_by_status(
            self.supplier_id,
            statuses
        )

        for row in rows:
            table.insert("", END, values=row)

        table.pack(fill='both', expand=True)

        button_frame = Frame(self.content, bg='#333333')
        button_frame.pack(pady=20)

        def get_selected_request():

            selected = table.selection()

            if not selected:
                messagebox.showwarning(
                    "No Selection",
                    "Please select a request first."
                )
                return None

            values = table.item(selected[0], 'values')

            return int(values[0])

        for text, new_status in actions:

            Button(
                button_frame,
                text=text,
                font=('Arial', 12, 'bold'),
                bg='#004cff',
                fg='white',
                relief='flat',
                padx=15,
                pady=8,
                command=lambda status=new_status: self.change_status(
                    get_selected_request(),
                    status
                )
            ).pack(side=LEFT, padx=8)

    def show_new_requests(self):

        import database

        self.clear_content()
        self.heading("New Supply Requests")

        columns = (
            "request_id",
            "product_id",
            "product",
            "quantity",
            "type",
            "date"
        )

        table_frame = Frame(self.content, bg='#333333')
        table_frame.pack(fill='both', expand=True, padx=30, pady=10)

        self.new_requests_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show='headings',
            height=12
        )

        headings = {
            "request_id": "Request ID",
            "product_id": "Product ID",
            "product": "Product",
            "quantity": "Quantity",
            "type": "Request Type",
            "date": "Created At"
        }

        widths = {
            "request_id": 90,
            "product_id": 90,
            "product": 200,
            "quantity": 100,
            "type": 130,
            "date": 160
        }

        for column in columns:
            self.new_requests_table.heading(
                column,
                text=headings[column]
            )

            self.new_requests_table.column(
                column,
                width=widths[column],
                anchor='center'
            )

        requests = database.get_supplier_requests_by_status(
            self.supplier_id,
            ["Pending"]
        )

        # Don't show requests for which this supplier
        # has already submitted a quotation.

        quotations = database.get_supplier_quotations(
            self.supplier_id
        )

        quoted_request_ids = {
            row[1] for row in quotations
        }

        for row in requests:

            request_id = row[0]

            if request_id not in quoted_request_ids:

                self.new_requests_table.insert(
                    "",
                    END,
                    values=(
                        row[0],
                        row[1],
                        row[2],
                        row[3],
                        row[4],
                        row[6]
                    )
                )

        self.new_requests_table.pack(
            fill='both',
            expand=True
        )

        # ---------------- QUOTATION FORM ----------------

        form = LabelFrame(
            self.content,
            text="Submit Your Quotation",
            bg='#333333',
            fg='white',
            font=('Arial', 13, 'bold'),
            padx=20,
            pady=15
        )

        form.pack(fill='x', padx=30, pady=15)

        Label(
            form,
            text="Your proposed unit cost (₹):",
            bg='#333333',
            fg='white',
            font=('Arial', 12)
        ).pack(side=LEFT, padx=10)

        self.new_quote_entry = Entry(
            form,
            font=('Arial', 12),
            width=15
        )

        self.new_quote_entry.pack(side=LEFT, padx=10)

        Button(
            form,
            text="Submit Quotation",
            font=('Arial', 12, 'bold'),
            bg='#004cff',
            fg='white',
            relief='flat',
            padx=15,
            pady=8,
            command=self.submit_new_quotation
        ).pack(side=LEFT, padx=15)

        Label(
            self.content,
            text="Select a request before submitting. The requested quantity is fixed by Admin.",
            bg='#333333',
            fg='#aaaaaa',
            font=('Arial', 10)
        ).pack(pady=5)

    def show_active_deliveries(self):

        self.create_request_table(
            "Active Deliveries",
            ["Accepted", "Dispatched"],
            [
                ("Mark Dispatched", "Dispatched"),
                ("Mark Delivered", "Delivered")
            ]
        )

    def show_history(self):

        self.create_request_table(
            "Delivery History",
            ["Delivered", "Rejected", "Received"],
            []
        )

    def change_status(self, request_id, new_status):

        if request_id is None:
            return

        import database

        result = database.update_supplier_request(
            request_id,
            self.supplier_id,
            new_status
        )

        if result == "success":

            messagebox.showinfo(
                "Updated",
                f"Request #{request_id} updated to {new_status}."
            )

            self.show_dashboard()

        elif result == "invalid_transition":

            messagebox.showwarning(
                "Invalid Action",
                "This request cannot be moved to that status."
            )

        else:

            messagebox.showerror(
                "Error",
                "Could not update this request."
            )

    def show_account(self):

        import database

        self.clear_content()
        self.heading("My Account")

        details = database.get_supplier_details(
            self.supplier_id
        )

        if not details:
            messagebox.showerror(
                "Error",
                "Supplier account not found."
            )
            return

        supplier_id, name, contact, phone, email, city = details

        # ---------------- PROFILE SECTION ----------------

        profile_frame = LabelFrame(
            self.content,
            text="Business / Contact Details",
            bg='#333333',
            fg='white',
            font=('Arial', 13, 'bold'),
            padx=25,
            pady=20
        )

        profile_frame.pack(
            padx=40,
            pady=10,
            fill='x'
        )

        fields = [
            ("Supplier ID", str(supplier_id), True),
            ("Supplier Name", name or "", False),
            ("Contact Person", contact or "", False),
            ("Phone Number", str(phone or ""), False),
            ("Email", email or "", False),
            ("City", city or "", False)
        ]

        self.profile_entries = {}

        for index, (label_text, value, readonly) in enumerate(fields):

            row = index // 2
            col = (index % 2) * 2

            Label(
                profile_frame,
                text=label_text,
                bg='#333333',
                fg='white',
                font=('Arial', 11)
            ).grid(
                row=row * 2,
                column=col,
                sticky='w',
                padx=10,
                pady=(12, 3)
            )

            entry = Entry(
                profile_frame,
                font=('Arial', 12),
                width=25
            )

            entry.grid(
                row=row * 2 + 1,
                column=col,
                padx=10,
                pady=(0, 8),
                sticky='w'
            )

            entry.insert(0, value)

            if readonly:
                entry.config(state='readonly')

            else:
                self.profile_entries[label_text] = entry

        Button(
            profile_frame,
            text="Save Profile",
            font=('Arial', 12, 'bold'),
            bg='#004cff',
            fg='white',
            relief='flat',
            padx=20,
            pady=8,
            command=self.save_supplier_profile
        ).grid(
            row=6,
            column=0,
            columnspan=4,
            pady=20
        )

        # ---------------- PASSWORD SECTION ----------------

        password_frame = LabelFrame(
            self.content,
            text="Change Password",
            bg='#333333',
            fg='white',
            font=('Arial', 13, 'bold'),
            padx=25,
            pady=15
        )

        password_frame.pack(
            padx=40,
            pady=15,
            fill='x'
        )

        self.current_password_entry = Entry(
            password_frame,
            show='*',
            font=('Arial', 12),
            width=30
        )

        self.new_password_entry = Entry(
            password_frame,
            show='*',
            font=('Arial', 12),
            width=30
        )

        self.confirm_password_entry = Entry(
            password_frame,
            show='*',
            font=('Arial', 12),
            width=30
        )

        password_fields = [
            ("Current Password", self.current_password_entry),
            ("New Password", self.new_password_entry),
            ("Confirm New Password", self.confirm_password_entry)
        ]

        for index, (label_text, entry) in enumerate(password_fields):

            Label(
                password_frame,
                text=label_text,
                bg='#333333',
                fg='white',
                font=('Arial', 11)
            ).grid(
                row=index,
                column=0,
                sticky='w',
                padx=10,
                pady=8
            )

            entry.grid(
                row=index,
                column=1,
                padx=10,
                pady=8
            )

        Button(
            password_frame,
            text="Update Password",
            font=('Arial', 12, 'bold'),
            bg='#004cff',
            fg='white',
            relief='flat',
            padx=20,
            pady=8,
            command=self.save_supplier_password
        ).grid(
            row=3,
            column=0,
            columnspan=2,
            pady=15
        )

    def save_supplier_profile(self):

        import database

        name = self.profile_entries["Supplier Name"].get().strip()
        contact = self.profile_entries["Contact Person"].get().strip()
        phone = self.profile_entries["Phone Number"].get().strip()
        email = self.profile_entries["Email"].get().strip()
        city = self.profile_entries["City"].get().strip()

        if not name or not email or not city:

            messagebox.showwarning(
                "Missing Information",
                "Supplier name, email and city are required."
            )
            return

        if '@' not in email or '.' not in email.split('@')[-1]:

            messagebox.showwarning(
                "Invalid Email",
                "Please enter a valid email address."
            )
            return

        if phone and not phone.isdigit():

            messagebox.showwarning(
                "Invalid Phone",
                "Phone number must contain digits only."
            )
            return

        if phone and not (7 <= len(phone) <= 15):

            messagebox.showwarning(
                "Invalid Phone",
                "Please enter a valid phone number."
            )
            return

        phone_value = int(phone) if phone else None

        result = database.update_supplier_details(
            self.supplier_id,
            name,
            contact,
            phone_value,
            email,
            city
        )

        if result == "success":

            self.supplier_name_label.config(text=name)

            messagebox.showinfo(
                "Success",
                "Your profile has been updated successfully."
            )

        elif result == "duplicate_email":

            messagebox.showerror(
                "Email Already Exists",
                "Another supplier is already using this email."
            )

        else:

            messagebox.showerror(
                "Error",
                "Could not update supplier details."
            )

    def save_supplier_password(self):

        import database

        current = self.current_password_entry.get()
        new = self.new_password_entry.get()
        confirm = self.confirm_password_entry.get()

        if not current or not new or not confirm:

            messagebox.showwarning(
                "Missing Information",
                "Please fill in all password fields."
            )
            return

        if len(new) < 6:

            messagebox.showwarning(
                "Weak Password",
                "New password must contain at least 6 characters."
            )
            return

        if new != confirm:

            messagebox.showwarning(
                "Password Mismatch",
                "New password and confirmation do not match."
            )
            return

        if current == new:

            messagebox.showwarning(
                "Same Password",
                "Your new password must be different."
            )
            return

        result = database.change_supplier_password(
            self.supplier_id,
            current,
            new
        )

        if result == "success":

            messagebox.showinfo(
                "Success",
                "Your password has been changed successfully."
            )

            self.current_password_entry.delete(0, END)
            self.new_password_entry.delete(0, END)
            self.confirm_password_entry.delete(0, END)

        elif result == "wrong_password":

            messagebox.showerror(
                "Incorrect Password",
                "Your current password is incorrect."
            )

        else:

            messagebox.showerror(
                "Error",
                "Could not change your password."
            )

    def clear_window(self, window):
        for widget in window.winfo_children():
            widget.destroy()

    def logout(self, window):
        self.clear_window(window)

        # Return to the main login/home screen
        window.dashboard()

    def submit_new_quotation(self):

        import database

        selected = self.new_requests_table.selection()

        if not selected:

            messagebox.showwarning(
                "No Selection",
                "Please select a supply request first."
            )
            return

        price_text = self.new_quote_entry.get().strip()

        try:
            unit_cost = float(price_text)

            if unit_cost <= 0:
                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Invalid Price",
                "Please enter a valid positive unit cost."
            )
            return

        values = self.new_requests_table.item(
            selected[0],
            'values'
        )

        request_id = int(values[0])

        result = database.submit_supplier_quotation(
            request_id,
            self.supplier_id,
            unit_cost
        )

        if result == "success":

            messagebox.showinfo(
                "Quotation Submitted",
                "Your quotation has been submitted to Admin."
            )

            self.show_new_requests()

        elif result == "quotation_exists":

            messagebox.showwarning(
                "Already Submitted",
                "You have already submitted a quotation for this request."
            )

            self.show_new_requests()

        elif result == "invalid_price":

            messagebox.showwarning(
                "Invalid Price",
                "The unit cost must be greater than zero."
            )

        else:

            messagebox.showerror(
                "Error",
                f"Could not submit quotation.\nResult: {result}"
            )

    def show_quotations(self):

        import database

        self.clear_content()
        self.heading("My Quotations")

        columns = (
            "quotation_id",
            "request_id",
            "product",
            "quantity",
            "status",
            "agreed_cost",
            "date"
        )

        table_frame = Frame(self.content, bg='#333333')
        table_frame.pack(fill='both', expand=True, padx=25, pady=10)

        self.quotation_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show='headings',
            height=8
        )

        headings = {
            "quotation_id": "Quotation ID",
            "request_id": "Request ID",
            "product": "Product",
            "quantity": "Quantity",
            "status": "Status",
            "agreed_cost": "Agreed Cost",
            "date": "Created At"
        }

        widths = {
            "quotation_id": 90,
            "request_id": 90,
            "product": 170,
            "quantity": 80,
            "status": 120,
            "agreed_cost": 110,
            "date": 150
        }

        for column in columns:

            self.quotation_table.heading(
                column,
                text=headings[column]
            )

            self.quotation_table.column(
                column,
                width=widths[column],
                anchor='center'
            )

        quotations = database.get_supplier_quotations(
            self.supplier_id
        )

        for row in quotations:

            self.quotation_table.insert(
                "",
                END,
                values=row
            )

        self.quotation_table.pack(
            fill='both',
            expand=True
        )

        # ---------------- DETAILS SECTION ----------------

        self.quotation_details_frame = LabelFrame(
            self.content,
            text="Quotation Details & Negotiation History",
            bg='#333333',
            fg='white',
            font=('Arial', 12, 'bold'),
            padx=15,
            pady=10
        )

        self.quotation_details_frame.pack(
            fill='both',
            expand=True,
            padx=25,
            pady=10
        )

        Label(
            self.quotation_details_frame,
            text="Select a quotation above to view its negotiation history.",
            bg='#333333',
            fg='#aaaaaa',
            font=('Arial', 11)
        ).pack(pady=10)

        self.quotation_table.bind(
            "<<TreeviewSelect>>",
            self.show_quotation_details
        )

    def show_quotation_details(self, event=None):

        import database

        selected = self.quotation_table.selection()

        if not selected:
            return

        values = self.quotation_table.item(
            selected[0],
            'values'
        )

        quotation_id = int(values[0])

        for widget in self.quotation_details_frame.winfo_children():
            widget.destroy()

        Label(
            self.quotation_details_frame,
            text=f"Quotation #{quotation_id}",
            bg='#333333',
            fg='#6694ff',
            font=('Arial', 14, 'bold')
        ).pack(pady=5)

        history = database.get_quotation_history(
            quotation_id,
            self.supplier_id
        )

        history_columns = (
            "offer_id",
            "offered_by",
            "unit_cost",
            "status",
            "created_at",
            "responded_at"
        )

        history_table = ttk.Treeview(
            self.quotation_details_frame,
            columns=history_columns,
            show='headings',
            height=3
        )

        history_headings = {
            "offer_id": "Offer ID",
            "offered_by": "Offered By",
            "unit_cost": "Unit Cost (₹)",
            "status": "Offer Status",
            "created_at": "Created At",
            "responded_at": "Responded At"
        }

        for column in history_columns:

            history_table.heading(
                column,
                text=history_headings[column]
            )

            history_table.column(
                column,
                width=125,
                anchor='center'
            )

        for offer in history:

            history_table.insert(
                "",
                END,
                values=offer
            )

        history_table.pack(
            fill='x',
            padx=10,
            pady=5
        )

        # Find the pending offer.

        pending_offer = None

        for offer in history:

            if offer[3] == "Pending":
                pending_offer = offer

        # ---------------- AGREED QUOTATION ----------------

        quotation_status = values[4]

        if quotation_status == "Agreed":

            agreed_cost = float(values[5])
            quantity = int(values[3])
            total = agreed_cost * quantity

            Label(
                self.quotation_details_frame,
                text=f"Agreed Unit Cost: ₹{agreed_cost:.2f}",
                bg='#333333',
                fg='#66dd88',
                font=('Arial', 12, 'bold')
            ).pack(pady=3)

            Label(
                self.quotation_details_frame,
                text=f"Fixed Quantity: {quantity}    |    Total: ₹{total:.2f}",
                bg='#333333',
                fg='white',
                font=('Arial', 12)
            ).pack(pady=5)

            return

        if quotation_status == "Rejected":

            Label(
                self.quotation_details_frame,
                text="This quotation has been rejected.",
                bg='#333333',
                fg='#ff7777',
                font=('Arial', 12, 'bold')
            ).pack(pady=5)

            return

        if pending_offer is None:

            Label(
                self.quotation_details_frame,
                text="There is no pending offer currently.",
                bg='#333333',
                fg='#aaaaaa',
                font=('Arial', 11)
            ).pack(pady=10)

            return

        offer_id, offered_by, unit_cost = (
            pending_offer[0],
            pending_offer[1],
            float(pending_offer[2])
        )

        Label(
            self.quotation_details_frame,
            text=f"Current Offer: ₹{unit_cost:.2f} per unit",
            bg='#333333',
            fg='white',
            font=('Arial', 13, 'bold')
        ).pack(pady=3)

        if offered_by == "Supplier":

            Label(
                self.quotation_details_frame,
                text="Waiting for Admin to respond to your offer.",
                bg='#333333',
                fg='#ffcc66',
                font=('Arial', 11)
            ).pack(pady=3)

            return

        # ---------------- ADMIN OFFER ----------------

        Label(
            self.quotation_details_frame,
            text="Admin has made an offer. You can accept, reject or counteroffer.",
            bg='#333333',
            fg='#66dd88',
            font=('Arial', 11)
        ).pack(pady=3)

        action_frame = Frame(
            self.quotation_details_frame,
            bg='#333333'
        )

        action_frame.pack(pady=3)

        Button(
            action_frame,
            text="Accept Offer",
            bg='#16803c',
            fg='white',
            relief='flat',
            padx=15,
            pady=3,
            command=lambda: self.respond_quotation("Accepted")
        ).pack(side=LEFT, padx=5)

        Button(
            action_frame,
            text="Reject Offer",
            bg='#bb3333',
            fg='white',
            relief='flat',
            padx=15,
            pady=3,
            command=lambda: self.respond_quotation("Rejected")
        ).pack(side=LEFT, padx=5)

        Label(
            self.quotation_details_frame,
            text="Or submit your counteroffer (₹ per unit):",
            bg='#333333',
            fg='white',
            font=('Arial', 11)
        ).pack(pady=(3, 3))

        self.counter_quote_entry = Entry(
            self.quotation_details_frame,
            font=('Arial', 12),
            width=18
        )

        self.counter_quote_entry.pack(pady=3)

        Button(
            self.quotation_details_frame,
            text="Submit Counteroffer",
            bg='#004cff',
            fg='white',
            relief='flat',
            padx=15,
            pady=3,
            command=self.submit_counteroffer
        ).pack(pady=3)

    def respond_quotation(self, decision):

        import database

        selected = self.quotation_table.selection()

        if not selected:
            return

        values = self.quotation_table.item(
            selected[0],
            'values'
        )

        quotation_id = int(values[0])

        confirm = messagebox.askyesno(
            "Confirm Decision",
            f"Are you sure you want to {decision.lower()} this offer?"
        )

        if not confirm:
            return

        result = database.respond_to_quotation(
            quotation_id,
            self.supplier_id,
            decision
        )

        if result == "success":

            messagebox.showinfo(
                "Success",
                f"Offer {decision.lower()} successfully."
            )

            self.show_quotations()

        else:

            messagebox.showerror(
                "Could Not Respond",
                f"Something went wrong.\nResult: {result}"
            )

    def submit_counteroffer(self):

        import database

        selected = self.quotation_table.selection()

        if not selected:
            return

        values = self.quotation_table.item(
            selected[0],
            'values'
        )

        quotation_id = int(values[0])

        price_text = self.counter_quote_entry.get().strip()

        try:

            unit_cost = float(price_text)

            if unit_cost <= 0:
                raise ValueError

        except ValueError:

            messagebox.showwarning(
                "Invalid Price",
                "Enter a valid positive unit cost."
            )
            return

        result = database.counter_supplier_quotation(
            quotation_id,
            self.supplier_id,
            unit_cost
        )

        if result == "success":

            messagebox.showinfo(
                "Counteroffer Submitted",
                "Your counteroffer has been sent to Admin."
            )

            self.show_quotations()

        elif result == "wait_for_other_party":

            messagebox.showwarning(
                "Please Wait",
                "You already have a pending offer. Wait for Admin to respond."
            )

        else:

            messagebox.showerror(
                "Counteroffer Failed",
                f"Could not submit counteroffer.\nResult: {result}"
            )

class Admin:

    BG = "#333333"
    SIDEBAR = "#222222"
    BUTTON = "#004cff"
    HOVER = "#6694ff"
    CARD = "#444444"
    WHITE = "white"
    MUTED = "#aaaaaa"

    # ---------------- DASHBOARD ----------------

    def dashboard(self, window, username):
        self.admin_id = username  # Store the admin ID for later use 
        import database

        self.window = window

        # Remove previous screens
        for name in ("cust", "form", "btn", "homepage", "dash"):
            widget = getattr(window, name, None)

            if widget:
                try:
                    widget.destroy()
                except:
                    pass

        # Top logout area
        window.btn = Frame(window, bg=self.BG)
        window.btn.pack(anchor="nw", padx=20, pady=20)

        Button(
            window.btn,
            text="Logout",
            padx=10,
            pady=5,
            font=("Arial", 14),
            bg=self.BUTTON,
            fg=self.WHITE,
            activebackground=self.HOVER,
            relief="flat",
            bd=0,
            cursor="hand2",
            command=lambda: self.logout(window)
        ).pack()

        # Main area
        self.main = Frame(window, bg=self.BG)
        self.main.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = Frame(
            self.main,
            bg=self.SIDEBAR,
            width=220
        )
        self.sidebar.pack(side=LEFT, fill="y")
        self.sidebar.pack_propagate(False)

        # Content area
        self.content = Frame(
            self.main,
            bg=self.BG
        )
        self.content.pack(
            side=LEFT,
            fill="both",
            expand=True
        )

        # Sidebar title
        Label(
            self.sidebar,
            text="ADMIN",
            bg=self.SIDEBAR,
            fg=self.WHITE,
            font=("Arial", 23, "bold")
        ).pack(pady=(30, 5))

        Label(
            self.sidebar,
            text="OWNER PANEL",
            bg=self.SIDEBAR,
            fg=self.HOVER,
            font=("Arial", 11, "bold")
        ).pack(pady=(0, 30))

        # Navigation
        self.nav_button("Overview", self.show_dashboard)
        self.nav_button("Products", self.show_products)
        self.nav_button("Supply Requests", self.show_requests)
        self.nav_button("Quotations", self.show_quotations)
        self.nav_button("Deliveries", self.show_deliveries)
        self.nav_button("Supply History", self.show_history)
        self.nav_button("Employees", self.show_employees)
        self.nav_button("Suppliers", self.show_suppliers)
        self.nav_button("My Account", self.show_account)

        self.show_dashboard()

    # ---------------- LOGOUT ----------------

    def logout(self, window):

        if hasattr(self, "main"):
            self.main.destroy()

        if hasattr(window, "btn") and window.btn:
            window.btn.destroy()

        window.dashboard()

    # ---------------- NAVIGATION BUTTONS ----------------

    def nav_button(self, text, command):

        Button(
            self.sidebar,
            text=text,
            font=("Arial", 13),
            bg=self.BUTTON,
            fg=self.WHITE,
            activebackground=self.HOVER,
            activeforeground=self.WHITE,
            relief="flat",
            bd=0,
            cursor="hand2",
            command=command
        ).pack(
            fill="x",
            padx=12,
            pady=7,
            ipady=9
        )

    # ---------------- CONTENT HELPERS ----------------

    def clear_content(self):

        for widget in self.content.winfo_children():
            widget.destroy()

    def heading(self, title):

        Label(
            self.content,
            text=title,
            bg=self.BG,
            fg=self.WHITE,
            font=("Montserrat", 27, "bold")
        ).pack(pady=25)

    # ---------------- OVERVIEW ----------------

    def show_dashboard(self):

        import database

        self.clear_content()
        self.heading("Admin Dashboard")

        try:
            stats = database.get_admin_dashboard_stats()

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                str(e)
            )
            return

        # Statistics
        stats_frame = Frame(self.content, bg=self.BG)
        stats_frame.pack(pady=5)

        cards = [
            ("Total Products", stats["products"]),
            ("Employees", stats["employees"]),
            ("Suppliers", stats["suppliers"]),
            ("Low Stock Products", stats["low_stock"]),
            ("Pending Requests", stats["pending_requests"]),
            ("Pending Quotations", stats["pending_quotations"]),
            ("Awaiting Receipt", stats["awaiting_receipt"])
        ]

        for index, (title, count) in enumerate(cards):

            card = Frame(
                stats_frame,
                bg=self.CARD,
                padx=15,
                pady=12
            )

            card.grid(
                row=index // 4,
                column=index % 4,
                padx=8,
                pady=8,
                sticky="nsew"
            )

            Label(
                card,
                text=title,
                bg=self.CARD,
                fg=self.MUTED,
                font=("Arial", 12)
            ).pack()

            Label(
                card,
                text=str(count),
                bg=self.CARD,
                fg=self.WHITE,
                font=("Arial", 25, "bold")
            ).pack(pady=8)

        for column in range(4):
            stats_frame.grid_columnconfigure(
                column,
                weight=1
            )

        # Dynamic pending tasks
        task_frame = Frame(
            self.content,
            bg=self.CARD,
            padx=5,
            pady=5
        )
        task_frame.pack(
            fill="x",
            padx=5,
            pady=5
        )

        Label(
            task_frame,
            text="Pending Tasks",
            bg=self.CARD,
            fg=self.WHITE,
            font=("Arial", 17, "bold")
        ).pack(anchor="w", pady=(0, 15))

        tasks = []

        if stats["pending_requests"] > 0:
            tasks.append(
                f'{stats["pending_requests"]} supply request(s) awaiting action'
            )

        if stats["pending_quotations"] > 0:
            tasks.append(
                f'{stats["pending_quotations"]} quotation(s) awaiting review'
            )

        if stats["awaiting_receipt"] > 0:
            tasks.append(
                f'{stats["awaiting_receipt"]} delivery/deliveries awaiting receipt confirmation'
            )

        if stats["low_stock"] > 0:
            tasks.append(
                f'{stats["low_stock"]} product(s) have low stock'
            )

        if not tasks:
            tasks.append("There are no pending tasks right now.")

        for task in tasks:

            Label(
                task_frame,
                text="•  " + task,
                bg=self.CARD,
                fg=self.MUTED,
                font=("Arial", 12)
            ).pack(anchor="w", pady=6)

    # ---------------- PRODUCTS ----------------
   
    def show_products(self):

        import database

        self.clear_content()
        self.heading("Product Management")

        container = Frame(self.content, bg=self.BG)
        container.pack(fill="both", expand=True, padx=20, pady=5)

        # ---------------- PRODUCT TABLE ----------------

        # ---------------- PRODUCT TABLE ----------------

        table_frame = Frame(container, bg=self.CARD)
        table_frame.pack(fill="both", expand=True)

        columns = (
            "id",
            "name",
            "rate",
            "stock",
            "reorder",
            "suppliers"
        )

        self.product_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=7,
            selectmode="browse"
        )

        headings = {
            "id": "ID",
            "name": "Product Name",
            "rate": "Selling Price",
            "stock": "Stock",
            "reorder": "Reorder At",
            "suppliers": "Suppliers"
        }

        widths = {
            "id": 55,
            "name": 160,
            "rate": 110,
            "stock": 75,
            "reorder": 90,
            "suppliers": 220
        }

        for col in columns:
            self.product_tree.heading(col, text=headings[col])
            self.product_tree.column(
                col,
                width=widths[col],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.product_tree.yview
        )

        self.product_tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.product_tree.pack(
            side=LEFT,
            fill="both",
            expand=True
        )

        scrollbar.pack(side=RIGHT, fill="y")

        # Dark theme for the table
        style = ttk.Style()

        style.configure(
            "Treeview",
            background=self.CARD,
            foreground=self.WHITE,
            fieldbackground=self.CARD,
            rowheight=15,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background=self.BUTTON,
            foreground="black",
            font=("Arial", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", self.BUTTON)],
            foreground=[("selected", "white")]
        )
        self.product_rows = {}
        # ---------------- FORM ----------------

        form_frame = Frame(
            container,
            bg=self.CARD,
            padx=20,
            pady=5
        )
        form_frame.pack(fill="x", pady=12)

        Label(
            form_frame,
            text="Product Details",
            bg=self.CARD,
            fg=self.WHITE,
            font=("Arial", 17, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=(0, 12))

        selected_id = StringVar()
        name_var = StringVar()
        rate_var = StringVar()
        stock_var = StringVar()
        reorder_var = StringVar(value="10")

        def make_field(label_text, variable, row, readonly=False):

            Label(
                form_frame,
                text=label_text,
                bg=self.CARD,
                fg=self.MUTED,
                font=("Arial", 11)
            ).grid(row=row, column=0, sticky="w", pady=5)

            entry = Entry(
                form_frame,
                textvariable=variable,
                font=("Arial", 12),
                bg="#555555",
                fg=self.WHITE,
                insertbackground=self.WHITE,
                relief="flat",
                width=30
            )

            entry.grid(
                row=row,
                column=1,
                sticky="ew",
                padx=10,
                pady=5
            )

            if readonly:
                entry.config(state="readonly")

        make_field("Product ID:", selected_id, 1, True)
        make_field("Product Name:", name_var, 2)
        make_field("Selling Price:", rate_var, 3)
        make_field("Stock Quantity:", stock_var, 4)
        make_field("Reorder Quantity:", reorder_var, 5)

        # ---------------- SUPPLIER SELECTION ----------------

        Label(
            form_frame,
            text="Assigned Suppliers:",
            bg=self.CARD,
            fg=self.MUTED,
            font=("Arial", 11)
        ).grid(row=6, column=0, sticky="nw", pady=8)

        supplier_frame = Frame(form_frame, bg=self.CARD)
        supplier_frame.grid(
            row=6,
            column=1,
            sticky="ew",
            padx=10,
            pady=5
        )

        supplier_list = Listbox(
            supplier_frame,
            selectmode=MULTIPLE,
            height=5,
            exportselection=False,
            bg="#555555",
            fg=self.WHITE,
            selectbackground=self.BUTTON,
            selectforeground=self.WHITE,
            font=("Arial", 11),
            relief="flat",
            bd=0
        )

        supplier_list.pack(fill="x")

        Label(
            supplier_frame,
            text="Hold Ctrl or Shift to select multiple suppliers.",
            bg=self.CARD,
            fg=self.MUTED,
            font=("Arial", 9)
        ).pack(anchor="w", pady=4)

        supplier_options = []

        def on_product_select(event):

            selection = self.product_tree.selection()

            if not selection:
                return

            product_id = int(selection[0])
            product = self.product_rows.get(product_id)

            if product:
                select_product(product)


        self.product_tree.bind(
            "<<TreeviewSelect>>",
            on_product_select
        )

        def load_suppliers():

            supplier_list.delete(0, END)
            supplier_options.clear()

            try:
                supplier_options.extend(database.get_all_suppliers())

                for supplier_id, supplier_name in supplier_options:
                    supplier_list.insert(
                        END,
                        f"{supplier_name} (ID: {supplier_id})"
                    )

            except Exception as e:
                messagebox.showerror("Database Error", str(e))

        def get_selected_supplier_ids():

            selected_indices = supplier_list.curselection()

            return [
                supplier_options[index][0]
                for index in selected_indices
            ]

        def select_product_suppliers(product_id):

            supplier_list.selection_clear(0, END)

            assigned = database.get_product_suppliers(product_id)

            assigned_ids = {
                supplier[0] for supplier in assigned
            }

            for index, supplier in enumerate(supplier_options):

                if supplier[0] in assigned_ids:
                    supplier_list.selection_set(index)

        # ---------------- CLEAR FORM ----------------

        def clear_form():

            selected_id.set("")
            name_var.set("")
            rate_var.set("")
            stock_var.set("")
            reorder_var.set("10")

            supplier_list.selection_clear(0, END)

        # ---------------- SELECT PRODUCT ----------------

        def select_product(product):

            product_id, name, rate, stock, reorder_qty = product

            selected_id.set(str(product_id))
            name_var.set(str(name))
            rate_var.set(str(rate))
            stock_var.set(str(stock))
            reorder_var.set(str(reorder_qty))

            try:
                select_product_suppliers(product_id)
            except Exception as e:
                messagebox.showerror("Database Error", str(e))

        # ---------------- VALIDATION ----------------

        def get_values():

            name = name_var.get().strip()
            rate = rate_var.get().strip()
            stock = stock_var.get().strip()
            reorder = reorder_var.get().strip()

            if not name:
                messagebox.showerror(
                    "Invalid Input",
                    "Please enter a product name."
                )
                return None

            if len(name) > 30:
                messagebox.showerror(
                    "Invalid Input",
                    "Product name cannot exceed 30 characters."
                )
                return None

            try:
                rate = float(rate)
                stock = int(stock)
                reorder = int(reorder)

                if rate <= 0 or stock < 0 or reorder < 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Input",
                    "Enter a positive selling price and "
                    "non-negative whole numbers for stock "
                    "and reorder quantity."
                )
                return None

            return name, rate, stock, reorder

        # ---------------- ADD PRODUCT ----------------

        def add():

            values = get_values()

            if values is None:
                return

            name, rate, stock, reorder = values
            supplier_ids = get_selected_supplier_ids()

            try:
                new_id = database.add_product(
                    name,
                    rate,
                    stock,
                    reorder
                )

                database.set_product_suppliers(
                    new_id,
                    supplier_ids
                )

                messagebox.showinfo(
                    "Success",
                    f"Product added successfully!\n"
                    f"Product ID: {new_id}"
                )

                clear_form()
                refresh_table()

            except Exception as e:
                messagebox.showerror("Database Error", str(e))
                refresh_table()

        # ---------------- UPDATE PRODUCT ----------------

        def update():

            if not selected_id.get():
                messagebox.showwarning(
                    "Select Product",
                    "Please select a product from the table."
                )
                return

            values = get_values()

            if values is None:
                return

            name, rate, stock, reorder = values
            supplier_ids = get_selected_supplier_ids()

            try:
                product_id = int(selected_id.get())

                database.update_product(
                    product_id,
                    name,
                    rate,
                    stock,
                    reorder
                )

                database.set_product_suppliers(
                    product_id,
                    supplier_ids
                )

                messagebox.showinfo(
                    "Success",
                    "Product updated successfully."
                )

                clear_form()
                refresh_table()

            except Exception as e:
                messagebox.showerror("Database Error", str(e))

        # ---------------- REMOVE PRODUCT ----------------

        def remove():

            if not selected_id.get():
                messagebox.showwarning(
                    "Select Product",
                    "Please select a product first."
                )
                return

            product_id = int(selected_id.get())

            confirm = messagebox.askyesno(
                "Confirm Removal",
                f"Remove product ID {product_id}?"
            )

            if not confirm:
                return

            try:
                database.remove_product(product_id)

                messagebox.showinfo(
                    "Success",
                    "Product removed successfully."
                )

                clear_form()
                refresh_table()

            except Exception as e:
                messagebox.showerror(
                    "Cannot Remove Product",
                    str(e)
                )

        # ---------------- REFRESH TABLE ----------------

        def refresh_table():

            for item in self.product_tree.get_children():
                self.product_tree.delete(item)

            self.product_rows.clear()

            try:
                product_data = database.products()

                for product in product_data:

                    product_id = product[0]

                    assigned = database.get_product_suppliers(product_id)

                    supplier_names = ", ".join(
                        supplier[1] for supplier in assigned
                    ) or "Not assigned"

                    self.product_tree.insert(
                        "",
                        END,
                        iid=str(product_id),
                        values=(
                            product_id,
                            product[1],
                            f"₹{product[2]:.2f}",
                            product[3],
                            product[4],
                            supplier_names
                        )
                    )

                    self.product_rows[product_id] = product

            except Exception as e:
                messagebox.showerror("Database Error", str(e))  
    
    # ---------------- BUTTONS ----------------

        button_frame = Frame(form_frame, bg=self.CARD)
        button_frame.grid(
            row=7,
            column=0,
            columnspan=2,
            pady=(5, 0)
        )

        def action_button(text, command):

            Button(
                button_frame,
                text=text,
                command=command,
                font=("Arial", 10, "bold"),
                bg=self.BUTTON,
                fg=self.WHITE,
                activebackground=self.HOVER,
                activeforeground=self.WHITE,
                relief="flat",
                bd=0,
                cursor="hand2",
                padx=15,
                pady=5
            ).pack(side=LEFT, padx=5)

        action_button("Add Product", add)
        action_button("Update Product", update)
        action_button("Remove Product", remove)
        action_button("Clear", clear_form)
        action_button("Refresh", refresh_table)

        form_frame.grid_columnconfigure(1, weight=1)

        load_suppliers()
        refresh_table()

    # ---------------- OTHER SECTIONS ----------------

    def show_requests(self):

        import database
        from tkinter import ttk
        from datetime import datetime

        self.clear_content()
        self.heading("Supply Request Management")

        container = Frame(self.content, bg=self.BG)
        container.pack(fill="both", expand=True, padx=20, pady=5)

        # ---------------- REQUEST TABLE ----------------

        table_frame = Frame(container, bg=self.CARD)
        table_frame.pack(fill="both", expand=True)

        columns = (
            "id", "product", "supplier",
            "quantity", "type", "month", "status"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=8
        )

        headings = {
            "id": "Request ID",
            "product": "Product",
            "supplier": "Supplier",
            "quantity": "Quantity",
            "type": "Type",
            "month": "Scheduled Month",
            "status": "Status"
        }

        for col in columns:
            tree.heading(col, text=headings[col])
            tree.column(col, width=110, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )

        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=LEFT, fill="both", expand=True)
        scrollbar.pack(side=RIGHT, fill="y")

        style = ttk.Style()
        style.configure(
            "Treeview",
            background=self.CARD,
            foreground=self.WHITE,
            fieldbackground=self.CARD,
            rowheight=15
        )
        style.configure(
            "Treeview.Heading",
            background=self.BUTTON,
            foreground="black",
            font=("Arial", 10, "bold")
        )

        # ---------------- CREATE REQUEST FORM ----------------

        form = Frame(container, bg=self.CARD, padx=20, pady=15)
        form.pack(fill="x", pady=12)

        Label(
            form,
            text="Create Supply Request",
            bg=self.CARD,
            fg=self.WHITE,
            font=("Arial", 17, "bold")
        ).grid(row=0, column=0, columnspan=2, pady=(0, 12))

        Label(
            form, text="Product:",
            bg=self.CARD, fg=self.MUTED
        ).grid(row=1, column=0, sticky="w", pady=6)

        products = database.products()

        product_map = {
            f"{p[0]} - {p[1]}": p[0]
            for p in products
        }

        product_var = StringVar()

        product_box = ttk.Combobox(
            form,
            textvariable=product_var,
            values=list(product_map.keys()),
            state="readonly",
            width=35
        )

        product_box.grid(row=1, column=1, sticky="w", pady=6)

        Label(
            form, text="Suppliers:",
            bg=self.CARD, fg=self.MUTED
        ).grid(row=2, column=0, sticky="nw", pady=6)

        supplier_list = Listbox(
            form,
            selectmode=MULTIPLE,
            height=4,
            exportselection=False,
            bg="#555555",
            fg=self.WHITE,
            selectbackground=self.BUTTON,
            font=("Arial", 10),
            width=35
        )

        supplier_list.grid(row=2, column=1, sticky="w", pady=6)

        assigned_suppliers = []

        def load_assigned_suppliers(event=None):

            supplier_list.delete(0, END)
            assigned_suppliers.clear()

            selected = product_var.get()

            if not selected:
                return

            product_id = product_map[selected]

            try:
                assigned_suppliers.extend(
                    database.get_product_suppliers(product_id)
                )

                for supplier_id, supplier_name in assigned_suppliers:
                    supplier_list.insert(
                        END,
                        f"{supplier_name} (ID: {supplier_id})"
                    )

            except Exception as e:
                messagebox.showerror("Database Error", str(e))

        product_box.bind(
            "<<ComboboxSelected>>",
            load_assigned_suppliers
        )

        Label(
            form, text="Requested Quantity:",
            bg=self.CARD, fg=self.MUTED
        ).grid(row=3, column=0, sticky="w", pady=6)

        quantity_var = StringVar()

        Entry(
            form,
            textvariable=quantity_var,
            bg="#555555",
            fg=self.WHITE,
            insertbackground=self.WHITE,
            relief="flat",
            font=("Arial", 12),
            width=37
        ).grid(row=3, column=1, sticky="w", pady=6)

        Label(
            form, text="Request Type:",
            bg=self.CARD, fg=self.MUTED
        ).grid(row=4, column=0, sticky="w", pady=6)

        type_var = StringVar(value="Emergency")

        type_box = ttk.Combobox(
            form,
            textvariable=type_var,
            values=["Emergency", "Monthly"],
            state="readonly",
            width=35
        )

        type_box.grid(row=4, column=1, sticky="w", pady=6)

        Label(
            form, text="Scheduled Month (YYYY-MM):",
            bg=self.CARD, fg=self.MUTED
        ).grid(row=5, column=0, sticky="w", pady=6)

        month_var = StringVar()

        Entry(
            form,
            textvariable=month_var,
            bg="#555555",
            fg=self.WHITE,
            insertbackground=self.WHITE,
            relief="flat",
            font=("Arial", 12),
            width=37
        ).grid(row=5, column=1, sticky="w", pady=6)

        Label(
            form,
            text="For Emergency requests, leave the month blank.",
            bg=self.CARD,
            fg=self.MUTED,
            font=("Arial", 9)
        ).grid(row=6, column=1, sticky="w")

        # ---------------- SUBMIT REQUEST ----------------

        def create_request():

            selected = product_var.get()

            if not selected:
                messagebox.showwarning(
                    "Missing Product",
                    "Please select a product."
                )
                return

            selected_indices = supplier_list.curselection()

            if not selected_indices:
                messagebox.showwarning(
                    "Missing Supplier",
                    "Please select at least one supplier."
                )
                return

            try:
                quantity = int(quantity_var.get())

                if quantity <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Quantity",
                    "Enter a positive whole number."
                )
                return

            request_type = type_var.get()
            scheduled_month = None

            if request_type == "Monthly":

                try:
                    month = datetime.strptime(
                        month_var.get().strip(),
                        "%Y-%m"
                    )

                    scheduled_month = month.strftime("%Y-%m-01")

                except ValueError:
                    messagebox.showerror(
                        "Invalid Month",
                        "Enter the month in YYYY-MM format."
                    )
                    return

            elif month_var.get().strip():
                messagebox.showerror(
                    "Invalid Month",
                    "Leave the month blank for Emergency requests."
                )
                return

            supplier_ids = [
                assigned_suppliers[index][0]
                for index in selected_indices
            ]

            product_id = product_map[selected]

            try:
                created = database.create_admin_supply_requests(
                    product_id,
                    supplier_ids,
                    quantity,
                    request_type,
                    scheduled_month
                )

                messagebox.showinfo(
                    "Success",
                    f"{len(created)} supply request(s) created."
                )

                quantity_var.set("")
                month_var.set("")
                supplier_list.selection_clear(0, END)

                refresh_requests()

            except Exception as e:
                messagebox.showerror(
                    "Request Error",
                    str(e)
                )

        Button(
            form,
            text="Create Supply Requests",
            command=create_request,
            bg=self.BUTTON,
            fg=self.WHITE,
            activebackground=self.HOVER,
            relief="flat",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        ).grid(row=7, column=0, columnspan=2, pady=(15, 0))

        # ---------------- REFRESH REQUEST TABLE ----------------

        def refresh_requests():

            for item in tree.get_children():
                tree.delete(item)

            try:
                requests = database.get_all_admin_supply_requests()

                for request in requests:

                    request_id, product, supplier, quantity, req_type, month, status, created = request

                    if month:
                        month = month.strftime("%Y-%m")

                    else:
                        month = "-"

                    tree.insert(
                        "",
                        END,
                        values=(
                            request_id,
                            product,
                            supplier,
                            quantity,
                            req_type,
                            month,
                            status
                        )
                    )

            except Exception as e:
                messagebox.showerror("Database Error", str(e))

        refresh_requests()
  
    def show_quotations(self):

        import database
        from tkinter import ttk

        self.clear_content()
        self.heading("Quotation Management")

        container = Frame(self.content, bg=self.BG)
        container.pack(fill="both", expand=True, padx=20, pady=5)

        # ---------------- QUOTATION TABLE ----------------

        table_frame = Frame(container, bg=self.CARD)
        table_frame.pack(fill="both", expand=True)

        columns = (
            "id", "request", "product", "supplier",
            "quantity", "status", "offer", "offered_by"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=7
        )

        headings = {
            "id": "Quotation ID",
            "request": "Request ID",
            "product": "Product",
            "supplier": "Supplier",
            "quantity": "Quantity",
            "status": "Status",
            "offer": "Current Offer",
            "offered_by": "Offered By"
        }

        widths = {
            "id": 85,
            "request": 85,
            "product": 130,
            "supplier": 130,
            "quantity": 75,
            "status": 100,
            "offer": 105,
            "offered_by": 95
        }

        for col in columns:
            tree.heading(col, text=headings[col])
            tree.column(
                col,
                width=widths[col],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )

        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=LEFT, fill="both", expand=True)
        scrollbar.pack(side=RIGHT, fill="y")

        style = ttk.Style()
        style.configure(
            "Treeview",
            background=self.CARD,
            foreground=self.WHITE,
            fieldbackground=self.CARD,
            rowheight=22
        )

        style.configure(
            "Treeview.Heading",
            background=self.BUTTON,
            foreground="black",
            font=("Arial", 10, "bold")
        )

        # ---------------- QUOTATION DETAILS ----------------

        details = Frame(
            container,
            bg=self.CARD,
            padx=15,
            pady=10
        )
        details.pack(fill="both", expand=True, pady=10)

        Label(
            details,
            text="Quotation Details & Negotiation History",
            bg=self.CARD,
            fg=self.WHITE,
            font=("Arial", 15, "bold")
        ).pack(anchor="w", pady=(0, 8))

        info_var = StringVar(
            value="Select a quotation from the table."
        )

        Label(
            details,
            textvariable=info_var,
            bg=self.CARD,
            fg=self.MUTED,
            font=("Arial", 10)
        ).pack(anchor="w", pady=(0, 8))

        history_frame = Frame(details, bg=self.CARD)
        history_frame.pack(fill="both", expand=True)

        history_columns = (
            "offer_id",
            "sender",
            "price",
            "status",
            "created"
        )

        history_tree = ttk.Treeview(
            history_frame,
            columns=history_columns,
            show="headings",
            height=4
        )

        history_headings = {
            "offer_id": "Offer ID",
            "sender": "Offered By",
            "price": "Unit Cost",
            "status": "Offer Status",
            "created": "Date"
        }

        for col in history_columns:
            history_tree.heading(
                col,
                text=history_headings[col]
            )
            history_tree.column(
                col,
                width=120,
                anchor="center"
            )

        history_tree.pack(
            side=LEFT,
            fill="both",
            expand=True
        )

        history_scroll = ttk.Scrollbar(
            history_frame,
            orient="vertical",
            command=history_tree.yview
        )

        history_tree.configure(
            yscrollcommand=history_scroll.set
        )

        history_scroll.pack(side=RIGHT, fill="y")

        # ---------------- COUNTEROFFER FORM ----------------

        action_frame = Frame(
            container,
            bg=self.CARD,
            padx=15,
            pady=12
        )
        action_frame.pack(fill="x")

        Label(
            action_frame,
            text="Your Counteroffer (₹ per unit):",
            bg=self.CARD,
            fg=self.MUTED
        ).grid(row=0, column=0, padx=5, pady=5)

        price_var = StringVar()

        Entry(
            action_frame,
            textvariable=price_var,
            bg="#555555",
            fg=self.WHITE,
            insertbackground=self.WHITE,
            relief="flat",
            font=("Arial", 11),
            width=18
        ).grid(row=0, column=1, padx=5, pady=5)

        selected_quotation = {}

        # ---------------- CLEAR HISTORY ----------------

        def clear_history():

            for item in history_tree.get_children():
                history_tree.delete(item)

        # ---------------- SELECT QUOTATION ----------------

        def select_quotation(event=None):

            selection = tree.selection()

            if not selection:
                return

            quotation_id = int(selection[0])

            quotation = selected_quotation.get(
                quotation_id
            )

            if not quotation:
                return

            (
                qid,
                request_id,
                product,
                supplier,
                quantity,
                req_type,
                status,
                agreed_cost,
                current_offer,
                offered_by
            ) = quotation

            offer_text = (
                f"₹{current_offer:.2f}"
                if current_offer is not None
                else "No pending offer"
            )

            info_var.set(
                f"Quotation #{qid} | {product} | "
                f"Supplier: {supplier} | "
                f"Quantity: {quantity} | "
                f"Status: {status} | "
                f"Current offer: {offer_text}"
            )

            clear_history()

            try:
                history = database.get_quotation_history(
                    quotation_id
                )

                for offer in history:

                    offer_id, sender, cost, offer_status, created, responded = offer

                    if created:
                        created = created.strftime(
                            "%d-%m-%Y %H:%M"
                        )

                    history_tree.insert(
                        "",
                        END,
                        values=(
                            offer_id,
                            sender,
                            f"₹{cost:.2f}",
                            offer_status,
                            created
                        )
                    )

            except Exception as e:
                messagebox.showerror(
                    "History Error",
                    str(e)
                )

        tree.bind(
            "<<TreeviewSelect>>",
            select_quotation
        )

        # ---------------- REFRESH QUOTATIONS ----------------

        def refresh_quotations():

            for item in tree.get_children():
                tree.delete(item)

            selected_quotation.clear()
            clear_history()

            info_var.set(
                "Select a quotation from the table."
            )

            price_var.set("")

            try:
                quotations = database.get_all_admin_quotations()

                for quotation in quotations:

                    (
                        qid,
                        request_id,
                        product,
                        supplier,
                        quantity,
                        req_type,
                        status,
                        agreed_cost,
                        current_offer,
                        offered_by
                    ) = quotation

                    offer_text = (
                        f"₹{current_offer:.2f}"
                        if current_offer is not None
                        else "-"
                    )

                    tree.insert(
                        "",
                        END,
                        iid=str(qid),
                        values=(
                            qid,
                            request_id,
                            product,
                            supplier,
                            quantity,
                            status,
                            offer_text,
                            offered_by or "-"
                        )
                    )

                    selected_quotation[qid] = quotation

            except Exception as e:
                messagebox.showerror(
                    "Database Error",
                    str(e)
                )

        # ---------------- CHECK SELECTED QUOTATION ----------------

        def get_selected():

            selection = tree.selection()

            if not selection:
                messagebox.showwarning(
                    "No Selection",
                    "Please select a quotation first."
                )
                return None

            quotation_id = int(selection[0])

            quotation = selected_quotation.get(
                quotation_id
            )

            if not quotation:
                return None

            return quotation

        # ---------------- COUNTEROFFER ----------------

        def make_counteroffer():

            quotation = get_selected()

            if not quotation:
                return

            qid = quotation[0]
            status = quotation[6]
            offered_by = quotation[9]

            if status != "Negotiating":
                messagebox.showwarning(
                    "Unavailable",
                    "This quotation is no longer under negotiation."
                )
                return

            if offered_by != "Supplier":
                messagebox.showwarning(
                    "Wait for Supplier",
                    "Your previous offer is pending. "
                    "Wait for the supplier to respond."
                )
                return

            try:
                price = float(price_var.get())

                if price <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Invalid Price",
                    "Enter a valid price greater than zero."
                )
                return

            try:
                result = database.counter_admin_quotation(
                    qid,
                    price
                )

                if result == "success":
                    messagebox.showinfo(
                        "Success",
                        "Counteroffer sent successfully."
                    )
                    refresh_quotations()

                else:
                    messagebox.showerror(
                        "Counteroffer Failed",
                        f"Could not send counteroffer: {result}"
                    )

            except Exception as e:
                messagebox.showerror(
                    "Database Error",
                    str(e)
                )

        # ---------------- ACCEPT / REJECT ----------------

        def respond(decision):

            quotation = get_selected()

            if not quotation:
                return

            qid = quotation[0]
            status = quotation[6]
            offered_by = quotation[9]

            if status != "Negotiating":
                messagebox.showwarning(
                    "Unavailable",
                    "This quotation is no longer under negotiation."
                )
                return

            if offered_by != "Supplier":
                messagebox.showwarning(
                    "Wait for Supplier",
                    "You can only respond to a supplier's pending offer."
                )
                return

            if not messagebox.askyesno(
                "Confirm Decision",
                f"Are you sure you want to {decision.lower()} "
                f"this quotation?"
            ):
                return

            try:
                result = database.admin_respond_to_quotation(
                    qid,
                    decision
                )

                if result == "success":

                    messagebox.showinfo(
                        "Success",
                        f"Quotation {decision.lower()} successfully."
                    )

                    refresh_quotations()

                else:
                    messagebox.showerror(
                        "Action Failed",
                        f"Could not process decision: {result}"
                    )

            except Exception as e:
                messagebox.showerror(
                    "Database Error",
                    str(e)
                )

        # ---------------- BUTTONS ----------------

        Button(
            action_frame,
            text="Send Counteroffer",
            command=make_counteroffer,
            bg=self.BUTTON,
            fg=self.WHITE,
            activebackground=self.HOVER,
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=7,
            cursor="hand2"
        ).grid(row=0, column=2, padx=5)

        Button(
            action_frame,
            text="Accept",
            command=lambda: respond("Accepted"),
            bg="#16803c",
            fg=self.WHITE,
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=7,
            cursor="hand2"
        ).grid(row=0, column=3, padx=5)

        Button(
            action_frame,
            text="Reject",
            command=lambda: respond("Rejected"),
            bg="#b52b2b",
            fg=self.WHITE,
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=7,
            cursor="hand2"
        ).grid(row=0, column=4, padx=5)

        Button(
            action_frame,
            text="Refresh",
            command=refresh_quotations,
            bg="#555555",
            fg=self.WHITE,
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=7,
            cursor="hand2"
        ).grid(row=0, column=5, padx=5)

        refresh_quotations()
    
    def show_deliveries(self):

        import database
        from tkinter import ttk

        self.clear_content()
        self.heading("Delivery Management")

        container = Frame(self.content, bg=self.BG)
        container.pack(fill="both", expand=True, padx=20, pady=5)

        # ---------------- DELIVERY TABLE ----------------

        table_frame = Frame(container, bg=self.CARD)
        table_frame.pack(fill="both", expand=True)

        columns = (
            "request_id",
            "product_id",
            "product",
            "supplier",
            "quantity",
            "status",
            "date"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        headings = {
            "request_id": "Request ID",
            "product_id": "Product ID",
            "product": "Product",
            "supplier": "Supplier",
            "quantity": "Quantity",
            "status": "Status",
            "date": "Request Date"
        }

        widths = {
            "request_id": 85,
            "product_id": 85,
            "product": 140,
            "supplier": 140,
            "quantity": 85,
            "status": 110,
            "date": 130
        }

        for col in columns:
            tree.heading(col, text=headings[col])
            tree.column(
                col,
                width=widths[col],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )

        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=LEFT, fill="both", expand=True)
        scrollbar.pack(side=RIGHT, fill="y")

        # ---------------- DELIVERY DETAILS ----------------

        details = Frame(
            container,
            bg=self.CARD,
            padx=20,
            pady=15
        )
        details.pack(fill="x", pady=12)

        Label(
            details,
            text="Delivery Confirmation",
            bg=self.CARD,
            fg=self.WHITE,
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 10))

        info_var = StringVar(
            value="Select a delivery from the table."
        )

        Label(
            details,
            textvariable=info_var,
            bg=self.CARD,
            fg=self.MUTED,
            font=("Arial", 11)
        ).pack(anchor="w", pady=5)

        selected_request = {}

        # ---------------- SELECT DELIVERY ----------------

        def select_delivery(event=None):

            selection = tree.selection()

            if not selection:
                return

            request_id = int(selection[0])

            request = selected_request.get(request_id)

            if not request:
                return

            (
                rid,
                product_id,
                product,
                supplier,
                quantity,
                status,
                created
            ) = request

            info_var.set(
                f"Request #{rid} | Product: {product} | "
                f"Supplier: {supplier} | Quantity: {quantity} | "
                f"Status: {status}"
            )

        tree.bind(
            "<<TreeviewSelect>>",
            select_delivery
        )

        # ---------------- CONFIRM DELIVERY ----------------

        def confirm_delivery():

            selection = tree.selection()

            if not selection:
                messagebox.showwarning(
                    "No Selection",
                    "Please select a delivery first."
                )
                return

            request_id = int(selection[0])

            request = selected_request.get(request_id)

            if not request:
                return

            status = request[5]

            if status != "Delivered":
                messagebox.showwarning(
                    "Not Ready",
                    "The supplier must mark this request as "
                    "Delivered before you can confirm receipt."
                )
                return

            if not messagebox.askyesno(
                "Confirm Receipt",
                "Have you checked and received these goods?\n\n"
                f"Product: {request[2]}\n"
                f"Supplier: {request[3]}\n"
                f"Quantity: {request[4]}\n\n"
                "Confirming will increase product stock."
            ):
                return

            try:

                result = database.admin_confirm_delivery(
                    request_id
                )

                if result == "success":

                    messagebox.showinfo(
                        "Success",
                        "Delivery confirmed!\n"
                        "Product stock has been updated and "
                        "the request is now closed."
                    )

                    refresh_deliveries()

                elif result == "not_delivered":

                    messagebox.showwarning(
                        "Not Delivered",
                        "The supplier has not marked this "
                        "request as Delivered."
                    )

                elif result == "already_received":

                    messagebox.showwarning(
                        "Already Confirmed",
                        "This delivery has already been confirmed."
                    )

                else:

                    messagebox.showerror(
                        "Confirmation Failed",
                        f"Could not confirm delivery: {result}"
                    )

            except Exception as e:

                messagebox.showerror(
                    "Database Error",
                    str(e)
                )

        # ---------------- REFRESH TABLE ----------------

        def refresh_deliveries():

            for item in tree.get_children():
                tree.delete(item)

            selected_request.clear()

            info_var.set(
                "Select a delivery from the table."
            )

            try:

                deliveries = database.get_admin_deliveries()

                for delivery in deliveries:

                    (
                        request_id,
                        product_id,
                        product,
                        supplier,
                        quantity,
                        status,
                        created
                    ) = delivery

                    date_text = (
                        created.strftime("%d-%m-%Y")
                        if created else "-"
                    )

                    tree.insert(
                        "",
                        END,
                        iid=str(request_id),
                        values=(
                            request_id,
                            product_id,
                            product,
                            supplier,
                            quantity,
                            status,
                            date_text
                        )
                    )

                    selected_request[request_id] = delivery

            except Exception as e:

                messagebox.showerror(
                    "Database Error",
                    str(e)
                )

        # ---------------- BUTTONS ----------------

        Button(
            details,
            text="Confirm Receipt",
            command=confirm_delivery,
            bg="#16803c",
            fg=self.WHITE,
            activebackground="#219e50",
            relief="flat",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=9,
            cursor="hand2"
        ).pack(side=LEFT, padx=5, pady=10)

        Button(
            details,
            text="Refresh",
            command=refresh_deliveries,
            bg=self.BUTTON,
            fg=self.WHITE,
            activebackground=self.HOVER,
            relief="flat",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=9,
            cursor="hand2"
        ).pack(side=LEFT, padx=5, pady=10)

        refresh_deliveries()

    def show_history(self):

        import database

        self.clear_content()
        self.heading("Supply History")

        # ---------------- TABLE ----------------

        columns = (
            "request_id",
            "product",
            "supplier",
            "quantity",
            "type",
            "month",
            "unit_cost",
            "total_cost",
            "status",
            "date"
        )

        table_frame = Frame(self.content, bg=self.BG)
        table_frame.pack(
            fill='both',
            expand=True,
            padx=25,
            pady=15
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient=VERTICAL
        )

        scrollbar.pack(side=RIGHT, fill=Y)

        history_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show='headings',
            height=16,
            yscrollcommand=scrollbar.set
        )

        scrollbar.config(command=history_table.yview)

        headings = {
            "request_id": "Request ID",
            "product": "Product",
            "supplier": "Supplier",
            "quantity": "Quantity",
            "type": "Request Type",
            "month": "Scheduled Month",
            "unit_cost": "Unit Cost",
            "total_cost": "Total Cost",
            "status": "Status",
            "date": "Created At"
        }

        widths = {
            "request_id": 85,
            "product": 140,
            "supplier": 140,
            "quantity": 80,
            "type": 105,
            "month": 110,
            "unit_cost": 100,
            "total_cost": 110,
            "status": 100,
            "date": 145
        }

        for column in columns:

            history_table.heading(
                column,
                text=headings[column]
            )

            history_table.column(
                column,
                width=widths[column],
                anchor='center'
            )

        # ---------------- LOAD HISTORY ----------------

        records = database.get_admin_supply_history()

        received_count = 0
        rejected_count = 0
        total_procurement = 0

        for row in records:

            (
                request_id,
                product,
                supplier,
                quantity,
                request_type,
                month,
                status,
                unit_cost,
                created_at
            ) = row

            if status == "Received" and unit_cost is not None:
                unit_cost = float(unit_cost)
                total_cost = unit_cost * quantity
                total_procurement += total_cost

                unit_cost_display = f"₹{unit_cost:.2f}"
                total_cost_display = f"₹{total_cost:.2f}"

            else:
                unit_cost_display = "-"
                total_cost_display = "-"

            if status == "Received":
                received_count += 1
            elif status == "Rejected":
                rejected_count += 1

            history_table.insert(
                "",
                END,
                values=(
                    request_id,
                    product,
                    supplier,
                    quantity,
                    request_type,
                    month or "-",
                    unit_cost_display,
                    total_cost_display,
                    status,
                    created_at
                )
            )

        history_table.pack(
            side=LEFT,
            fill='both',
            expand=True
        )

        # ---------------- SUMMARY ----------------

        summary = Frame(
            self.content,
            bg=self.BG
        )
        summary.pack(fill='x', padx=30, pady=15)

        cards = [
            ("Total Records", len(records)),
            ("Received", received_count),
            ("Rejected", rejected_count),
            ("Procurement Value", f"₹{total_procurement:.2f}")
        ]

        for index, (title, value) in enumerate(cards):

            card = Frame(
                summary,
                bg='#444444',
                padx=20,
                pady=15
            )

            card.grid(
                row=0,
                column=index,
                padx=10,
                sticky='ew'
            )

            Label(
                card,
                text=title,
                bg='#444444',
                fg='#aaaaaa',
                font=('Arial', 11)
            ).pack()

            Label(
                card,
                text=str(value),
                bg='#444444',
                fg='white',
                font=('Arial', 17, 'bold')
            ).pack(pady=5)

            summary.grid_columnconfigure(index, weight=1)

    def show_employees(self):
        self.clear_content()
        self.heading("Employee Management")

        # ---------------- TABLE ----------------

        table_frame = Frame(self.content, bg="#333333")
        table_frame.pack(fill="both", expand=True, padx=15, pady=10)

        columns = (
            "ID", "Name", "Gender", "Age",
            "Mobile", "City", "Salary"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        widths = [60, 150, 90, 60, 130, 120, 100]

        for col, width in zip(columns, widths):
            tree.heading(col, text=col)
            tree.column(col, width=width, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ---------------- REFRESH TABLE ----------------

        def refresh_table():
            for item in tree.get_children():
                tree.delete(item)

            try:
                import database
                employees = database.get_all_employees()

                for emp in employees:
                    tree.insert("", "end", values=emp)

            except Exception as e:
                messagebox.showerror(
                    "Database Error",
                    str(e)
                )

        # ---------------- ADD / EDIT FORM ----------------

        def employee_form(edit=False):

            selected = tree.selection()

            if edit and not selected:
                messagebox.showwarning(
                    "Selection Required",
                    "Please select an employee first."
                )
                return

            old_data = None

            if edit:
                old_data = tree.item(selected[0], "values")

            win = Toplevel(self.content)
            win.title("Edit Employee" if edit else "Add Employee")
            win.geometry("430x570")
            win.configure(bg="#333333")
            win.resizable(False, False)
            win.transient(self.content)
            win.grab_set()

            Label(
                win,
                text="Edit Employee" if edit else "Add Employee",
                font=("Arial", 18, "bold"),
                bg="#333333",
                fg="white"
            ).pack(pady=15)

            form = Frame(win, bg="#333333")
            form.pack(fill="both", expand=True, padx=30)

            fields = [
                ("Name", "name"),
                ("Gender", "gender"),
                ("Age", "age"),
                ("Mobile Number", "mno"),
                ("City", "city"),
                ("Salary", "salary")
            ]

            entries = {}

            for i, (label, key) in enumerate(fields):

                Label(
                    form,
                    text=label,
                    bg="#333333",
                    fg="white",
                    font=("Arial", 10)
                ).grid(row=i, column=0, sticky="w", pady=7)

                if key == "gender":
                    entry = ttk.Combobox(
                        form,
                        values=["M", "F", "O"],
                        state="readonly",
                        width=23
                    )
                else:
                    entry = Entry(
                        form,
                        width=26,
                        font=("Arial", 10)
                    )

                entry.grid(row=i, column=1, pady=7)

                entries[key] = entry

            # Password is required only when adding an employee.

            if not edit:
                Label(
                    form,
                    text="Password",
                    bg="#333333",
                    fg="white"
                ).grid(row=6, column=0, sticky="w", pady=7)

                pwd_entry = Entry(
                    form,
                    width=26,
                    show="*"
                )
                pwd_entry.grid(row=6, column=1, pady=7)

            photo_path = [None]

            def choose_photo():
                from tkinter import filedialog
                path = filedialog.askopenfilename(
                    title="Select Employee Photo",
                    filetypes=[
                        ("Image Files", "*.png *.jpg *.jpeg"),
                        ("All Files", "*.*")
                    ]
                )

                if path:
                    photo_path[0] = path
                    photo_label.config(
                        text=path.split("/")[-1].split("\\")[-1]
                    )

            Button(
                form,
                text="Choose Photo",
                bg="#004cff",
                fg="white",
                command=choose_photo
            ).grid(row=7, column=0, pady=12)

            photo_label = Label(
                form,
                text="No photo selected",
                bg="#333333",
                fg="#aaaaaa",
                wraplength=180
            )
            photo_label.grid(row=7, column=1)

            # Fill existing information when editing.

            if edit:
                for key, value in zip(
                    ["name", "gender", "age", "mno", "city", "salary"],
                    old_data[1:]
                ):
                    entries[key].insert(0, value)

            # ---------------- SAVE ----------------

            def save_employee():

                try:
                    name = entries["name"].get().strip()
                    gender = entries["gender"].get().strip()
                    age = int(entries["age"].get())
                    mno = entries["mno"].get().strip()
                    city = entries["city"].get().strip()
                    salary = float(entries["salary"].get())

                    if not all([name, gender, mno, city]):
                        messagebox.showwarning(
                            "Missing Details",
                            "Please fill in all employee details.",
                            parent=win
                        )
                        return

                    if age <= 0 or not mno.isdigit() or salary < 0:
                        messagebox.showwarning(
                            "Invalid Details",
                            "Please enter valid age, mobile number and salary.",
                            parent=win
                        )
                        return

                    if edit:
                        import database
                        result = database.update_employee(
                            int(old_data[0]),
                            name,
                            gender,
                            age,
                            mno,
                            city,
                            salary,
                            photo_path[0]
                        )

                    else:

                        raw_pwd = pwd_entry.get()

                        if not raw_pwd:
                            messagebox.showwarning(
                                "Missing Password",
                                "Please enter an initial password.",
                                parent=win
                            )
                            return

                        hashed_pwd = password.encrypt(raw_pwd)
                        import database
                        result = database.add_employee(
                            name,
                            gender,
                            age,
                            mno,
                            city,
                            hashed_pwd,
                            salary,
                            photo_path[0]
                        )

                    if result == "success" or (
                        not edit and isinstance(result, int)
                    ):
                        messagebox.showinfo(
                            "Success",
                            "Employee details saved successfully.",
                            parent=win
                        )
                        win.destroy()
                        refresh_table()

                    elif result == "duplicate_mobile":
                        messagebox.showerror(
                            "Duplicate Mobile",
                            "This mobile number is already registered.",
                            parent=win
                        )

                    elif result == "not_found":
                        messagebox.showerror(
                            "Not Found",
                            "Employee record could not be found.",
                            parent=win
                        )

                except ValueError:
                    messagebox.showerror(
                        "Invalid Input",
                        "Please check the age, mobile number and salary.",
                        parent=win
                    )

                except Exception as e:
                    messagebox.showerror(
                        "Error",
                        str(e),
                        parent=win
                    )

            Button(
                win,
                text="Save Changes" if edit else "Add Employee",
                bg="#004cff",
                fg="white",
                font=("Arial", 11, "bold"),
                width=20,
                command=save_employee
            ).pack(pady=15)

        # ---------------- DELETE EMPLOYEE ----------------

        def delete_employee():

            selected = tree.selection()

            if not selected:
                messagebox.showwarning(
                    "Selection Required",
                    "Please select an employee first."
                )
                return

            emp_id = int(tree.item(selected[0], "values")[0])

            confirm = messagebox.askyesno(
                "Confirm Delete",
                f"Are you sure you want to delete Employee ID {emp_id}?"
            )

            if not confirm:
                return
            import database
            try:
                result = database.delete_employee(emp_id)

                if result == "success":
                    messagebox.showinfo(
                        "Success",
                        "Employee deleted successfully."
                    )
                    refresh_table()

                elif result == "not_found":
                    messagebox.showerror(
                        "Error",
                        "Employee not found."
                    )

            except Exception as e:
                messagebox.showerror(
                    "Database Error",
                    str(e)
                )

        # ---------------- BUTTONS ----------------

        button_frame = Frame(self.content, bg="#333333")
        button_frame.pack(fill="x", padx=15, pady=15)

        Button(
            button_frame,
            text="+ Add Employee",
            bg="#004cff",
            fg="white",
            width=16,
            command=lambda: employee_form(False)
        ).pack(side="left", padx=5)

        Button(
            button_frame,
            text="Edit Employee",
            bg="#004cff",
            fg="white",
            width=16,
            command=lambda: employee_form(True)
        ).pack(side="left", padx=5)

        Button(
            button_frame,
            text="Delete Employee",
            bg="#cc3333",
            fg="white",
            width=16,
            command=delete_employee
        ).pack(side="left", padx=5)

        Button(
            button_frame,
            text="Refresh",
            bg="#444444",
            fg="white",
            width=12,
            command=refresh_table
        ).pack(side="right", padx=5)

        refresh_table()

    def show_suppliers(self):
        import database

        self.clear_content()
        self.heading("Supplier Management")

        # ---------------- SUPPLIER TABLE ----------------

        table_frame = Frame(self.content, bg="#333333")
        table_frame.pack(fill=BOTH, expand=True, padx=20, pady=15)

        columns = (
            "ID", "Supplier", "Contact Person",
            "Phone", "Email", "City", "Status"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        widths = {
            "ID": 55,
            "Supplier": 140,
            "Contact Person": 130,
            "Phone": 110,
            "Email": 180,
            "City": 100,
            "Status": 90
        }

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=widths[col], anchor=CENTER)

        scrollbar = Scrollbar(
            table_frame,
            orient=VERTICAL,
            command=tree.yview
        )
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar.pack(side=RIGHT, fill=Y)

        # ---------------- LOAD SUPPLIERS ----------------

        def refresh_table():
            tree.delete(*tree.get_children())

            try:
                suppliers = database.get_all_suppliers_admin()

                for supplier in suppliers:
                    supplier_id, name, contact, phone, email, city, approved = supplier

                    status = "Approved" if approved else "Pending"

                    tree.insert(
                        "",
                        END,
                        values=(
                            supplier_id,
                            name,
                            contact,
                            phone,
                            email,
                            city,
                            status
                        )
                    )

            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"Could not load suppliers:\n{e}"
                )

        # ---------------- ACTION BUTTONS ----------------

        button_frame = Frame(self.content, bg="#333333")
        button_frame.pack(fill=X, padx=20, pady=10)

        def update_status(approved):
            selected = tree.selection()

            if not selected:
                messagebox.showwarning(
                    "Selection Required",
                    "Please select a supplier first."
                )
                return

            values = tree.item(selected[0], "values")
            supplier_id = int(values[0])
            supplier_name = values[1]

            action = "approve" if approved else "suspend"

            confirm = messagebox.askyesno(
                "Confirm Action",
                f"Are you sure you want to {action} {supplier_name}?"
            )

            if not confirm:
                return

            try:
                result = database.set_supplier_approval(
                    supplier_id,
                    approved
                )

                if result == "success":
                    messagebox.showinfo(
                        "Success",
                        f"Supplier {action}d successfully."
                    )
                    refresh_table()

                elif result == "not_found":
                    messagebox.showerror(
                        "Error",
                        "Supplier not found."
                    )

            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"Could not update supplier:\n{e}"
                )

        Button(
            button_frame,
            text="Approve Supplier",
            bg="#004cff",
            fg="white",
            activebackground="#6694ff",
            relief=FLAT,
            padx=15,
            pady=8,
            command=lambda: update_status(1)
        ).pack(side=LEFT, padx=5)

        Button(
            button_frame,
            text="Suspend Supplier",
            bg="#b3261e",
            fg="white",
            activebackground="#d9534f",
            relief=FLAT,
            padx=15,
            pady=8,
            command=lambda: update_status(0)
        ).pack(side=LEFT, padx=5)

        Button(
            button_frame,
            text="Refresh",
            bg="#444444",
            fg="white",
            activebackground="#555555",
            relief=FLAT,
            padx=15,
            pady=8,
            command=refresh_table
        ).pack(side=RIGHT, padx=5)

        refresh_table()

    def show_account(self):
        import database

        self.clear_content()
        self.heading("My Account")

        details = database.get_admin_details(self.admin_id)

        if not details:
            messagebox.showerror("Error", "Admin account not found.")
            return

        admin_id, username = details

        # Main form
        form = Frame(self.content, bg="#444444", padx=30, pady=25)
        form.pack(padx=30, pady=20, anchor="nw")

        Label(
            form,
            text="Account Information",
            font=("Arial", 16, "bold"),
            bg="#444444",
            fg="white"
        ).pack(anchor="w", pady=(0, 20))

        def add_field(label, value="", show=None, readonly=False):
            Label(
                form,
                text=label,
                bg="#444444",
                fg="white",
                font=("Arial", 11)
            ).pack(anchor="w", pady=(8, 3))

            entry = Entry(
                form,
                font=("Arial", 11),
                width=35,
                bg="#333333",
                fg="white",
                insertbackground="white",
                relief=FLAT,
                show=show
            )
            entry.pack(anchor="w", ipady=7)

            if value:
                entry.insert(0, value)

            if readonly:
                entry.config(state="readonly")

            return entry

        add_field("Admin ID:", str(admin_id), readonly=True)

        username_entry = add_field("Username:", username)

        current_pwd = add_field(
            "Current Password:",
            show="*"
        )

        new_pwd = add_field(
            "New Password (leave blank to keep current):",
            show="*"
        )

        confirm_pwd = add_field(
            "Confirm New Password:",
            show="*"
        )

        # ---------------- SAVE CHANGES ----------------

        def save_changes():
            new_username = username_entry.get().strip()
            current = current_pwd.get()
            new = new_pwd.get()
            confirm = confirm_pwd.get()

            if not new_username or not current:
                messagebox.showerror(
                    "Missing Fields",
                    "Username and current password are required."
                )
                return

            if new or confirm:
                if not new or not confirm:
                    messagebox.showerror(
                        "Missing Password",
                        "Enter and confirm the new password."
                    )
                    return

                if new != confirm:
                    messagebox.showerror(
                        "Password Error",
                        "New passwords do not match."
                    )
                    return

                if len(new) < 6:
                    messagebox.showerror(
                        "Weak Password",
                        "Password must contain at least 6 characters."
                    )
                    return

            try:
                result = database.update_admin_account(
                    self.admin_id,
                    new_username,
                    current,
                    new if new else None
                )

                if result == "success":
                    messagebox.showinfo(
                        "Success",
                        "Admin account updated successfully."
                    )

                    self.show_account()

                elif result == "wrong_password":
                    messagebox.showerror(
                        "Incorrect Password",
                        "Your current password is incorrect."
                    )

                elif result == "username_exists":
                    messagebox.showerror(
                        "Username Taken",
                        "This username is already in use."
                    )

                else:
                    messagebox.showerror(
                        "Error",
                        "Admin account could not be updated."
                    )

            except Exception as e:
                messagebox.showerror(
                    "Error",
                    f"Could not update account:\n{e}"
                )

        Button(
            form,
            text="Save Changes",
            bg="#004cff",
            fg="white",
            activebackground="#6694ff",
            relief=FLAT,
            font=("Arial", 11, "bold"),
            padx=20,
            pady=9,
            command=save_changes
        ).pack(anchor="w", pady=(25, 0))


database = Main()
database.dashboard()
database.mainloop()