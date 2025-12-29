import tkinter as tk
from tkinter import messagebox, Toplevel, ttk, filedialog 
from itertools import cycle
import os
import re
from PIL import Image, ImageTk
import mysql.connector
from mysql.connector import Error
from datetime import datetime 
from decimal import Decimal
from db_connector import get_connection
import matplotlib.pyplot as plt
import random

class GoEatsAuth:
    def __init__(self, root):
        self.root = root
        self.root.title("GoEats - Authentication")
        self.root.geometry(f"{root.winfo_screenwidth()}x{root.winfo_screenheight()}+0+0")
        self.root.configure(bg="#F8F9FA")
        self.connect_database()
        self.create_ui()
    
    def connect_database(self):
        try:
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="trisha16veer10*",  
                database="goeats_db"
            )
            self.cursor = self.db.cursor()
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    username VARCHAR(50) PRIMARY KEY,
                    password VARCHAR(100),
                    user_type VARCHAR(20)
                )
            """)
            self.db.commit()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error connecting to the database:\n{err}")

    def create_ui(self):
        self.left_frame = tk.Frame(self.root, bg="#FFA69E", width=self.root.winfo_screenwidth()//2, height=self.root.winfo_screenheight())
        self.left_frame.place(x=0, y=0, width=self.root.winfo_screenwidth()//2, height=self.root.winfo_screenheight())

        self.partition = tk.Frame(self.root, bg="#D64545", width=8, height=self.root.winfo_height())  
        self.partition.place(relx=0.5, rely=0, relheight=1, anchor="n")  
        
        self.right_frame = tk.Frame(self.root, bg="#FFA69E", width=self.root.winfo_screenwidth()//2, height=self.root.winfo_screenheight())
        self.right_frame.place(x=self.root.winfo_screenwidth()//2, y=0, width=self.root.winfo_screenwidth()//2, height=self.root.winfo_screenheight())
        
        title_label = tk.Label(self.root, text="🍔 GoEats 🍕", font=("Verdana", 40, "bold"), fg="#343A40", bg="#FFA69E")
        title_label.place(relx=0.5, rely=0.05, anchor=tk.CENTER)
        
        self.setup_slideshow()
        self.setup_auth_ui()
    
    def setup_slideshow(self):
        self.feature_images = ["menu.png", "mycart.png", "yourbill.png"]  
        self.feature_cycle = cycle(self.feature_images)
        
        self.image_label = tk.Label(self.left_frame, bg="#FFA69E")
        self.image_label.pack(expand=True, fill=tk.BOTH, padx=50, pady=50)
        
        self.photo_cache = None 
        self.update_slideshow()
    
    def update_slideshow(self):
        img_path = next(self.feature_cycle)
        if os.path.exists(img_path):
            img = Image.open(img_path)
            img = img.resize((self.root.winfo_screenwidth()//2 - 100, self.root.winfo_screenheight()//2), Image.LANCZOS)
            self.photo_cache = ImageTk.PhotoImage(img)
            self.image_label.config(image=self.photo_cache)
            
        self.root.after(3000, self.update_slideshow)  
    
    def setup_auth_ui(self):
        auth_container = tk.Frame(self.right_frame, bg="#FFA69E", padx=40, pady=40)
        auth_container.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        tk.Label(auth_container, text="Login as:", font=("Verdana", 20, "bold"), fg="#343A40", bg="#FFA69E").pack(pady=10)
        
        self.user_type = tk.StringVar(value="Customer")
        radio_frame = tk.Frame(auth_container, bg="#FFA69E")
        radio_frame.pack()
        
        tk.Radiobutton(radio_frame, text="Customer", variable=self.user_type, value="Customer", font=("Verdana", 16), fg="#343A40", bg="#FFA69E", selectcolor="#FF6F61", activebackground="#FF6F61").pack(side=tk.LEFT, padx=10)
        tk.Radiobutton(radio_frame, text="Admin", variable=self.user_type, value="Admin", font=("Verdana", 16), fg="#343A40", bg="#FFA69E", selectcolor="#FF6F61", activebackground="#FF6F61").pack(side=tk.LEFT, padx=10)
        
        self.create_input_field(auth_container, "Username:", "username_entry")
        self.create_input_field(auth_container, "Password:", "password_entry", show="*")
        
        signup_btn = tk.Button(auth_container, text="Sign Up", command=self.signup, font=("Verdana", 16, "bold"), bg="#66cc66", fg="white", padx=20, pady=10, relief=tk.FLAT, activebackground="#4CAF50")
        signup_btn.pack(pady=10)
        
        login_btn = tk.Button(auth_container, text="Log In", command=self.login, font=("Verdana", 16, "bold"), bg="#FF6F61", fg="white", padx=20, pady=10, relief=tk.FLAT, activebackground="#D64545")
        login_btn.pack(pady=10)

        admin_login_btn = tk.Button(auth_container, text="Login as an Admin", command=self.admin_login, font=("Verdana", 16, "bold"), bg="#D64545", fg="white", padx=20, pady=10, relief=tk.FLAT, activebackground="#A83232")
        admin_login_btn.pack(pady=10)  
    
    def create_input_field(self, parent, label_text, attr_name, show=None):
        tk.Label(parent, text=label_text, font=("Verdana", 16), fg="#343A40", bg="#FFFFFF").pack(pady=5)
        entry = tk.Entry(parent, font=("Verdana", 16), show=show, width=25, relief=tk.FLAT, bg="#E0E0E0", fg="#343A40", insertbackground="#343A40")
        entry.pack(pady=5)
        setattr(self, attr_name, entry)

    def validate_password(self, password):
        if (len(re.findall(r'[A-Za-z]', password)) >= 5 and
            re.search(r'\d', password) and
            re.search(r'[!@#$%^&*(),.?":{}|<>]', password)):
            return True
        return False

    def signup(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        user_type = self.user_type.get()

        if not username or not password:
            messagebox.showerror("Error", "Username and Password cannot be empty!")
            return
        
        if not self.validate_password(password):
            messagebox.showerror("Error", "Password must contain at least 5 alphabets, 1 number, and 1 special character!")
            return

        try:
            self.cursor.execute("SELECT username FROM users WHERE username=%s", (username,))
            if self.cursor.fetchone():
                messagebox.showerror("Error", "Username already exists!")
            else:
                self.cursor.execute("INSERT INTO users (username, password, user_type) VALUES (%s, %s, %s)", (username, password, user_type))
                self.db.commit()
                messagebox.showinfo("Success", f"You have successfully registered, {username}!")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
    
    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Username and Password cannot be empty!")
            return

        try:
            self.cursor.execute("SELECT password FROM users WHERE username=%s AND user_type='Customer'", (username,))
            result = self.cursor.fetchone()
            if result and result[0] == password:
                messagebox.showinfo("Login Successful", f"Welcome back, {username}! Redirecting to menu...")
                self.open_menu_page()
            else:
                messagebox.showerror("Login Failed", "Invalid credentials or not a customer!")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")
    
    def admin_login(self):
        self.user_type.set("Admin")  
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Username and Password cannot be empty!")
            return

        try:
            self.cursor.execute("SELECT password FROM users WHERE username=%s AND user_type='Admin'", (username,))
            result = self.cursor.fetchone()
            if result and result[0] == password:
                messagebox.showinfo("Admin Login Successful", f"Welcome Admin, {username}! Redirecting to ADMIN PAGE...")
                self.open_admin_page()
            else:
                messagebox.showerror("Login Failed", "Invalid admin credentials!")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def open_admin_page(self):
        self.root.withdraw() 
        admin_window = tk.Toplevel(self.root)  
        admin_window.title("GoEats - Admin Panel")
        admin_window.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}+0+0")
        admin_window.configure(bg="#F8F9FA")

        AdminPage(admin_window) 

    def open_menu_page(self):
        self.root.withdraw()  
        menu_window = tk.Toplevel(self.root)  
        menu_window.title("GoEats - Menu")
        menu_window.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}+0+0")
        menu_window.configure(bg="#F8F9FA")

        MenuPage(menu_window)  

class AdminPage:
    def __init__(self, root):
        self.root = root
        self.root.title("GoEats - Admin Panel")
        self.root.geometry(f"{root.winfo_screenwidth()}x{root.winfo_screenheight()}+0+0")
        self.root.configure(bg="#F8F9FA")
        self.menu_items = []
        self.create_ui()
    
    def create_ui(self):
        tk.Label(self.root, text="GoEats Admin Dashboard", font=("Verdana", 34, "bold"), fg="#343A40", bg="#F8F9FA").pack(pady=30)

        btn_frame = tk.Frame(self.root, bg="#F8F9FA")
        btn_frame.pack(pady=20)

        buttons = [
            ("🍔 Manage Menu", self.manage_menu, "#FF6F61"),
            ("📦 Manage Orders", self.manage_orders, "#FFA500"),
            ("🔑 Admin Settings", self.manage_admins, "#4682B4"),
            ("📊 View Sales Analytics", self.show_analytics_dashboard, "#32CD32")
        ]

        for text, command, color in buttons:
            tk.Button(btn_frame, text=text, command=command, font=("Verdana", 18, "bold"), bg=color, fg="white", padx=25, pady=15, width=25, relief="raised").pack(pady=12)

    def manage_menu(self):
        menu_window = tk.Toplevel(self.root)
        menu_window.title("Manage Menu - GoEats")
        menu_window.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}+0+0")
        menu_window.configure(bg="#FFF")

        tk.Label(menu_window, text="🍔 Manage Menu", font=("Verdana", 30, "bold"), bg="#FFF", fg="#343A40").pack(pady=20)

        input_frame = tk.Frame(menu_window, bg="#F8F9FA", padx=20, pady=10)
        input_frame.pack(pady=10, fill="x")

        fields = ["Name", "Category", "Price", "Description"]
        self.entries = {}

        for i, field in enumerate(fields):
            tk.Label(input_frame, text=field + ":", font=("Verdana", 14), bg="#F8F9FA").grid(row=i, column=0, sticky="w", padx=10, pady=5)
            entry = tk.Entry(input_frame, font=("Verdana", 14), width=30)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.entries[field] = entry

        self.image_path = tk.StringVar()
        tk.Label(input_frame, text="Image:", font=("Verdana", 14), bg="#F8F9FA").grid(row=4, column=0, sticky="w", padx=10, pady=5)
        tk.Entry(input_frame, textvariable=self.image_path, font=("Verdana", 14), width=25, state="disabled").grid(row=4, column=1, padx=10, pady=5)
        tk.Button(input_frame, text="📸 Upload", font=("Verdana", 12), command=self.upload_image).grid(row=4, column=2, padx=10)

        self.availability = tk.BooleanVar(value=True)
        tk.Checkbutton(input_frame, text="Available", font=("Verdana", 14), variable=self.availability, bg="#F8F9FA").grid(row=5, column=1, pady=10)

        button_frame = tk.Frame(menu_window, bg="#FFF")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="➕ Add Item", font=("Verdana", 14), bg="#32CD32", fg="white", command=self.add_item).pack(side="left", padx=10)
        tk.Button(button_frame, text="✏️ Edit Item", font=("Verdana", 14), bg="#FFA500", fg="white", command=self.edit_item).pack(side="left", padx=10)
        tk.Button(button_frame, text="❌ Delete Item", font=("Verdana", 14), bg="#FF4136", fg="white", command=self.delete_item).pack(side="left", padx=10)

        self.tree = ttk.Treeview(menu_window, columns=("Name", "Category", "Price", "Description"), show="headings", height=10)
        self.tree.pack(pady=20, fill="both", expand=True)

        for col in ["Name", "Category", "Price", "Description"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=200)

        self.load_menu()

    def upload_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
        if file_path:
            self.image_path.set(os.path.basename(file_path))

    def add_item(self):
        name = self.entries["Name"].get()
        category = self.entries["Category"].get()
        price = self.entries["Price"].get()
        description = self.entries["Description"].get()
        image = self.image_path.get()

        if not name or not category or not price or not description:
            messagebox.showerror("Error", "All fields are required.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO menu_items (name, category, price, description, image)
                VALUES (%s, %s, %s, %s, %s)
            """, (name, category, price, description, image))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", f"Item '{name}' added successfully!")
            self.load_menu()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    def edit_item(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select an item to edit.")
            return

        item_values = self.tree.item(selected_item, "values")
        new_name = self.entries["Name"].get()
        new_category = self.entries["Category"].get()
        new_price = self.entries["Price"].get()
        new_description = self.entries["Description"].get()
        new_image = self.image_path.get()

        if not new_name or not new_category or not new_price or not new_description:
            messagebox.showerror("Error", "All fields are required.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE menu_items
                SET name = %s, category = %s, price = %s, description = %s, image = %s
                WHERE name = %s
            """, (new_name, new_category, new_price, new_description, new_image, item_values[0]))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", f"Item '{new_name}' updated successfully!")
            self.load_menu()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    def delete_item(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select an item to delete.")
            return

        item_values = self.tree.item(selected_item, "values")
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM menu_items WHERE name = %s", (item_values[0],))
            conn.commit()
            conn.close()
            self.tree.delete(selected_item)
            messagebox.showinfo("Success", f"Item '{item_values[0]}' deleted successfully!")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    def load_menu(self):
        self.menu_items = []
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT name, category, price, description FROM menu_items")
            rows = cursor.fetchall()
            conn.close()

            for row in rows:
                self.menu_items.append(row)
            
            for item in self.tree.get_children():
                self.tree.delete(item)

            for item in self.menu_items:
                self.tree.insert("", "end", values=item)

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    def manage_orders(self):
        order_window = tk.Toplevel(self.root)
        order_window.title("Manage Orders - GoEats")
        order_window.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}+0+0")
        order_window.configure(bg="#FFF")

        tk.Label(order_window, text="📦 Manage Orders", font=("Verdana", 30, "bold"), bg="#FFF", fg="#343A40").pack(pady=20)

        filter_frame = tk.Frame(order_window, bg="#F8F9FA")
        filter_frame.pack(fill='x', padx=20, pady=10)

        tk.Label(filter_frame, text="Filter by Status:", font=("Verdana", 14), bg="#F8F9FA").pack(side='left', padx=10)
        self.status_filter = ttk.Combobox(filter_frame, values=["All", "Pending", "Preparing", "Ready", "Completed"], state="readonly")
        self.status_filter.set("All")
        self.status_filter.pack(side='left', padx=10)

        tk.Label(filter_frame, text="Sort by Date:", font=("Verdana", 14), bg="#F8F9FA").pack(side='left', padx=10)
        self.date_filter = tk.Entry(filter_frame, font=("Verdana", 14), width=15)
        self.date_filter.pack(side='left', padx=10)

        tk.Button(filter_frame, text="Apply Filters", font=("Verdana", 12), bg="#32CD32", fg="white", command=self.load_orders).pack(side='left', padx=10)

        columns = ("Order ID", "Customer", "Items", "Total Price", "Status")
        self.tree = ttk.Treeview(order_window, columns=columns, show="headings", height=15)
        self.tree.pack(pady=20, fill="both", expand=True)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=200)

        button_frame = tk.Frame(order_window, bg="#FFF")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Update Status", font=("Verdana", 14), bg="#FFA500", fg="white", command=self.update_order_status).pack(side="left", padx=10)
        tk.Button(button_frame, text="Cancel Order", font=("Verdana", 14), bg="#FF4136", fg="white", command=self.cancel_order).pack(side="left", padx=10)

        self.load_sample_orders()
        self.load_orders()

    def load_sample_orders(self):
        self.orders = [
            (random.randint(1000, 9999), "Alice", "Pizza, Coke", "₹450", "Pending"),
            (random.randint(1000, 9999), "Bob", "Burger, Fries", "₹350", "Preparing"),
            (random.randint(1000, 9999), "Charlie", "Pasta, Juice", "₹400", "Ready"),
        ]

    def load_orders(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        status_filter = self.status_filter.get()
        for order in self.orders:
            if status_filter == "All" or order[4] == status_filter:
                self.tree.insert("", "end", values=order)

    def update_order_status(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select an order to update.")
            return

        status_options = ["Pending", "Preparing", "Ready", "Completed"]
        new_status = tk.StringVar()
        new_status.set("Pending")

        def confirm_update():
            item_index = self.tree.index(selected_item)
            self.orders[item_index] = (*self.orders[item_index][:4], new_status.get())
            self.tree.item(selected_item, values=self.orders[item_index])
            messagebox.showinfo("Success", "Order status updated!")
            update_window.destroy()

        update_window = tk.Toplevel(self.root)
        update_window.title("Update Order Status")
        update_window.geometry("300x200")
        tk.Label(update_window, text="New Status:", font=("Verdana", 14)).pack(pady=20)
        ttk.Combobox(update_window, textvariable=new_status, values=status_options, state="readonly").pack(pady=10)
        tk.Button(update_window, text="Update", font=("Verdana", 12), command=confirm_update).pack(pady=20)

    def cancel_order(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Please select an order to cancel.")
            return
        item_index = self.tree.index(selected_item)
        del self.orders[item_index]
        self.tree.delete(selected_item)
        messagebox.showinfo("Cancelled", "Order has been cancelled.")
    
    def manage_admins(self):
        messagebox.showinfo("Admin Settings", "Manage admin users and modify credentials.")
    
    def show_analytics_dashboard(self):
        analytics_window = tk.Toplevel(self.root)
        analytics_window.title("Sales Analytics Dashboard")
        analytics_window.geometry(f"{self.root.winfo_screenwidth()}x{self.root.winfo_screenheight()}+0+0")
        analytics_window.configure(bg="#F8F9FA")

        tk.Label(analytics_window, text="📈 Sales Analytics Dashboard", font=("Verdana", 28, "bold"), fg="#343A40", bg="#F8F9FA").pack(pady=20)

        self.create_analytics_inputs(analytics_window)

    def create_analytics_inputs(self, parent):
        input_frame = tk.Frame(parent, bg="#F8F9FA")
        input_frame.pack(pady=20)

        tk.Label(input_frame, text="📅 Enter Monthly Sales Data", font=("Verdana", 18, "bold"), bg="#F8F9FA").grid(row=0, columnspan=4, pady=10)

        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        labels = ["Total Revenue", "Number of Customers", "Total Orders"]
        self.entries = {month: {label: tk.Entry(input_frame, font=("Verdana", 12), width=10) for label in labels} for month in months}

        # Table Headers
        tk.Label(input_frame, text="Month", font=("Verdana", 14, "bold"), bg="#F8F9FA").grid(row=1, column=0, padx=10, pady=5)
        for j, label in enumerate(labels):
            tk.Label(input_frame, text=label, font=("Verdana", 14, "bold"), bg="#F8F9FA").grid(row=1, column=j+1, padx=10, pady=5)

        # Input Fields
        for i, month in enumerate(months):
            tk.Label(input_frame, text=month, font=("Verdana", 12), bg="#F8F9FA").grid(row=i+2, column=0, padx=10, pady=5)
            for j, label in enumerate(labels):
                self.entries[month][label].grid(row=i+2, column=j+1, padx=10, pady=5)

        submit_btn = tk.Button(input_frame, text="📊 Generate Report", command=self.display_analytics, font=("Verdana", 16, "bold"), bg="#32CD32", fg="white", padx=15, pady=10)
        submit_btn.grid(row=15, columnspan=4, pady=25)

    def display_analytics(self):
        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        revenue, customers, orders = [], [], []

        try:
            for month in months:
                rev = float(self.entries[month]["Total Revenue"].get() or 0)
                cust = float(self.entries[month]["Number of Customers"].get() or 0)
                ords = float(self.entries[month]["Total Orders"].get() or 0)
                revenue.append(rev)
                customers.append(cust)
                orders.append(ords)
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric values for Total revenue, Number of customers, and Total orders.")
            return

        total_revenue = sum(revenue)
        total_customers = sum(customers)
        total_orders = sum(orders)

        categories = ["Total Revenue", "Number of Customers", "Total Orders"]
        values = [total_revenue, total_customers, total_orders]
        colors = ['green', 'blue', 'red']

        fig, axs = plt.subplots(1, 2, figsize=(14, 6))

        # Multi-line Bar Chart
        ax1 = axs[0]
        ax1.bar(months, revenue, color='green', label="Revenue ($)", alpha=0.6)
        ax1.bar(months, customers, color='blue', label="Customers", alpha=0.6)
        ax1.bar(months, orders, color='red', label="Orders", alpha=0.6)

        ax1.set_ylabel("Amount ($) / Count")
        ax1.set_title("Monthly Sales Performance")
        ax1.legend()

        # Doughnut Pie Chart
        wedges, texts, autotexts = axs[1].pie(values, labels=categories, autopct='%1.1f%%', colors=colors, startangle=140, wedgeprops=dict(width=0.3))
        axs[1].set_title(" Sales Distribution")

        plt.show()                

class MenuPage:
    def __init__(self, root):
        self.root = root
        print("Menu Page Initialized")  
        self.root.title("GoEats Menu")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg="#f4f4f4")
        self.cart_items = []
        self.discount = 0
        self.allergy_text = ""

        cart_btn = tk.Button(self.root, text="Go to Cart", font=("Verdana", 12, "bold"),
                             bg="#4CAF50", fg="white", command=self.open_cart_page)
        cart_btn.pack(pady=10)

        # Categories Panel
        left_frame = tk.Frame(self.root, width=180, bg="#ffcccb")
        left_frame.pack(side="left", fill="y")
        tk.Label(left_frame, text="What's on your mind", bg="#ff6f61", fg="white", font=("Verdana", 12, "bold")).pack(pady=10)

        categories = ["Hot Beverages", "Cold Beverages", "Snacks", "Healthy Picks", "Sandwiches", "Pizza", "Desserts"]
        for cat in categories:
            btn = tk.Button(left_frame, text=cat, font=("Verdana", 10), bg="#ff9980",
                            activebackground="#ff5733", command=lambda c=cat: self.display_category(c))
            btn.pack(pady=5, padx=5, fill="x")

        # Sorting & Filtering Panel
        top_frame = tk.Frame(self.root, height=50, bg="#ffe5b4")
        top_frame.pack(fill="x")

        tk.Label(top_frame, text="Sort By:", bg="#ffcc99", font=("Verdana", 10)).pack(side="left", padx=10)
        self.sort_menu = ttk.Combobox(top_frame, values=["Price (Low to High)", "Price (High to Low)"], state="readonly")
        self.sort_menu.pack(side="left")
        self.sort_menu.bind("<<ComboboxSelected>>", lambda e: self.sort_menu_items())

        tk.Label(top_frame, text="Filter:", bg="#ffcc99", font=("Verdana", 10)).pack(side="left", padx=10)
        self.filter_menu = ttk.Combobox(top_frame, values=["Gluten Free", "Lactose Free", "Sugar Free"], state="readonly")
        self.filter_menu.pack(side="left")
        self.filter_menu.bind("<<ComboboxSelected>>", lambda e: self.filter_menu_items())

        # Menu Display
        self.menu_frame = tk.Frame(self.root, bg="#ffffff")
        self.menu_frame.pack(expand=True, fill="both")

        self.canvas = tk.Canvas(self.menu_frame, bg="#ffffff")
        self.scrollbar = ttk.Scrollbar(self.menu_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#ffffff")
        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Cart Section
        self.cart_frame = tk.Frame(self.root, height=50, bg="#ffb3b3")
        self.cart_frame.pack(fill="x")
        tk.Button(self.cart_frame, text="View Cart", font=("Verdana", 16, "bold"),
                  bg="#ff6666", fg="white", command=self.view_cart).pack()

        # Load Menu Items from Database
        self.menu_items = self.load_menu_from_db()
        self.display_category("All")

    def load_menu_from_db(self):
        try:
            connection = get_connection()
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT name, description AS `desc`, price, category, image FROM menu_items")
            items = cursor.fetchall()
            cursor.close()
            connection.close()
            return items
        except Exception as e:
            print(f"Database connection failed: {e}")
            return [
                {"name": "Croissants", "desc": "Buttery and flaky croissants perfect for a light snack.", "price": 150, "category": "Snacks", "image": "croissants.png"},
                {"name": "Garlic Bread", "desc": "Golden and crispy bread stuffed with rich garlicky, cheesy filling.", "price": 190, "category": "Snacks", "image": "garlic_bread.png"},
                {"name": "Tandoori Momos", "desc": "Juicy momos tossed in a smoky, spicy tandoori sauce.", "price": 250, "category": "Snacks", "image": "tandoori_momos.png"},
                {"name": "Jalapeno Cheese Popper", "desc": "Crispy popper stuffed with spicy jalapeno and melted cheese.", "price": 200, "category": "Snacks", "image": "jalapeno_cheese_popper.png"},
                {"name": "Loaded Nachos", "desc": "Crispy nacho chips loaded with beans, guac and salsa. Gluten Free", "price": 200, "category": "Healthy Picks", "image": "loaded_nachos.png"},
                {"name": "Avocado Toast", "desc": "Gluten Free Sourdough bread topped with rich and creamy guacamole.", "price": 250, "category": "Healthy Picks", "image": "avocado_toast.png"},
                {"name": "Sourdough Sandwich", "desc": "Exotic veggies and pesto sauce stuffed between Gluten free sourdough bread.", "price": 300, "category": "Sandwiches", "image": "sourdough_sandwich.png"},
                {"name": "Paneer Sandwich", "desc": "Tandoori paneer, veggies and mint sauce stuffed between Bread.", "price": 300, "category": "Sandwiches", "image": "paneer_sandwich.png"},
                {"name": "Margherita Pizza", "desc": "Gluten Free Fresh sourdough base topped with Pomodoro sauce, Mozzarella cheese and basil", "price": 400, "category": "Pizza", "image": "margherita_pizza.png"},
                {"name": "Pesto Pizza", "desc": "Fresh base topped with Basil Pesto sauce, Mozzarella cheese and cherry tomato", "price": 400, "category": "Pizza", "image": "pesto_pizza.png"},
                {"name": "Americano", "desc": "Sugar free and Lactose Free Strong and smooth classic espresso diluted with hot water.", "price": 180, "category": "Hot Beverages", "image": "americano.png"},
                {"name": "Cappuccino", "desc": "A creamy espresso-based coffee topped with steamed milk and milk foam.", "price": 220, "category": "Hot Beverages", "image": "cappuccino.png"},
                {"name": "Iced Americano", "desc": "Sugar free and Lactose Free Strong and smooth classic espresso diluted with cold water.", "price": 200, "category": "Cold Beverages", "image": "iced_americano.png"},
                {"name": "Vietnamese Iced Coffee", "desc": "Strong brewed coffee meets condensed milk over Ice cubes.", "price": 250, "category": "Cold Beverages", "image": "vietnamese_iced_coffee.png"},
                {"name": "Cold Coffee", "desc": "A chilled coffee made with Espresso, Milk, and vanilla cream.", "price": 290, "category": "Cold Beverages", "image": "cold_coffee.png"},
                {"name": "Tiramisu", "desc": "Sugar free coffee dessert made with lady fingers dipped in coffee and layers of cream.", "price": 250, "category": "Desserts", "image": "tiramisu.png"},
                {"name": "Nutella Cheesecake Slice", "desc": "New York cheesecake slice topped with Nutella and hazelnut.", "price": 300, "category": "Desserts", "image": "nutella_cheesecake_slice.png"}
            ]
        
    
    def display_category(self, category):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        window_width = self.root.winfo_width()  
        scrollbar_width = 20  
        margin = 500  
        frame_width = window_width - scrollbar_width - margin  

        for item in self.menu_items:
            if item["category"] == category or category == "All":
                frame = tk.Frame(self.scrollable_frame, bg="#f4f4f4", bd=2, relief="ridge", width=frame_width)
                frame.pack(padx=10, pady=10, side="top", fill="x", expand=True)  

                img = Image.open(item["image"]).resize((100, 100))  
                img = ImageTk.PhotoImage(img)
                label = tk.Label(frame, image=img, bg="#f4f4f4")
                label.image = img
                label.pack(side="left", padx=9, pady=9)

                info_frame = tk.Frame(frame, bg="#f4f4f4", width=int(frame_width * 0.55))  
                info_frame.pack(side="left", fill="both", expand=True, padx=5)

                tk.Label(info_frame, text=item["name"], font=("Verdana", 12, "bold"), bg="#f4f4f4").pack(anchor="w")
                tk.Label(info_frame, text=item["desc"], font=("Verdana", 11), bg="#f4f4f4", wraplength=int(frame_width * 0.48), justify="left").pack(anchor="w")  # 11 used to increase or decrease the size of the box width
                tk.Label(info_frame, text=f"₹{item['price']}", font=("Verdana", 12, "bold"), fg="#ff4500", bg="#f4f4f4").pack(anchor="w")

                quantity_var = tk.IntVar(value=1)

                
                quantity_frame = tk.Frame(frame, bg="#f4f4f4")
                quantity_frame.pack(side="right", padx=8, pady=5)

                tk.Button(quantity_frame, text="-", font=("Verdana", 10), width=2, command=lambda v=quantity_var: self.update_quantity(v, -1)).pack(side="left")
                tk.Label(quantity_frame, textvariable=quantity_var, width=2, bg="#f4f4f4", font=("Verdana", 12)).pack(side="left")
                tk.Button(quantity_frame, text="+", font=("Verdana", 10), width=2, command=lambda v=quantity_var: self.update_quantity(v, 1)).pack(side="left")

                add_btn = tk.Button(frame, text="ADD TO CART", bg="#ff6666", fg="white", activebackground="#ff3333", font=("Verdana", 12, "bold"), padx=10, pady=5, command=lambda item=item, qv=quantity_var: self.add_to_cart(item, qv.get()))
                add_btn.pack(side="right", padx=8, pady=8)


    
    def update_menu(self):
        for item in self.food_items:
            frame = tk.Frame(self.menu_frame)
            frame.pack(pady=5)
            
            label = tk.Label(frame, text=f"{item['name']} - ${item['price']:.2f}")
            label.pack(side=tk.LEFT)
            
            quantity_var = tk.IntVar(value=1)
            
            minus_button = tk.Button(frame, text="-", command=lambda v=quantity_var: self.update_quantity(v, -1))
            minus_button.pack(side=tk.LEFT)
            
            quantity_label = tk.Label(frame, textvariable=quantity_var, width=3)
            quantity_label.pack(side=tk.LEFT)
            
            plus_button = tk.Button(frame, text="+", command=lambda v=quantity_var: self.update_quantity(v, 1))
            plus_button.pack(side=tk.LEFT)
            
            add_button = tk.Button(frame, text="Add to Cart", command=lambda i=item, v=quantity_var: self.add_to_cart(i, v))
            add_button.pack(side=tk.LEFT)
    
    def update_quantity(self, var, change):
        current = var.get()
        new_value = max(1, current + change)
        var.set(new_value)

    def sort_menu_items(self):
        sort_option = self.sort_menu.get()
        if sort_option == "Price (Low to High)":
            self.menu_items = sorted(self.menu_items, key=lambda x: x["price"])
        elif sort_option == "Price (High to Low)":
            self.menu_items = sorted(self.menu_items, key=lambda x: x["price"], reverse=True)
        self.display_category("All")
    
    def filter_menu_items(self):
        filter_option = self.filter_menu.get().lower()
        filtered_items = [item for item in self.menu_items if filter_option in item["desc"].lower()]
        self.display_filtered_items(filtered_items)
    
    def display_filtered_items(self, filtered_items):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        for item in filtered_items:
            self.display_category(item["category"])
       
    
    def add_to_cart(self, item, quantity):
        for cart_item in self.cart_items:
            if cart_item['name'] == item['name']:
                cart_item['quantity'] += quantity
                break
        else:
            self.cart_items.append({
                'name': item['name'],
                'price': item['price'],
                'quantity': quantity
            })
        print(f"Added to cart: {item['name']} x{quantity}")  
        messagebox.showinfo("Cart", f"{item['name']} added to cart!")  

    def view_cart(self): 
        if not self.cart_items:
            messagebox.showinfo("Cart", "Your cart is empty!")
            return

        cart_window = tk.Toplevel(self.root)
        cart_window.title("Cart")
        cart_window.attributes('-fullscreen', True)
        cart_window.configure(bg="#f4f4f4")

        total_price = 0  

        
        main_frame = tk.Frame(cart_window, bg="#ffffff")
        main_frame.place(x=0, y=0, relwidth=1, relheight=1)

        # Title
        tk.Label(main_frame, text="My Cart", font=("Verdana", 24, "bold"), bg="#ffffff").pack(pady=20)

        # Cart Items Frame
        items_frame = tk.Frame(main_frame, bg="#ffffff")
        items_frame.pack(pady=20)

        # Display each item in the cart
        for cart_entry in self.cart_items:
            item_name = cart_entry["name"]
            item_price = cart_entry["price"]
            item_quantity = cart_entry["quantity"]
            item_total = item_price * item_quantity  
            total_price += item_total  

            # Item details label
            tk.Label(items_frame, text=f"{item_name} x {item_quantity} - ₹{item_total}", font=("Verdana", 16), bg="#ffffff").pack(pady=5)

        # Separator
        tk.Label(main_frame, text="-" * 50, font=("Verdana", 16), bg="#ffffff").pack(pady=10)

        # Display total amount
        total_label = tk.Label(main_frame, text=f"Total Amount: ₹{total_price}", font=("Verdana", 18, "bold"), fg="#ff4500", bg="#ffffff")
        total_label.pack(pady=20)

        # Buttons Frame
        button_frame = tk.Frame(main_frame, bg="#ffffff")
        button_frame.pack(side="bottom", pady=20, fill="x")

        # Back to Menu Button
        tk.Button(button_frame, text="Back to Menu", font=("Verdana", 16, "bold"), bg="#ff6666", fg="white", padx=20, pady=10, command=lambda: cart_window.destroy()).pack(pady=10)
        

    def open_cart_page(self):
        self.root.withdraw()  # we use it to Hide the main menu
        cart_window = tk.Toplevel(self.root)
        CartPage(cart_window, self.cart_items, self.root)  

        
class CartPage:
    def __init__(self, root, cart_items, menu_page):
        self.root = root
        self.root.title("My Cart")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg="#f4f4f4")

        self.cart_items = cart_items
        self.menu_page = menu_page
        self.total_price = sum(item['price'] * item['quantity'] for item in self.cart_items)
        self.frame_width = 1300

        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="trisha16veer10*",
            database="goeats_db"
        )
        self.cursor = self.conn.cursor()

        self.main_canvas = tk.Canvas(self.root, bg="#f4f4f4", width=self.frame_width)
        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.main_canvas.yview)
        self.scrollable_frame = tk.Frame(self.main_canvas, bg="#f4f4f4", width=self.frame_width)

        self.scrollable_frame.bind("<Configure>", lambda e: self.main_canvas.configure(scrollregion=self.main_canvas.bbox("all")))
        self.window = self.main_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=self.frame_width)

        self.main_canvas.configure(yscrollcommand=self.scrollbar.set)
        self.main_canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Title
        tk.Label(self.scrollable_frame, text="My Cart", font=("Verdana", 20, "bold"), bg="#f4f4f4", width=self.frame_width).pack(pady=20)
     
        # Cart Items Section
        cart_container = tk.Frame(self.scrollable_frame, bg="#ffffff", bd=2, relief="ridge", width=self.frame_width, height=400)
        cart_container.pack(pady=10, padx=20, fill="both")

        self.cart_canvas = tk.Canvas(cart_container, bg="#ffffff", width=self.frame_width)
        self.cart_scrollbar = tk.Scrollbar(cart_container, orient="vertical", command=self.cart_canvas.yview)
        self.cart_frame = tk.Frame(self.cart_canvas, bg="#ffffff", width=self.frame_width)

        self.cart_frame.bind("<Configure>", lambda e: self.cart_canvas.configure(scrollregion=self.cart_canvas.bbox("all")))
        self.cart_canvas.create_window((0, 0), window=self.cart_frame, anchor="nw", width=self.frame_width)

        self.cart_canvas.configure(yscrollcommand=self.cart_scrollbar.set)
        self.cart_canvas.pack(side="left", fill="both", expand=True)
        self.cart_scrollbar.pack(side="right", fill="y")

        self.display_cart_items()

        # Total Price
        self.total_label = tk.Label(self.scrollable_frame, text=f"Total Amount: ₹{self.total_price}", font=("Verdana", 14, "bold"), fg="#ff4500", bg="#f4f4f4", width=self.frame_width)
        self.total_label.pack(pady=10)

        # Allergy Section
        tk.Label(self.scrollable_frame, text="Any Allergies?", font=("Verdana", 14, "bold"), bg="#f4f4f4", width=2000).pack()
        self.allergy_entry = tk.Entry(self.scrollable_frame, font=("Verdana", 12), width=40)
        self.allergy_entry.pack(pady=5)
        self.allergy_submit_btn = tk.Button(self.scrollable_frame, text="Submit Allergy Info", font=("Verdana", 12), bg="#ffcc00", command=self.display_allergy)
        self.allergy_submit_btn.pack(pady=5)
        self.allergy_label = tk.Label(self.scrollable_frame, text="", font=("Verdana", 12), bg="#f4f4f4", width=2000)
        self.allergy_label.pack()

        # Coupon Section
        tk.Label(self.scrollable_frame, text="Apply Coupon Code:", font=("Verdana", 14, "bold"), bg="#f4f4f4", width=2000).pack()
        self.coupon_entry = tk.Entry(self.scrollable_frame, font=("Verdana", 12), width=20)
        self.coupon_entry.pack()
        tk.Button(self.scrollable_frame, text="Apply", font=("Verdana", 12), bg="#66cc66", command=self.apply_coupon).pack(pady=5)

        # Available Coupons
        tk.Label(self.scrollable_frame, text="Available Coupons:", font=("Verdana", 12, "bold"), bg="#f4f4f4", width=2000).pack()
        self.coupons = {"SAVE50": 50, "SAVE100": 100, "SAVE200": 200}
        for code, amount in self.coupons.items():
            tk.Button(self.scrollable_frame, text=f"{code} - ₹{amount} Off", font=("Verdana", 12), bg="#ff9966", command=lambda c=code: self.apply_predefined_coupon(c)).pack(pady=2)

        # Pre-Order Selection
        tk.Label(self.scrollable_frame, text="Schedule Pre-Order Time:", font=("Verdana", 14, "bold"), bg="#f4f4f4").pack()
        self.preorder_time = tk.StringVar()
        self.preorder_time.set("Select Time")
        time_options = ["None"] + [f"{hour}:00" for hour in range(9, 22)]
        self.time_dropdown = tk.OptionMenu(self.scrollable_frame, self.preorder_time, *time_options)
        self.time_dropdown.pack(pady=5)

        # Order Type Selection
        order_container = tk.Frame(self.scrollable_frame, bg="#f4f4f4")
        order_container.pack(pady=10, fill="both", expand=True)

        tk.Label(order_container, text="Choose Order Type:", font=("Verdana", 14, "bold"), bg="#f4f4f4").pack()

        self.order_type = tk.StringVar()
        self.order_type.set("Dine-In")
        options = ["Dine-In", "Takeaway", "Pre-Order"]

        radio_frame = tk.Frame(order_container, bg="#f4f4f4")
        radio_frame.pack()

        for option in options:
            tk.Radiobutton(radio_frame, text=option, variable=self.order_type, value=option, font=("Verdana", 12), bg="#f4f4f4").pack(side="left", padx=20)

        # Buttons
        btn_frame = tk.Frame(self.scrollable_frame, bg="#f4f4f4", width=self.frame_width)
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="Generate Bill", font=("Verdana", 14, "bold"), bg="#ff3333", fg="white", command=self.generate_bill).pack(side="left", padx=20)
        tk.Button(btn_frame, text="Back to Menu", font=("Verdana", 14, "bold"), bg="#ff6666", fg="white", command=self.go_back).pack(side="left", padx=20)

    def display_cart_items(self):
        for widget in self.cart_frame.winfo_children():
            widget.destroy()
        if not self.cart_items:
            tk.Label(self.cart_frame, text="Cart is empty", font=("Verdana", 14), bg="#ffffff", width=self.frame_width).pack(pady=50)
        else:
            for item in self.cart_items:
                item_frame = tk.Frame(self.cart_frame, bg="#ffffff", bd=2, relief="ridge", width=self.frame_width)
                item_frame.pack(pady=5, padx=10, fill="x")
                tk.Label(item_frame, text=f"{item['name']} x {item['quantity']}", font=("Verdana", 12, "bold"), bg="#ffffff").pack()
                tk.Label(item_frame, text=f"₹{item['price'] * item['quantity']}", font=("Verdana", 12), fg="#ff4500", bg="#ffffff").pack()

    def display_allergy(self):
        allergy_text = self.allergy_entry.get()
        self.allergy_label.config(text=f"Allergy Noted: {allergy_text}")

    def apply_coupon(self):
        code = self.coupon_entry.get().strip().upper()
        if code in self.coupons:
            self.total_price -= self.coupons[code]
            self.total_label.config(text=f"Total Amount: ₹{self.total_price} (Discount Applied)")
        else:
            messagebox.showwarning("Invalid Coupon", "Invalid coupon code. Please try again!")

    def apply_predefined_coupon(self, code):
        self.total_price -= self.coupons[code]
        self.total_label.config(text=f"Total Amount: ₹{self.total_price} (Discount Applied)")

    def generate_bill(self):
        allergy_info = self.allergy_entry.get()
        coupon_code = self.coupon_entry.get().strip().upper()
        order_type = self.order_type.get()
        preorder_time = self.preorder_time.get()

        for item in self.cart_items:
            self.cursor.execute("""
                INSERT INTO orders (item_name, quantity, price, allergy_info, coupon_code, order_type, preorder_time)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                item['name'],
                item['quantity'],
                item['price'] * item['quantity'],
                allergy_info,
                coupon_code,
                order_type,
                preorder_time
            ))
        self.conn.commit()
        messagebox.showinfo("Order Confirmed", "Order details saved to database.")
        self.root.withdraw()
        bill_window = tk.Toplevel(self.root)
        BillPage(bill_window, self.cart_items, self.total_price, self.go_back_to_cart, self.go_back_to_menu, self.go_to_auth_page)

    def go_back(self):
        self.root.destroy()
        self.menu_page.deiconify()

    def go_back_to_cart(self):
        self.root.deiconify()

    def go_back_to_menu(self):
        self.root.destroy()
        self.menu_page.deiconify()

    def go_to_auth_page(self):
        self.root.destroy()


class BillPage:
    def __init__(self, root, cart_items, total_price, go_back_to_cart, go_back_to_menu, go_to_auth_page):
        self.root = root
        self.root.title("Bill Summary")
        self.root.state("zoomed")
        self.root.configure(bg="#f4f4f4")

        self.cart_items = cart_items
        self.total_price = Decimal(total_price)
        self.discount = Decimal(50)
        self.cgst = Decimal('0.09') * (self.total_price - self.discount)
        self.sgst = Decimal('0.09') * (self.total_price - self.discount)
        self.service_charge = Decimal(30)
        self.tip_percentage = Decimal(0)
        self.final_amount = (self.total_price - self.discount) + self.cgst + self.sgst + self.service_charge

        self.go_back_to_menu = go_back_to_menu
        self.go_back_to_cart = go_back_to_cart
        self.go_to_auth_page = go_to_auth_page
 
        #  Main Frame
        main_frame = tk.Frame(self.root, bg="#f4f4f4")
        main_frame.pack(fill="both", expand=True)

        # === Canvas & Scrollbar ===
        canvas = tk.Canvas(main_frame, bg="#f4f4f4", highlightthickness=0)
        scrollbar = tk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg="#f4f4f4")

        self.scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        window_id = canvas.create_window((0, 0), window=self.scrollable_frame, anchor="n")
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        canvas.bind("<Configure>", lambda e: canvas.itemconfig(window_id, width=e.width))

        # === Title ===
        tk.Label(self.scrollable_frame, text="Your Bill", font=("Verdana", 20, "bold"), bg="#f4f4f4").pack(pady=20)

        # === Cart Items Display ===
        cart_frame = tk.Frame(self.scrollable_frame, bg="#ffffff", bd=2, relief="ridge")
        cart_frame.pack(pady=10, padx=20)

        for item in self.cart_items:
            tk.Label(cart_frame, text=f"{item['name']} x {item['quantity']} - ₹{item['price'] * item['quantity']}",
                     font=("Verdana", 12), bg="#ffffff").pack(pady=2, padx=20)

        # === Price Breakdown ===
        breakdown_frame = tk.Frame(self.scrollable_frame, bg="#f4f4f4")
        breakdown_frame.pack(pady=20)

        details = [
            ("Subtotal", self.total_price),
            ("Discount Applied 🏷️", -self.discount),
            ("CGST (9%) 🏛️", self.cgst),
            ("SGST (9%) 🏛️", self.sgst),
            ("Service Charge ⚙️", self.service_charge),
            ("Total Amount 💰", self.final_amount)
        ]

        for label, amount in details:
            tk.Label(breakdown_frame, text=f"{label}: ₹{amount:.2f}",
                     font=("Verdana", 12, "bold" if label == "Total Amount 💰" else "normal"),
                     bg="#f4f4f4").pack(pady=2)

        # === Tip Section ===     
        tk.Label(self.scrollable_frame, text="Tip Percentage:", font=("Verdana", 14, "bold"), bg="#f4f4f4").pack(pady=5)
        self.tip_entry = tk.Entry(self.scrollable_frame, font=("Verdana", 12), width=10)
        self.tip_entry.pack()
        tk.Button(self.scrollable_frame, text="Add Tip", font=("Verdana", 12), bg="#ffcc00", command=self.add_tip).pack(pady=5)
        self.tip_label = tk.Label(self.scrollable_frame, text="", font=("Verdana", 12, "bold"), bg="#f4f4f4")
        self.tip_label.pack(pady=5)

        # === Bill Split Section (Now After Tip) ===
        tk.Label(self.scrollable_frame, text="Split Bill Among How Many People?", font=("Verdana", 14, "bold"),
                 bg="#f4f4f4").pack(pady=10)
        self.split_entry = tk.Entry(self.scrollable_frame, font=("Verdana", 12), width=10)
        self.split_entry.pack()
        tk.Button(self.scrollable_frame, text="Split Bill", font=("Verdana", 12), bg="#66cc66", command=self.split_bill).pack(pady=5)
        self.split_label = tk.Label(self.scrollable_frame, text="", font=("Verdana", 12, "bold"), bg="#f4f4f4")
        self.split_label.pack(pady=5)

        # === Buttons Section ===
        btn_frame = tk.Frame(self.scrollable_frame, bg="#f4f4f4")
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="Back to Menu", font=("Verdana", 14, "bold"), bg="#3399ff", fg="white",
                  command=self.go_back_to_menu).pack(side="left", padx=20)

        tk.Button(btn_frame, text="Back to Cart", font=("Verdana", 14, "bold"), bg="#ff9900", fg="white",
                  command=self.go_back_to_cart).pack(side="left", padx=20)

        tk.Button(btn_frame, text="Close Bill", font=("Verdana", 14, "bold"), bg="#ff3333", fg="white",
                  command=self.go_to_auth_page).pack(side="left", padx=20)

        tk.Button(btn_frame, text="Proceed to Pay", font=("Verdana", 14, "bold"), bg="#28a745", fg="white",
                  command=self.show_bill_summary).pack(side="left", padx=20)

    def add_tip(self):
        try:
            self.tip_percentage = Decimal(self.tip_entry.get())
            tip_amount = (self.tip_percentage / 100) * self.final_amount
            self.final_amount += tip_amount
            self.tip_label.config(text=f"New Total with Tip: ₹{self.final_amount:.2f}")
        except ValueError:
            messagebox.showwarning("Invalid Input", "Enter a valid percentage.")

    def split_bill(self):
        try:
            num_people = int(self.split_entry.get())
            if num_people > 0:
                per_person = self.final_amount / num_people
                self.split_label.config(text=f"Per Person Amount: ₹{per_person:.2f}")
            else:
                messagebox.showwarning("Invalid Input", "Enter a valid number of people.")
        except ValueError:
            messagebox.showwarning("Invalid Input", "Enter a valid number.")

    def show_bill_summary(self):
        bill_details = "Items Purchased:\n"
        item_text = ""
        for item in self.cart_items:
            line = f"{item['name']} x {item['quantity']} - ₹{item['price'] * item['quantity']}"
            bill_details += line + "\n"
            item_text += line + "\n"

        bill_details += f"\nSubtotal: ₹{self.total_price:.2f}\n"
        bill_details += f"Discount Applied: -₹{self.discount:.2f}\n"
        bill_details += f"CGST (9%): ₹{self.cgst:.2f}\n"
        bill_details += f"SGST (9%): ₹{self.sgst:.2f}\n"
        bill_details += f"Service Charge: ₹{self.service_charge:.2f}\n"
        tip_amount = 0.0
        if self.tip_percentage > 0:
            tip_amount = (self.tip_percentage / 100) * self.final_amount
            bill_details += f"Tip ({self.tip_percentage}%): ₹{tip_amount:.2f}\n"
        bill_details += f"Total Amount: ₹{self.final_amount:.2f}\n"

        split_people = 0
        per_person = 0.0
        if self.split_entry.get():
            try:
                split_people = int(self.split_entry.get())
                per_person = self.final_amount / split_people
                bill_details += f"\nSplit Among {split_people} People: ₹{per_person:.2f} per person"
            except ValueError:
                pass

        # Database Save
        try:
            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="trisha16veer10*",  
                database="goeats_db"
            )
            cursor = connection.cursor()
            query = """
                INSERT INTO bills (items, subtotal, discount, cgst, sgst, service_charge,
                tip_percentage, tip_amount, total_amount, split_people, per_person_amount)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (
                item_text,
                self.total_price,
                self.discount,
                self.cgst,
                self.sgst,
                self.service_charge,
                self.tip_percentage,
                tip_amount,
                self.final_amount,
                split_people,
                per_person
            )
            cursor.execute(query, values)
            connection.commit()
            cursor.close()
            connection.close()
        except Error as e:
            messagebox.showerror("Database Error", f"Failed to save bill to database:\n{str(e)}")

        messagebox.showinfo("Bill Summary", bill_details)
        
if __name__ == "__main__":
    root = tk.Tk()
    app = GoEatsAuth(root)
    root.mainloop()