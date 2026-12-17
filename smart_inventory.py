
#!/usr/bin/env python
# coding: utf-8

# Smart Inventory and Billing Management System
# A Python desktop application using Tkinter and CSV file storage.

# 1. Imports and data setup

import csv
import os
import tkinter as tk
from tkinter import ttk, messagebox
import math

products = []
bills = []


# 2. CSV data management

def save_products():

    with open("products.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "product_id",
                "name",
                "price",
                "stock",
                "minimum_stock"
            ]
        )

        writer.writeheader()
        writer.writerows(products)

    print("Products saved successfully!")


def load_products():

    global products

    products = []

    with open("products.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            product = {
                "product_id": int(row["product_id"]),
                "name": row["name"],
                "price": float(row["price"]),
                "stock": int(row["stock"]),
                "minimum_stock": int(row["minimum_stock"])
            }

            products.append(product)

    print("Products loaded successfully!")
    print("Total products:", len(products))


def save_bills():

    with open("bills.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["bill_id", "total"]
        )

        writer.writeheader()

        for bill in bills:
            writer.writerow({
                "bill_id": bill["bill_id"],
                "total": bill["total"]
            })

    print("Bills saved successfully!")


def save_bill_items():

    with open("bill_items.csv", "w", newline="") as file:

        fieldnames = [
            "bill_id",
            "product_id",
            "name",
            "price",
            "quantity",
            "subtotal"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for bill in bills:

            for item in bill["items"]:

                writer.writerow({
                    "bill_id": bill["bill_id"],
                    "product_id": item["product_id"],
                    "name": item["name"],
                    "price": item["price"],
                    "quantity": item["quantity"],
                    "subtotal": item["subtotal"]
                })

    print("Bill items saved successfully!")


def load_bills():

    global bills

    bills = []

    with open("bills.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            bill = {
                "bill_id": int(row["bill_id"]),
                "total": float(row["total"]),
                "items": []
            }

            bills.append(bill)

    print("Bills loaded successfully!")


def load_bill_items():

    # Clear previously loaded bill items
    for bill in bills:
        bill["items"] = []

    with open("bill_items.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            for bill in bills:

                if bill["bill_id"] == int(row["bill_id"]):

                    item = {
                        "product_id": int(row["product_id"]),
                        "name": row["name"],
                        "price": float(row["price"]),
                        "quantity": int(row["quantity"]),
                        "subtotal": float(row["subtotal"])
                    }

                    bill["items"].append(item)

    print("Bill items loaded successfully!")


def save_all_data():

    save_products()
    save_bills()
    save_bill_items()

    print("All data saved successfully!")


def load_all_data():

    load_products()
    load_bills()
    load_bill_items()

    print("\nAll data loaded successfully!")


def initialize_system():

    required_files = [
        "products.csv",
        "bills.csv",
        "bill_items.csv"
    ]

    for file_name in required_files:

        if not os.path.exists(file_name):
            print(file_name, "is missing!")
            return

    load_all_data()

    print("\n================================")
    print("SMART INVENTORY SYSTEM STARTED")
    print("================================")


# 3. Load existing project data

initialize_system()


# 4. Application windows

# Add Product Function

def add_product_window():

    window = tk.Toplevel(root)
    window.title("Add New Product")
    window.geometry("500x550")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="ADD NEW PRODUCT",
        font=("Arial", 20, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=20)

    # Input Fields
    fields = [
        "Product ID",
        "Product Name",
        "Price",
        "Stock",
        "Minimum Stock"
    ]

    entries = {}

    # Input Frame
    form_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=30,
        pady=20
    )
    form_frame.pack(padx=30, pady=10, fill="both")

    for field in fields:

        tk.Label(
            form_frame,
            text=field,
            font=("Arial", 11, "bold"),
            bg=CARD_COLOR,
            fg=DARK_BROWN
        ).pack(anchor="w", pady=(8, 4))

        entry = tk.Entry(
            form_frame,
            width=35,
            font=("Arial", 11),
            bg="#FFFFFF",
            fg=DARK_BROWN,
            insertbackground=DARK_BROWN,
            relief="solid",
            bd=1
        )

        entry.pack(fill="x", ipady=5)
        entries[field] = entry

    # Save Product Function
    def save_product():

        try:
            product_id = int(entries["Product ID"].get())
            name = entries["Product Name"].get().strip()
            price = float(entries["Price"].get())
            stock = int(entries["Stock"].get())
            minimum_stock = int(entries["Minimum Stock"].get())

            if not name:
                messagebox.showerror("Error", "Enter product name!")
                return

            if any(p["product_id"] == product_id for p in products):
                messagebox.showerror("Error", "Product ID already exists!")
                return

            if product_id <= 0 or price <= 0 or stock < 0 or minimum_stock < 0:
                messagebox.showerror("Error", "Enter valid positive values!")
                return

            new_product = {
                "product_id": product_id,
                "name": name,
                "price": price,
                "stock": stock,
                "minimum_stock": minimum_stock
            }

            products.append(new_product)

            save_all_data()
            update_dashboard_summary()

            messagebox.showinfo(
                "Success",
                "Product added successfully!"
            )

            window.destroy()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter valid numeric values!"
            )

    # Rounded Save Button
    create_rounded_button(
        window,
        "Save Product",
        save_product
    ).pack(pady=20)


# Update Product Function

def update_product_window():

    window = tk.Toplevel(root)
    window.title("Update Product")
    window.geometry("500x550")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="UPDATE PRODUCT",
        font=("Arial", 20, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=20)

    fields = [
        "Product ID",
        "New Product Name",
        "New Price",
        "New Stock",
        "New Minimum Stock"
    ]

    entries = {}

    # Form Frame
    form_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=30,
        pady=20
    )
    form_frame.pack(padx=30, pady=10, fill="both")

    for field in fields:

        tk.Label(
            form_frame,
            text=field,
            font=("Arial", 11, "bold"),
            bg=CARD_COLOR,
            fg=DARK_BROWN
        ).pack(anchor="w", pady=(8, 4))

        entry = tk.Entry(
            form_frame,
            width=35,
            font=("Arial", 11),
            bg="#FFFFFF",
            fg=DARK_BROWN,
            insertbackground=DARK_BROWN,
            relief="solid",
            bd=1
        )

        entry.pack(fill="x", ipady=5)
        entries[field] = entry

    # Update Data Function
    def update_data():

        try:
            product_id = int(entries["Product ID"].get())

            found_product = None

            for product in products:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                messagebox.showerror("Error", "Product not found!")
                return

            name = entries["New Product Name"].get().strip()
            price = float(entries["New Price"].get())
            stock = int(entries["New Stock"].get())
            minimum_stock = int(entries["New Minimum Stock"].get())

            if not name or price <= 0 or stock < 0 or minimum_stock < 0:
                messagebox.showerror("Error", "Enter valid product details!")
                return

            found_product["name"] = name
            found_product["price"] = price
            found_product["stock"] = stock
            found_product["minimum_stock"] = minimum_stock

            save_all_data()
            update_dashboard_summary()

            messagebox.showinfo("Success", "Product updated successfully!")
            window.destroy()

        except ValueError:
            messagebox.showerror("Error", "Enter valid numeric values!")

    # Rounded Update Button
    create_rounded_button(
        window,
        "Update Product",
        update_data
    ).pack(pady=20)


# Delete Product Function

def delete_product_window():

    window = tk.Toplevel(root)
    window.title("Delete Product")
    window.geometry("450x350")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="DELETE PRODUCT",
        font=("Arial", 20, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=25)

    # Input Frame
    form_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=30,
        pady=25
    )
    form_frame.pack(padx=30, pady=10, fill="x")

    tk.Label(
        form_frame,
        text="Enter Product ID:",
        font=("Arial", 12, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(pady=10)

    product_id_entry = tk.Entry(
        form_frame,
        width=30,
        font=("Arial", 12),
        bg="#FFFFFF",
        fg=DARK_BROWN,
        insertbackground=DARK_BROWN,
        relief="solid",
        bd=1
    )
    product_id_entry.pack(pady=8, ipady=5)

    # Delete Data Function
    def delete_data():

        try:
            product_id = int(product_id_entry.get())

            found_product = None

            for product in products:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                messagebox.showerror(
                    "Error",
                    "Product not found!"
                )
                return

            confirm = messagebox.askyesno(
                "Confirm Delete",
                f"Are you sure you want to delete {found_product['name']}?"
            )

            if confirm:
                products.remove(found_product)
                save_all_data()
                update_dashboard_summary()

                messagebox.showinfo(
                    "Success",
                    "Product deleted successfully!"
                )

                window.destroy()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Product ID!"
            )

    # Rounded Delete Button
    create_rounded_button(
        window,
        "Delete Product",
        delete_data
    ).pack(pady=20)


# Search Product Function

def search_product_window():

    window = tk.Toplevel(root)
    window.title("Search Product")
    window.geometry("500x400")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="SEARCH PRODUCT",
        font=("Arial", 20, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=25)

    # Search Frame
    form_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=30,
        pady=25
    )
    form_frame.pack(padx=30, pady=15, fill="x")

    tk.Label(
        form_frame,
        text="Enter Product ID or Product Name:",
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(pady=10)

    search_entry = tk.Entry(
        form_frame,
        font=("Arial", 12),
        width=30,
        bg="#FFFFFF",
        fg=DARK_BROWN,
        insertbackground=DARK_BROWN,
        relief="solid",
        bd=1
    )
    search_entry.pack(pady=10, ipady=5)

    # Search Function
    def search():

        keyword = search_entry.get().strip().lower()

        if not keyword:
            messagebox.showwarning(
                "Warning",
                "Please enter a Product ID or Name"
            )
            return

        results = []

        for product in products:
            if (
                keyword == str(product["product_id"]).lower()
                or keyword in product["name"].lower()
            ):
                results.append(product)

        if results:
            result_text = ""

            for product in results:
                result_text += (
                    f"Product ID: {product['product_id']}\n"
                    f"Name: {product['name']}\n"
                    f"Price: ₹{product['price']}\n"
                    f"Stock: {product['stock']}\n"
                    f"Minimum Stock: {product['minimum_stock']}\n"
                    "-----------------------------\n"
                )

            messagebox.showinfo("Search Results", result_text)

        else:
            messagebox.showinfo(
                "Search Results",
                "No product found."
            )

    # Rounded Search Button
    create_rounded_button(
        window,
        "Search Product",
        search
    ).pack(pady=20)


# View Products Function

def view_products_window():

    window = tk.Toplevel(root)
    window.title("View Products")
    window.geometry("850x500")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="PRODUCT DETAILS",
        font=("Arial", 20, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=20)

    # Table Frame
    table_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=15,
        pady=15
    )
    table_frame.pack(fill="both", expand=True, padx=25, pady=10)

    columns = ("ID", "Name", "Price", "Stock", "Minimum Stock")

    # Custom Dark Brown Heading Row
    header_frame = tk.Frame(
        table_frame,
        bg="#3E3029"
    )
    header_frame.pack(fill="x")

    for col in columns:
        tk.Label(
            header_frame,
            text=col,
            font=("Arial", 10, "bold"),
            bg="#3E3029",
            fg="#FFF9F0",
            pady=12
        ).pack(side="left", fill="x", expand=True)

    # Table Body
    style = ttk.Style()

    style.configure(
        "Treeview",
        background=CARD_COLOR,
        foreground=DARK_BROWN,
        rowheight=35,
        fieldbackground=CARD_COLOR,
        font=("Arial", 10)
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="",
    )

    for column in columns:
        table.column(
            column,
            width=150,
            anchor="center"
        )

    table.pack(fill="both", expand=True)

    # Display Products
    for product in products:

        table.insert(
            "",
            "end",
            values=(
                product["product_id"],
                product["name"],
                f"₹{product['price']:.2f}",
                product["stock"],
                product["minimum_stock"]
            )
        )


# Generate Bill Window

def generate_bill_window():

    window = tk.Toplevel(root)
    window.title("Generate Bill")
    window.geometry("900x750")
    window.configure(bg=BG_COLOR)

    cart = []

    # Heading
    tk.Label(
        window,
        text="GENERATE CUSTOMER BILL",
        font=("Arial", 20, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=15)

    # Input Frame
    input_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=25,
        pady=15
    )
    input_frame.pack(padx=30, pady=10, fill="x")

    # Product ID
    tk.Label(
        input_frame,
        text="Product ID",
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(anchor="w", pady=5)

    product_id_entry = tk.Entry(
        input_frame,
        width=35,
        font=("Arial", 11),
        bg="white",
        fg=DARK_BROWN,
        insertbackground=DARK_BROWN
    )
    product_id_entry.pack(fill="x", ipady=5)

    # Quantity
    tk.Label(
        input_frame,
        text="Quantity",
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(anchor="w", pady=5)

    quantity_entry = tk.Entry(
        input_frame,
        width=35,
        font=("Arial", 11),
        bg="white",
        fg=DARK_BROWN,
        insertbackground=DARK_BROWN
    )
    quantity_entry.pack(fill="x", ipady=5)

    # Cart Table
    table_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=10,
        pady=10
    )
    table_frame.pack(fill="both", expand=True, padx=30, pady=10)

    columns = ("ID", "Name", "Price", "Quantity", "Subtotal")

    style = ttk.Style()
    style.configure(
        "Treeview",
        background="#FFF9F0",
        foreground=DARK_BROWN,
        fieldbackground="#FFF9F0",
        rowheight=28,
        font=("Arial", 10)
    )
    style.configure(
        "Treeview.Heading",
        background="#FFF9F0",
        foreground=DARK_BROWN,
        font=("Arial", 10, "bold")
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=8
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=140, anchor="center")

    table.pack(fill="both", expand=True)

    # Total Amount
    total_label = tk.Label(
        window,
        text="Total Amount: ₹ 0.00",
        font=("Arial", 16, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    )
    total_label.pack(pady=10)

    # Add to Cart Function
    def add_to_cart():

        try:
            product_id = int(product_id_entry.get())
            quantity = int(quantity_entry.get())

            if quantity <= 0:
                messagebox.showerror("Error", "Invalid quantity!")
                return

            found_product = None

            for product in products:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                messagebox.showerror("Error", "Product not found!")
                return

            cart_quantity = sum(
                item["quantity"]
                for item in cart
                if item["product_id"] == product_id
            )

            available_stock = found_product["stock"] - cart_quantity

            if quantity > available_stock:
                messagebox.showerror(
                    "Error",
                    f"Insufficient stock! Available: {available_stock}"
                )
                return

            subtotal = found_product["price"] * quantity

            item = {
                "product_id": product_id,
                "name": found_product["name"],
                "price": found_product["price"],
                "quantity": quantity,
                "subtotal": subtotal
            }

            cart.append(item)

            table.insert(
                "",
                "end",
                values=(
                    product_id,
                    found_product["name"],
                    f"₹{found_product['price']:.2f}",
                    quantity,
                    f"₹{subtotal:.2f}"
                )
            )

            total = sum(item["subtotal"] for item in cart)

            total_label.config(
                text=f"Total Amount: ₹ {total:.2f}"
            )

            product_id_entry.delete(0, tk.END)
            quantity_entry.delete(0, tk.END)

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter valid Product ID and Quantity!"
            )

    # Confirm Bill Function
    def confirm_bill():

        if not cart:
            messagebox.showerror(
                "Error",
                "Please add products to the bill first!"
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Bill",
            "Generate and save this bill?"
        )

        if not confirm:
            return

        total = sum(item["subtotal"] for item in cart)

        for item in cart:
            for product in products:
                if product["product_id"] == item["product_id"]:
                    product["stock"] -= item["quantity"]

        bill = {
            "bill_id": max(
                [b["bill_id"] for b in bills],
                default=0
            ) + 1,
            "items": cart.copy(),
            "total": total
        }

        bills.append(bill)

        save_all_data()
        update_dashboard_summary()

        # Export Individual Customer Bill
        filename = f"bill_{bill['bill_id']}.csv"

        with open(filename, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Bill ID", bill["bill_id"]])

            writer.writerow([
                "Product ID", "Product Name",
                "Price", "Quantity", "Subtotal"
            ])

            for item in bill["items"]:
                writer.writerow([
                    item["product_id"],
                    item["name"],
                    item["price"],
                    item["quantity"],
                    item["subtotal"]
                ])

            writer.writerow([])
            writer.writerow(["Grand Total", total])

        messagebox.showinfo(
            "Success",
            f"Bill #{bill['bill_id']} generated successfully!\n"
            f"Total Amount: ₹ {total:.2f}\n"
            f"Saved as: bill_{bill['bill_id']}.csv"
        )

        window.destroy()

    # Rounded Buttons
    create_rounded_button(
        window,
        "Add to Cart",
        add_to_cart
    ).pack(pady=8)

    create_rounded_button(
        window,
        "Generate Final Bill",
        confirm_bill
    ).pack(pady=8)


# View Bills Function

def view_bills_window():

    window = tk.Toplevel(root)
    window.title("View Previous Bills")
    window.geometry("900x650")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="PREVIOUS BILL RECORDS",
        font=("Arial", 20, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=20)

    # Search Frame
    search_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=25,
        pady=15
    )
    search_frame.pack(fill="x", padx=30, pady=10)

    tk.Label(
        search_frame,
        text="Enter Bill ID:",
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(pady=5)

    search_entry = tk.Entry(
        search_frame,
        width=30,
        font=("Arial", 11),
        bg="white",
        fg=DARK_BROWN,
        insertbackground=DARK_BROWN
    )
    search_entry.pack(pady=8, ipady=5)

    # Table Frame
    table_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=15,
        pady=15
    )
    table_frame.pack(fill="both", expand=True, padx=30, pady=10)

    # Table Style
    style = ttk.Style()
    style.configure(
        "Treeview",
        background="#FFF9F0",
        foreground=DARK_BROWN,
        fieldbackground="#FFF9F0",
        rowheight=30,
        font=("Arial", 10)
    )

    style.configure(
        "Treeview.Heading",
        background="#FFF9F0",
        foreground=DARK_BROWN,
        font=("Arial", 10, "bold")
    )

    columns = ("Bill ID", "Products", "Total Amount")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=250, anchor="center")

    table.pack(fill="both", expand=True)

    # Display All Bills
    def display_bills():

        table.delete(*table.get_children())

        for bill in bills:

            product_names = ", ".join(
                item["name"] for item in bill["items"]
            )

            table.insert(
                "",
                "end",
                values=(
                    bill["bill_id"],
                    product_names,
                    f"₹ {bill['total']:.2f}"
                )
            )

    # Search Bill Function
    def search_bill():

        try:
            bill_id = int(search_entry.get())

            table.delete(*table.get_children())

            found = False

            for bill in bills:

                if bill["bill_id"] == bill_id:

                    product_names = ", ".join(
                        item["name"] for item in bill["items"]
                    )

                    table.insert(
                        "",
                        "end",
                        values=(
                            bill["bill_id"],
                            product_names,
                            f"₹ {bill['total']:.2f}"
                        )
                    )

                    found = True
                    break

            if not found:
                messagebox.showinfo(
                    "Not Found",
                    "No bill found with this ID!"
                )
                display_bills()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter a valid Bill ID!"
            )

    # Download Selected Bill
    def download_selected_bill():

        selected = table.selection()

        if not selected:
            messagebox.showerror(
                "Error",
                "Please select a bill first!"
            )
            return

        bill_id = table.item(selected[0])["values"][0]

        selected_bill = None

        for bill in bills:
            if bill["bill_id"] == bill_id:
                selected_bill = bill
                break

        if selected_bill is None:
            messagebox.showerror("Error", "Bill not found!")
            return

        filename = f"bill_{bill_id}.csv"

        with open(filename, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Bill ID", bill_id])

            writer.writerow([
                "Product ID", "Product Name",
                "Price", "Quantity", "Subtotal"
            ])

            for item in selected_bill["items"]:
                writer.writerow([
                    item["product_id"],
                    item["name"],
                    item["price"],
                    item["quantity"],
                    item["subtotal"]
                ])

            writer.writerow([])
            writer.writerow(["Grand Total", selected_bill["total"]])

        messagebox.showinfo(
            "Success",
            f"Bill saved as {filename}"
        )

    # Buttons Frame
    button_frame = tk.Frame(window, bg=BG_COLOR)
    button_frame.pack(pady=15)

    create_rounded_button(
        button_frame,
        "Search Bill",
        search_bill
    ).grid(row=0, column=0, padx=8, pady=5)

    create_rounded_button(
        button_frame,
        "Show All Bills",
        display_bills
    ).grid(row=0, column=1, padx=8, pady=5)

    create_rounded_button(
        button_frame,
        "Download Selected Bill",
        download_selected_bill
    ).grid(row=1, column=0, columnspan=2, pady=8)

    # Initial Display
    if not bills:
        messagebox.showinfo(
            "Information",
            "No previous bills found!"
        )
    else:
        display_bills()


# Sales Report Window

def sales_report_window():

    window = tk.Toplevel(root)
    window.title("Sales Report")
    window.geometry("750x550")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="SALES REPORT",
        font=("Arial", 22, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=20)

    # Calculate Summary
    total_revenue = sum(bill["total"] for bill in bills)
    total_bills = len(bills)

    total_items_sold = sum(
        item["quantity"]
        for bill in bills
        for item in bill["items"]
    )

    # Summary Card
    summary_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=25,
        pady=15
    )
    summary_frame.pack(fill="x", padx=25, pady=10)

    tk.Label(
        summary_frame,
        text=f"Total Revenue: ₹ {total_revenue:.2f}",
        font=("Arial", 14, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(pady=8)

    tk.Label(
        summary_frame,
        text=f"Total Bills: {total_bills}",
        font=("Arial", 14, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(pady=8)

    tk.Label(
        summary_frame,
        text=f"Total Items Sold: {total_items_sold}",
        font=("Arial", 14, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(pady=8)

    # Sales Table
    table_frame = tk.Frame(window, bg=BG_COLOR)
    table_frame.pack(fill="both", expand=True, padx=25, pady=15)

    # Custom dark brown heading row
    header_frame = tk.Frame(table_frame, bg="#3E3029")
    header_frame.pack(fill="x")

    tk.Label(
        header_frame,
        text="Bill ID",
        font=("Arial", 10, "bold"),
        bg="#3E3029",
        fg="#FFF9F0",
        pady=10
    ).pack(side="left", fill="x", expand=True)

    tk.Label(
        header_frame,
        text="Total Amount",
        font=("Arial", 10, "bold"),
        bg="#3E3029",
        fg="#FFF9F0",
        pady=10
    ).pack(side="left", fill="x", expand=True)

    # Table body
    style = ttk.Style()
    style.configure(
        "Treeview",
        background=CARD_COLOR,
        foreground=DARK_BROWN,
        fieldbackground=CARD_COLOR,
        rowheight=30,
        font=("Arial", 10)
    )

    columns = ("Bill ID", "Total Amount")

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="",
        height=8
    )

    for column in columns:
        table.column(column, width=300, anchor="center")

    table.pack(fill="both", expand=True)

    for bill in bills:
        table.insert(
            "",
            "end",
            values=(
                bill["bill_id"],
                f"₹ {bill['total']:.2f}"
            )
        )

    # Export Sales Report
    def export_sales_report():

        with open("sales_report.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Bill ID",
                "Total Amount"
            ])

            for bill in bills:
                writer.writerow([
                    bill["bill_id"],
                    bill["total"]
                ])

        messagebox.showinfo(
            "Export Successful",
            "Sales report saved as sales_report.csv"
        )

    create_rounded_button(
        window,
        "Export Sales Report",
        export_sales_report
    ).pack(pady=15)


# Low Stock Alert Window

def low_stock_alert_window():

    window = tk.Toplevel(root)
    window.title("Low Stock Alert")
    window.geometry("750x450")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="LOW STOCK ALERT",
        font=("Arial", 22, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=20)

    # Table Frame
    table_frame = tk.Frame(window, bg=BG_COLOR)
    table_frame.pack(fill="both", expand=True, padx=25, pady=15)

    columns = ("ID", "Name", "Available Stock", "Minimum Stock")

    # Custom dark brown heading row
    header_frame = tk.Frame(table_frame, bg="#3E3029")
    header_frame.pack(fill="x")

    for col in columns:
        tk.Label(
            header_frame,
            text=col,
            font=("Arial", 10, "bold"),
            bg="#3E3029",
            fg="#FFF9F0",
            pady=12
        ).pack(side="left", fill="x", expand=True)

    # Table Body
    style = ttk.Style()
    style.configure(
        "Treeview",
        background=CARD_COLOR,
        foreground=DARK_BROWN,
        fieldbackground=CARD_COLOR,
        rowheight=35,
        font=("Arial", 10)
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="",
        height=8
    )

    for col in columns:
        tree.column(col, width=170, anchor="center")

    tree.pack(fill="both", expand=True)

    # Display Low Stock Products
    found = False

    for product in products:

        if product["stock"] <= product["minimum_stock"]:

            tree.insert("", "end", values=(
                product["product_id"],
                product["name"],
                product["stock"],
                product["minimum_stock"]
            ))

            found = True

    if not found:
        messagebox.showinfo(
            "Low Stock",
            "All products have sufficient stock."
        )


# Restock Product Window

def restock_product_window():

    window = tk.Toplevel(root)
    window.title("Restock Product")
    window.geometry("500x420")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="RESTOCK PRODUCT",
        font=("Arial", 22, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=25)

    # Input Card
    form_frame = tk.Frame(
        window,
        bg=CARD_COLOR,
        padx=30,
        pady=20
    )
    form_frame.pack(padx=30, pady=10, fill="x")

    # Product ID
    tk.Label(
        form_frame,
        text="Product ID",
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(anchor="w", pady=5)

    product_id_entry = tk.Entry(
        form_frame,
        width=35,
        font=("Arial", 11),
        bg="white",
        fg=DARK_BROWN,
        relief="flat"
    )
    product_id_entry.pack(fill="x", pady=8, ipady=6)

    # Additional Quantity
    tk.Label(
        form_frame,
        text="Additional Quantity",
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    ).pack(anchor="w", pady=5)

    quantity_entry = tk.Entry(
        form_frame,
        width=35,
        font=("Arial", 11),
        bg="white",
        fg=DARK_BROWN,
        relief="flat"
    )
    quantity_entry.pack(fill="x", pady=8, ipady=6)

    # Restock Function
    def restock_data():

        try:
            product_id = int(product_id_entry.get())
            quantity = int(quantity_entry.get())

            if quantity <= 0:
                messagebox.showerror(
                    "Error",
                    "Enter a quantity greater than zero!"
                )
                return

            found_product = None

            for product in products:
                if product["product_id"] == product_id:
                    found_product = product
                    break

            if found_product is None:
                messagebox.showerror(
                    "Error",
                    "Product not found!"
                )
                return

            found_product["stock"] += quantity

            save_all_data()
            update_dashboard_summary()

            messagebox.showinfo(
                "Success",
                f"{found_product['name']} restocked successfully!\n"
                f"New Stock: {found_product['stock']}"
            )

            window.destroy()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter valid numeric values!"
            )

    # Restock Button
    create_rounded_button(
        window,
        "Restock",
        restock_data
    ).pack(pady=20)


# Smart Purchase Assistant Window

def smart_purchase_assistant_window():

    window = tk.Toplevel(root)
    window.title("Smart Purchase Decision Assistant")
    window.geometry("1050x600")
    window.configure(bg=BG_COLOR)

    # Heading
    tk.Label(
        window,
        text="SMART PURCHASE DECISION ASSISTANT",
        font=("Arial", 21, "bold"),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=20)

    # Description
    tk.Label(
        window,
        text="Purchase recommendations based on current stock and previous sales",
        font=("Arial", 10),
        bg=BG_COLOR,
        fg=DARK_BROWN
    ).pack(pady=5)

    # Table Frame
    table_frame = tk.Frame(window, bg=BG_COLOR)
    table_frame.pack(fill="both", expand=True, padx=20, pady=20)

    columns = (
        "Product ID",
        "Product Name",
        "Current Stock",
        "Minimum Stock",
        "Previous Sales",
        "Recommended Purchase"
    )

    # Custom Dark Brown Heading
    header_frame = tk.Frame(table_frame, bg="#3E3029")
    header_frame.pack(fill="x")

    column_widths = [100, 170, 130, 130, 130, 190]

    for column, width in zip(columns, column_widths):
        tk.Label(
            header_frame,
            text=column,
            font=("Arial", 9, "bold"),
            bg="#3E3029",
            fg="#FFF9F0",
            width=width // 10,
            pady=12
        ).pack(side="left", fill="x", expand=True)

    # Table Body
    style = ttk.Style()
    style.configure(
        "Treeview",
        background=CARD_COLOR,
        foreground=DARK_BROWN,
        fieldbackground=CARD_COLOR,
        rowheight=35,
        font=("Arial", 10)
    )

    table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="",
        height=10
    )

    for column, width in zip(columns, column_widths):
        table.column(column, width=width, anchor="center")

    table.pack(fill="both", expand=True)

    # Calculate Previous Sales
    sales = {}

    for bill in bills:
        for item in bill["items"]:

            product_id = item["product_id"]

            if product_id in sales:
                sales[product_id] += item["quantity"]
            else:
                sales[product_id] = item["quantity"]

    # Generate Purchase Recommendations
    found = False

    for product in products:

        current_stock = product["stock"]
        minimum_stock = product["minimum_stock"]

        sold_quantity = sales.get(product["product_id"], 0)

        if current_stock <= minimum_stock:

            target_stock = minimum_stock + sold_quantity

            reorder_quantity = target_stock - current_stock

            table.insert(
                "",
                "end",
                values=(
                    product["product_id"],
                    product["name"],
                    current_stock,
                    minimum_stock,
                    sold_quantity,
                    reorder_quantity
                )
            )

            found = True

    if not found:
        messagebox.showinfo(
            "Purchase Status",
            "No products need immediate restocking!"
        )


# 5. Main dashboard

# Create Main Window
root = tk.Tk()

root.title("Smart Inventory and Billing Management System")
root.geometry("1100x850")
root.configure(bg="#EDE3D5")

# Mocha and Cream Theme
BG_COLOR = "#EDE3D5"
CARD_COLOR = "#FFF9F0"
DARK_BROWN = "#3E3029"
BORDER_COLOR = "#D6C5B4"

# Dashboard Heading
heading = tk.Label(
    root,
    text="SMART INVENTORY MANAGEMENT SYSTEM",
    font=("Arial", 25, "bold"),
    bg=BG_COLOR,
    fg=DARK_BROWN
)
heading.pack(pady=(25, 10))

subtitle = tk.Label(
    root,
    text="Inventory  |  Billing  |  Sales  |  Smart Purchase Assistant",
    font=("Arial", 13),
    bg=BG_COLOR,
    fg="#806B5C"
)
subtitle.pack(pady=5)


# Summary Cards Frame
summary_frame = tk.Frame(root, bg=BG_COLOR)
summary_frame.pack(fill="x", padx=35, pady=25)

summary_labels = {}


# Dashboard Summary Function
def update_dashboard_summary():

    total_products = len(products)

    inventory_value = sum(
        product["price"] * product["stock"]
        for product in products
    )

    total_bills = len(bills)

    total_revenue = sum(
        bill["total"] for bill in bills
    )

    low_stock_items = sum(
        1 for product in products
        if product["stock"] <= product["minimum_stock"]
    )

    values = {
        "Total Products": str(total_products),
        "Inventory Value": f"₹{inventory_value:,.2f}",
        "Total Bills": str(total_bills),
        "Sales Revenue": f"₹{total_revenue:,.2f}",
        "Low Stock Items": str(low_stock_items)
    }

    for name, value in values.items():
        summary_labels[name].config(text=value)


# Create Summary Cards
summary_cards = [
    "Total Products",
    "Inventory Value",
    "Total Bills",
    "Sales Revenue",
    "Low Stock Items"
]

for i, name in enumerate(summary_cards):

    card = tk.Frame(
        summary_frame,
        bg=CARD_COLOR,
        highlightbackground=BORDER_COLOR,
        highlightthickness=1,
        width=190,
        height=110
    )

    card.grid(
        row=0,
        column=i,
        padx=5,
        sticky="nsew"
    )

    card.grid_propagate(False)

    title_label = tk.Label(
        card,
        text=name,
        font=("Arial", 11, "bold"),
        bg=CARD_COLOR,
        fg="#806B5C"
    )
    title_label.pack(pady=(20, 8))

    value_label = tk.Label(
        card,
        text="0",
        font=("Arial", 17, "bold"),
        bg=CARD_COLOR,
        fg=DARK_BROWN
    )
    value_label.pack()

    summary_labels[name] = value_label


for i in range(5):
    summary_frame.columnconfigure(i, weight=1)


# Dashboard Buttons Frame
menu_frame = tk.Frame(root, bg=BG_COLOR)
menu_frame.pack(pady=25)


# Dashboard Buttons and Functions
buttons = [
    ("Add Product", add_product_window),
    ("View Products", view_products_window),
    ("Search Product", search_product_window),
    ("Update Product", update_product_window),
    ("Delete Product", delete_product_window),
    ("Generate Bill", generate_bill_window),
    ("View Bills", view_bills_window),
    ("Sales Report", sales_report_window),
    ("Low Stock Alert", low_stock_alert_window),
    ("Restock Product", restock_product_window),
    ("Smart Purchase Assistant", smart_purchase_assistant_window)
]


# Create Rounded Button Function
def create_rounded_button(parent, text, command):

    width = 260
    height = 55
    radius = 12

    canvas = tk.Canvas(
        parent,
        width=width,
        height=height,
        bg=BG_COLOR,
        highlightthickness=0,
        bd=0,
        cursor="hand2"
    )

    def draw_button(color):

        canvas.delete("all")
        points = []

        corners = [
            (radius, radius, 180, 270),
            (width-radius, radius, 270, 360),
            (width-radius, height-radius, 0, 90),
            (radius, height-radius, 90, 180)
        ]

        for cx, cy, start, end in corners:

            for angle in range(start, end + 1, 10):

                rad = math.radians(angle)

                points.extend([
                    cx + radius * math.cos(rad),
                    cy + radius * math.sin(rad)
                ])

        canvas.create_polygon(
            points,
            fill=color,
            outline=color
        )

        canvas.create_text(
            width // 2,
            height // 2,
            text=text,
            fill="white",
            font=("Arial", 12, "bold")
        )

    draw_button("#24150F")

    canvas.bind(
        "<Enter>",
        lambda event: draw_button("#493025")
    )

    canvas.bind(
        "<Leave>",
        lambda event: draw_button("#24150F")
    )

    canvas.bind(
        "<Button-1>",
        lambda event: command()
    )

    return canvas


# Display Rounded Buttons
for i, (name, action) in enumerate(buttons):

    button = create_rounded_button(
        menu_frame,
        name,
        action
    )

    # Center the last button
    if i == len(buttons) - 1:

        button.grid(
            row=i // 2,
            column=0,
            columnspan=2,
            padx=15,
            pady=10
        )

    else:

        button.grid(
            row=i // 2,
            column=i % 2,
            padx=15,
            pady=10
        )


# Make Both Button Columns Equal
menu_frame.grid_columnconfigure(
    0, weight=1, uniform="buttons"
)

menu_frame.grid_columnconfigure(
    1, weight=1, uniform="buttons"
)


# Update Dashboard Summary
update_dashboard_summary()


# 6. Start the application

root.mainloop()
