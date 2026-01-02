import tkinter as tk
from tkinter import ttk, messagebox
import pymysql


def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Deeraj@10121997",
        database="vehicle_rental_db"
    )


def initialize_vehicles():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM vehicles")
    if cur.fetchone()[0] == 0:
        vehicles = [
            ("Maruti Swift", "Car", 1200),
            ("Hyundai i20", "Car", 1400),
            ("Honda City", "Car", 1500),
            ("Tata Altroz", "Car", 1300),
            ("Maruti Ertiga", "Car", 1800),
            ("Toyota Innova Crysta", "Car", 2500),
            ("Toyota Fortuner", "SUV", 3500),
            ("Mahindra Scorpio", "SUV", 3000),
            ("Mahindra Bolero", "SUV", 2200),
            ("Royal Enfield Classic 350", "Bike", 800),
            ("Yamaha R15", "Bike", 900),
            ("TVS Apache 160", "Bike", 700),
            ("KTM Duke 200", "Bike", 1000),
            ("Hero Splendor", "Bike", 500),
            ("Honda Activa 6G", "Scooter", 400),
            ("TVS Jupiter", "Scooter", 350),
            ("Suzuki Access", "Scooter", 350),
            ("Tata Ace", "Mini Truck", 1200),
            ("Ashok Leyland Dost", "Mini Truck", 1500),
            ("Tata 407", "Truck", 2000),
            ("Eicher Pro 3015", "Truck", 2600),
            ("Mahindra Jeeto", "Mini Truck", 900),
            ("Force Traveller", "Van", 2800)
        ]
        cur.executemany(
            "INSERT INTO vehicles (name,vtype,rent_per_day,available) VALUES (%s,%s,%s,TRUE)",
            vehicles
        )
    conn.commit()
    conn.close()


class VehicleRentalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vehicle Rental System")
        self.root.geometry("500x400")
        self.username = None
        self.role = None  # user / admin
        self.login_screen()

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    

    def login_screen(self):
        self.clear()
        tk.Label(self.root, text="Login", font=("Arial", 18, "bold")).pack(pady=20)

        frame = tk.Frame(self.root)
        frame.pack()

        tk.Label(frame, text="Username:", width=15, anchor="w").grid(row=0, column=0, pady=5)
        self.u = tk.Entry(frame, width=25)
        self.u.grid(row=0, column=1)

        tk.Label(frame, text="Password:", width=15, anchor="w").grid(row=1, column=0, pady=5)
        self.p = tk.Entry(frame, width=25, show="*")
        self.p.grid(row=1, column=1)

        tk.Button(self.root, text="Login", width=20, command=self.login).pack(pady=10)
        tk.Button(self.root, text="Register", width=20, command=self.register_screen).pack()

    def login(self):
        
        if self.u.get() == "Deeraj497" and self.p.get() == "Deeraj@10121997":
            self.role = "admin"
            self.admin_dashboard()
            return

        
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (self.u.get(), self.p.get())
        )
        if cur.fetchone():
            self.username = self.u.get()
            self.role = "user"
            self.user_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Credentials")
        conn.close()

   

    def register_screen(self):
        self.clear()
        self.root.geometry("500x450")

        tk.Label(self.root, text="User Registration", font=("Arial", 18, "bold")).pack(pady=20)

        frame = tk.Frame(self.root)
        frame.pack()

        labels = ["Username:", "Password:", "Full Name:", "Mobile:"]
        self.reg = []

        for i, lbl in enumerate(labels):
            tk.Label(frame, text=lbl, width=15, anchor="w").grid(row=i, column=0, pady=5)
            e = tk.Entry(frame, width=25, show="*" if lbl == "Password:" else "")
            e.grid(row=i, column=1)
            self.reg.append(e)

        tk.Button(self.root, text="Register", width=20, command=self.register).pack(pady=10)
        tk.Button(self.root, text="Back", width=20, command=self.login_screen).pack()

    def register(self):
        u, p, f, m = [e.get() for e in self.reg]
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO users VALUES (%s,%s,%s,%s)", (u, p, f, m))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Registered Successfully")
        self.login_screen()

    

    def admin_dashboard(self):
        self.clear()
        self.root.geometry("500x350")

        tk.Label(self.root, text="Admin Dashboard", font=("Arial", 16, "bold")).pack(pady=20)

        tk.Button(self.root, text="View Vehicles", width=25, command=self.view_vehicles).pack(pady=5)
        tk.Button(self.root, text="Add Vehicle", width=25, command=self.add_vehicle).pack(pady=5)
        tk.Button(self.root, text="Logout", width=25, command=self.login_screen).pack(pady=5)

    
    def add_vehicle(self):
        win = tk.Toplevel(self.root)
        win.title("Add Vehicle")
        win.geometry("400x300")

        labels = ["Vehicle Name:", "Vehicle Type:", "Rent Per Day:"]
        entries = []

        for i, lbl in enumerate(labels):
            tk.Label(win, text=lbl).grid(row=i, column=0, padx=10, pady=10)
            e = tk.Entry(win)
            e.grid(row=i, column=1)
            entries.append(e)

        def save():
            name, vtype, rent = [e.get() for e in entries]
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO vehicles (name,vtype,rent_per_day,available) VALUES (%s,%s,%s,TRUE)",
                (name, vtype, rent)
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Vehicle Added")
            win.destroy()

        tk.Button(win, text="Add Vehicle", command=save).grid(row=3, column=1, pady=20)

   

    def user_dashboard(self):
        self.clear()
        self.root.geometry("500x400")

        tk.Label(self.root, text=f"Welcome {self.username}", font=("Arial", 16)).pack(pady=20)

        tk.Button(self.root, text="View Vehicles", width=25, command=self.view_vehicles).pack(pady=5)
        tk.Button(self.root, text="Rent Vehicle", width=25, command=self.rent_vehicle).pack(pady=5)
        tk.Button(self.root, text="Rental History", width=25, command=self.history).pack(pady=5)
        tk.Button(self.root, text="Logout", width=25, command=self.login_screen).pack(pady=5)


    def view_vehicles(self):
        win = tk.Toplevel(self.root)
        win.title("All Vehicles")
        win.geometry("900x450")

        frame = tk.Frame(win)
        frame.pack(fill="both", expand=True)

        tree = ttk.Treeview(frame, columns=("ID","Name","Type","Rent","Status"), show="headings")
        for c in tree["columns"]:
            tree.heading(c, text=c)
            tree.column(c, anchor="center")

        tree.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM vehicles")
        for v in cur.fetchall():
            tree.insert("", "end", values=(v[0],v[1],v[2],v[3],"Available" if v[4] else "Rented"))
        conn.close()



    def rent_vehicle(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM rentals WHERE username=%s AND active=TRUE", (self.username,))
        if cur.fetchone():
            messagebox.showwarning("Not Allowed", "Return current vehicle first")
            conn.close()
            return
        conn.close()

        win = tk.Toplevel(self.root)
        win.title("Rent Vehicle")
        win.geometry("800x450")

        tree = ttk.Treeview(win, columns=("ID","Name","Rent"), show="headings")
        for col in tree["columns"]:
            tree.heading(col, text=col)
        tree.pack(fill="both", expand=True)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT vehicle_id,name,rent_per_day FROM vehicles WHERE available=TRUE")
        for v in cur.fetchall():
            tree.insert("", "end", values=v)
        conn.close()

        bottom = tk.Frame(win)
        bottom.pack(pady=10)

        tk.Label(bottom, text="Rental Days:").grid(row=0, column=0, padx=5)
        days_entry = tk.Entry(bottom, width=10)
        days_entry.grid(row=0, column=1)

        def confirm():
            item = tree.focus()
            if not item:
                return
            vid, _, rent = tree.item(item)["values"]
            days = int(days_entry.get())
            total = days * rent

            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO rentals(username,vehicle_id,days,total_amount,active) VALUES (%s,%s,%s,%s,TRUE)",
                (self.username, vid, days, total)
            )
            cur.execute("UPDATE vehicles SET available=FALSE WHERE vehicle_id=%s", (vid,))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Vehicle Rented Successfully")
            win.destroy()

        tk.Button(bottom, text="Confirm Rent", command=confirm).grid(row=0, column=2, padx=10)

    def history(self):
        win = tk.Toplevel(self.root)
        win.title("Rental History")
        win.geometry("850x400")

        tree = ttk.Treeview(win, columns=("ID","Vehicle","Days","Amount","Status"), show="headings")
        for col in tree["columns"]:
            tree.heading(col, text=col)
        tree.pack(fill="both", expand=True)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute("""
            SELECT r.rental_id,v.name,r.days,r.total_amount,
                   CASE WHEN r.active THEN 'Active' ELSE 'Completed' END,
                   r.vehicle_id
            FROM rentals r JOIN vehicles v ON r.vehicle_id=v.vehicle_id
            WHERE r.username=%s
        """,(self.username,))
        for r in cur.fetchall():
            tree.insert("", "end", values=r[:-1], tags=(r[-1],))
        conn.close()

        def return_vehicle():
            item = tree.focus()
            if not item:
                return
            if tree.item(item)["values"][4] != "Active":
                messagebox.showinfo("Info", "Already Returned")
                return
            rid = tree.item(item)["values"][0]
            vid = tree.item(item)["tags"][0]

            conn = get_connection()
            cur = conn.cursor()
            cur.execute("UPDATE rentals SET active=FALSE WHERE rental_id=%s", (rid,))
            cur.execute("UPDATE vehicles SET available=TRUE WHERE vehicle_id=%s", (vid,))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Vehicle Returned")
            win.destroy()

        tk.Button(win, text="Return Selected Vehicle", command=return_vehicle).pack(pady=10)

initialize_vehicles()
root = tk.Tk()
VehicleRentalApp(root)
root.mainloop()
