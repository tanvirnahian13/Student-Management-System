
import tkinter as tk
from tkinter import ttk, messagebox


class std:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record")

        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.root.geometry(f"{self.width}x{self.height}+0+0")

        # Temporary storage (No SQL)
        self.students = []

        title = tk.Label(
            self.root,
            text="Student Record Management System",
            bd=4,
            relief="raised",
            bg="light green",
            font=("Elephant", 40, "bold")
        )
        title.pack(side="top", fill="x")

        # Option Frame
        optFrame = tk.Frame(
            self.root, bd=5, relief="ridge",
            bg=self.clr(230, 150, 200)
        )
        optFrame.place(
            width=self.width/3,
            height=self.height-180,
            x=50, y=100
        )

        buttons = [
            ("Add_Student", self.addFrameFun),
            ("Search_Student", self.searchFrameFun),
            ("Update_Record", self.updFrameFun),
            ("Show_All", self.showAll),
            ("Remove_Student", self.delFrameFun)
        ]

        for i, (text, command) in enumerate(buttons):
            tk.Button(
                optFrame,
                command=command,
                text=text,
                bd=3,
                relief="raised",
                bg="light gray",
                width=20,
                font=("Arial", 20, "bold")
            ).grid(row=i, column=0, padx=30, pady=25)

        # Detail Frame
        self.detFrame = tk.Frame(
            self.root, bd=5, relief="ridge",
            bg=self.clr(150, 230, 120)
        )
        self.detFrame.place(
            width=self.width/2+50,
            height=self.height-180,
            x=self.width/3+100,
            y=100
        )

        lbl = tk.Label(
            self.detFrame,
            text="Record Details",
            font=("Arial", 30, "bold"),
            bg=self.clr(150, 230, 120)
        )
        lbl.pack(side="top", fill="x")

        self.tabFun()

    # Table Function
    def tabFun(self):
        tabFrame = tk.Frame(
            self.detFrame, bd=4,
            relief="sunken", bg="cyan"
        )
        tabFrame.place(
            width=self.width/2,
            height=self.height-280,
            x=23, y=70
        )

        x_scrol = tk.Scrollbar(tabFrame, orient="horizontal")
        x_scrol.pack(side="bottom", fill="x")

        y_scrol = tk.Scrollbar(tabFrame, orient="vertical")
        y_scrol.pack(side="right", fill="y")

        self.table = ttk.Treeview(
            tabFrame,
            xscrollcommand=x_scrol.set,
            yscrollcommand=y_scrol.set,
            columns=("roll", "name", "fname", "sub", "grade")
        )

        x_scrol.config(command=self.table.xview)
        y_scrol.config(command=self.table.yview)

        self.table.heading("roll", text="Roll_No")
        self.table.heading("name", text="Name")
        self.table.heading("fname", text="Father_Name")
        self.table.heading("sub", text="Subject")
        self.table.heading("grade", text="Grade")

        self.table["show"] = "headings"

        self.table.pack(fill="both", expand=1)

    # Refresh Table
    def refreshTable(self, data=None):
        self.table.delete(*self.table.get_children())

        if data is None:
            data = self.students

        for student in data:
            self.table.insert(
                "",
                tk.END,
                values=(
                    student["roll"],
                    student["name"],
                    student["fname"],
                    student["sub"],
                    student["grade"]
                )
            )

    # Close Previous Form
    def closeForm(self):
        if hasattr(self, "addFrame"):
            self.addFrame.destroy()

    # Add Student Frame
    def addFrameFun(self):
        self.closeForm()

        self.addFrame = tk.Frame(
            self.root, bd=5, relief="ridge",
            bg=self.clr(150, 180, 250)
        )
        self.addFrame.place(
            width=self.width/3,
            height=self.height-180,
            x=self.width/3+80,
            y=100
        )

        rnLbl = tk.Label(
            self.addFrame, text="Roll_No:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        rnLbl.grid(row=0, column=0, padx=20, pady=25)

        self.rollNo = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.rollNo.grid(row=0, column=1, padx=10, pady=25)

        nameLbl = tk.Label(
            self.addFrame, text="Name:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        nameLbl.grid(row=1, column=0, padx=20, pady=25)

        self.name = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.name.grid(row=1, column=1, padx=10, pady=25)

        fLbl = tk.Label(
            self.addFrame, text="F_Name:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        fLbl.grid(row=2, column=0, padx=20, pady=25)

        self.fname = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.fname.grid(row=2, column=1, padx=10, pady=25)

        subLbl = tk.Label(
            self.addFrame, text="Subject:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        subLbl.grid(row=3, column=0, padx=20, pady=25)

        self.sub = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.sub.grid(row=3, column=1, padx=10, pady=25)

        gLbl = tk.Label(
            self.addFrame, text="Grade:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        gLbl.grid(row=4, column=0, padx=20, pady=25)

        self.grade = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.grade.grid(row=4, column=1, padx=10, pady=25)

        okBtn = tk.Button(
            self.addFrame,
            command=self.addFun,
            text="Enter",
            bd=3,
            relief="raised",
            font=("Arial", 20, "bold"),
            width=20
        )
        okBtn.grid(
            row=5, column=0,
            padx=30, pady=25, columnspan=2
        )

    # Add Student Function
    def addFun(self):
        rn = self.rollNo.get().strip()
        name = self.name.get().strip()
        fname = self.fname.get().strip()
        sub = self.sub.get().strip()
        grade = self.grade.get().strip()

        if not all([rn, name, fname, sub, grade]):
            messagebox.showerror(
                "Error", "Please Fill All Input Fields!"
            )
            return

        try:
            rNo = int(rn)
        except ValueError:
            messagebox.showerror(
                "Error", "Roll Number Must Be Numeric!"
            )
            return

        # Check Duplicate Roll Number
        for student in self.students:
            if student["roll"] == rNo:
                messagebox.showerror(
                    "Error", "This Roll Number Already Exists!"
                )
                return

        student = {
            "roll": rNo,
            "name": name,
            "fname": fname,
            "sub": sub,
            "grade": grade
        }

        self.students.append(student)

        messagebox.showinfo(
            "Success",
            f"Student {name} with Roll_No.{rNo} is Registered!"
        )

        self.closeForm()
        self.refreshTable()

    # Search Student Frame
    def searchFrameFun(self):
        self.closeForm()

        self.addFrame = tk.Frame(
            self.root, bd=5, relief="ridge",
            bg=self.clr(150, 180, 250)
        )
        self.addFrame.place(
            width=self.width/3,
            height=self.height-350,
            x=self.width/3+80,
            y=100
        )

        optLbl = tk.Label(
            self.addFrame, text="Select:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        optLbl.grid(row=0, column=0, padx=20, pady=25)

        self.option = ttk.Combobox(
            self.addFrame,
            width=17,
            values=("Roll No", "Name", "Subject"),
            font=("Arial", 15, "bold")
        )
        self.option.set("Select Option")
        self.option.grid(row=0, column=1, padx=10, pady=30)

        valLbl = tk.Label(
            self.addFrame, text="Value:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        valLbl.grid(row=1, column=0, padx=20, pady=25)

        self.value = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.value.grid(row=1, column=1, padx=10, pady=25)

        okBtn = tk.Button(
            self.addFrame,
            command=self.searchFun,
            text="Enter",
            bd=3,
            relief="raised",
            font=("Arial", 20, "bold"),
            width=20
        )
        okBtn.grid(
            row=2, column=0,
            padx=30, pady=25, columnspan=2
        )

    # Search Student Function
    def searchFun(self):
        opt = self.option.get()
        val = self.value.get().strip()

        if not val or opt == "Select Option":
            messagebox.showerror(
                "Error", "Please Select an Option and Enter a Value!"
            )
            return

        if opt == "Roll No":
            try:
                val = int(val)
            except ValueError:
                messagebox.showerror(
                    "Error", "Roll Number Must Be Numeric!"
                )
                return

            data = [
                s for s in self.students
                if s["roll"] == val
            ]

        elif opt == "Name":
            data = [
                s for s in self.students
                if s["name"].lower() == val.lower()
            ]

        else:
            data = [
                s for s in self.students
                if s["sub"].lower() == val.lower()
            ]

        self.refreshTable(data)

        if data:
            self.closeForm()
        else:
            messagebox.showinfo(
                "Search", "No Student Record Found!"
            )

    # Update Student Frame
    def updFrameFun(self):
        self.closeForm()

        self.addFrame = tk.Frame(
            self.root, bd=5, relief="ridge",
            bg=self.clr(150, 180, 250)
        )
        self.addFrame.place(
            width=self.width/3,
            height=self.height-300,
            x=self.width/3+80,
            y=100
        )

        optLbl = tk.Label(
            self.addFrame, text="Select:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        optLbl.grid(row=0, column=0, padx=20, pady=25)

        self.option = ttk.Combobox(
            self.addFrame,
            width=17,
            values=("Name", "Subject", "Grade"),
            font=("Arial", 15, "bold")
        )
        self.option.set("Select Option")
        self.option.grid(row=0, column=1, padx=10, pady=30)

        valLbl = tk.Label(
            self.addFrame, text="New_Value:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        valLbl.grid(row=1, column=0, padx=20, pady=25)

        self.value = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.value.grid(row=1, column=1, padx=10, pady=25)

        rollLbl = tk.Label(
            self.addFrame, text="Roll_No:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        rollLbl.grid(row=2, column=0, padx=20, pady=25)

        self.roll = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.roll.grid(row=2, column=1, padx=10, pady=25)

        okBtn = tk.Button(
            self.addFrame,
            command=self.updFun,
            text="Enter",
            bd=3,
            relief="raised",
            font=("Arial", 20, "bold"),
            width=20
        )
        okBtn.grid(
            row=3, column=0,
            padx=30, pady=25, columnspan=2
        )

    # Update Student Function
    def updFun(self):
        opt = self.option.get()
        val = self.value.get().strip()
        rn = self.roll.get().strip()

        if not opt or opt == "Select Option" or not val or not rn:
            messagebox.showerror(
                "Error", "Please Fill All Input Fields!"
            )
            return

        try:
            rNo = int(rn)
        except ValueError:
            messagebox.showerror(
                "Error", "Roll Number Must Be Numeric!"
            )
            return

        student = next(
            (s for s in self.students if s["roll"] == rNo),
            None
        )

        if student is None:
            messagebox.showerror(
                "Error", "Student Record Not Found!"
            )
            return

        field = {
            "Name": "name",
            "Subject": "sub",
            "Grade": "grade"
        }

        student[field[opt]] = val

        messagebox.showinfo(
            "Success",
            f"Record is Updated for Student with Roll_No.{rNo}"
        )

        self.closeForm()
        self.refreshTable()

    # Show All Students
    def showAll(self):
        self.closeForm()
        self.refreshTable()

    # Delete Student Frame
    def delFrameFun(self):
        self.closeForm()

        self.addFrame = tk.Frame(
            self.root, bd=5, relief="ridge",
            bg=self.clr(150, 180, 250)
        )
        self.addFrame.place(
            width=self.width/3,
            height=self.height-400,
            x=self.width/3+80,
            y=100
        )

        rnLbl = tk.Label(
            self.addFrame, text="Roll_No:",
            bg=self.clr(150, 180, 250),
            font=("arial", 15, "bold")
        )
        rnLbl.grid(row=0, column=0, padx=20, pady=25)

        self.rollNo = tk.Entry(
            self.addFrame, width=18,
            font=("arial", 15, "bold"), bd=3
        )
        self.rollNo.grid(row=0, column=1, padx=10, pady=25)

        okBtn = tk.Button(
            self.addFrame,
            command=self.delFun,
            text="Enter",
            bd=3,
            relief="raised",
            font=("Arial", 20, "bold"),
            width=20
        )
        okBtn.grid(
            row=1, column=0,
            padx=30, pady=25, columnspan=2
        )

    # Delete Student Function
    def delFun(self):
        rn = self.rollNo.get().strip()

        if not rn:
            messagebox.showerror(
                "Error", "Please Enter Roll Number!"
            )
            return

        try:
            rNo = int(rn)
        except ValueError:
            messagebox.showerror(
                "Error", "Roll Number Must Be Numeric!"
            )
            return

        student = next(
            (s for s in self.students if s["roll"] == rNo),
            None
        )

        if student is None:
            messagebox.showerror(
                "Error", "Student Record Not Found!"
            )
            return

        self.students.remove(student)

        messagebox.showinfo(
            "Success",
            f"Student with Roll_No.{rNo} is Removed"
        )

        self.closeForm()
        self.refreshTable()

    # Color Function
    def clr(self, r, g, b):
        return f"#{r:02x}{g:02x}{b:02x}"


root = tk.Tk()
obj = std(root)
root.mainloop()
