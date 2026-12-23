
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from datetime import datetime
import os

# ---------------- MENU ----------------

menu = {
    'plain dosa': 80,
    'mysore masala dosa': 100,
    'paneer dosa': 150,
    'onion dosa': 120,
    'medu vada': 70,
    'sambar vada': 90,
    'pizza dosa': 300,
    'plain uttapam': 130,
    'mix veg uttapam': 180,
    'black coffee': 60,
    'simple coffee': 40,
    'cappuchino': 75,
    'latte': 85,
    'mochaccino': 95,
    'lemon tea': 10,
    'ginger tea': 20
}

# Cart stores item: quantity
cart = {}

images = []

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Kappi Kulture & Dosa")
root.geometry("1250x800")
root.configure(bg="#FFF4E6")

# ---------------- HEADER ----------------

header = tk.Frame(root, bg="#713F12")
header.pack(fill="x")

tk.Label(
    header,
    text="KAPPI KULTURE & DOSA",
    font=("Georgia", 24, "bold"),
    bg="#713F12",
    fg="white",
    pady=15
).pack()

# ---------------- CUSTOMER DETAILS ----------------

customer_frame = tk.Frame(root, bg="#FFF4E6")
customer_frame.pack(fill="x", padx=20, pady=10)

tk.Label(
    customer_frame,
    text="Customer Name:",
    bg="#FFF4E6",
    font=("Arial", 11, "bold")
).pack(side="left")

customer_entry = tk.Entry(customer_frame, width=20)
customer_entry.pack(side="left", padx=8)

tk.Label(
    customer_frame,
    text="Table Number:",
    bg="#FFF4E6",
    font=("Arial", 11, "bold")
).pack(side="left", padx=10)

table_entry = tk.Entry(customer_frame, width=10)
table_entry.pack(side="left", padx=8)

# ---------------- MAIN CONTENT ----------------

main_frame = tk.Frame(root, bg="#FFF4E6")
main_frame.pack(fill="both", expand=True, padx=15, pady=10)

# ---------------- LEFT MENU SECTION ----------------

left_frame = tk.Frame(main_frame, bg="#FFF4E6")
left_frame.pack(side="left", fill="both", expand=True)

tk.Label(
    left_frame,
    text="OUR DELICIOUS MENU",
    font=("Georgia", 19, "bold"),
    bg="#FFF4E6",
    fg="#713F12"
).pack(pady=8)

# Scrollable menu

container = tk.Frame(left_frame, bg="#FFF4E6")
container.pack(fill="both", expand=True)

canvas = tk.Canvas(
    container,
    bg="#FFF4E6",
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    container,
    orient="vertical",
    command=canvas.yview
)

menu_frame = tk.Frame(canvas, bg="#FFF4E6")

menu_window = canvas.create_window(
    (0, 0),
    window=menu_frame,
    anchor="nw"
)

canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

menu_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.bind(
    "<Configure>",
    lambda e: canvas.itemconfig(
        menu_window,
        width=e.width
    )
)

# ---------------- CART FUNCTIONS ----------------

def update_cart():

    cart_list.delete(0, tk.END)

    total = 0

    for item, quantity in cart.items():

        price = menu[item]
        amount = price * quantity
        total += amount

        cart_list.insert(
            tk.END,
            f"{item.title()}  |  {quantity} x Rs.{price} = Rs.{amount}"
        )

    total_label.config(
        text=f"TOTAL: Rs. {total}"
    )


def add_item(item):

    item = item.lower().strip()

    if item in menu:

        if item in cart:
            cart[item] += 1
        else:
            cart[item] = 1

        update_cart()


def get_selected_item():

    selection = cart_list.curselection()

    if not selection:
        messagebox.showwarning(
            "Select Item",
            "Please select an item from your cart."
        )
        return None

    return list(cart.keys())[selection[0]]


def increase_quantity():

    item = get_selected_item()

    if item:
        cart[item] += 1
        update_cart()


def decrease_quantity():

    item = get_selected_item()

    if item:
        cart[item] -= 1

        if cart[item] <= 0:
            del cart[item]

        update_cart()


def remove_item():

    item = get_selected_item()

    if item:
        del cart[item]
        update_cart()


def clear_cart():

    if not cart:
        messagebox.showinfo("Cart", "Your cart is already empty.")
        return

    if messagebox.askyesno("Clear Cart", "Remove all items?"):
        cart.clear()
        update_cart()


# ---------------- CREATE FOOD CARDS ----------------

for index, (item, price) in enumerate(menu.items()):

    row = index // 3
    column = index % 3

    menu_frame.grid_columnconfigure(
        column,
        weight=1
    )

    card = tk.Frame(
        menu_frame,
        bg="white",
        width=215,
        height=205,
        highlightbackground="#D6A77A",
        highlightthickness=1
    )

    card.grid(
        row=row,
        column=column,
        padx=8,
        pady=8,
        sticky="n"
    )

    card.pack_propagate(False)

  # LOAD IMAGE
    try:
        image = Image.open(f"C:/Users/HP/hotel_management_python/images/{item}.png")
        image = image.resize((150, 100))
        photo = ImageTk.PhotoImage(image)

        images.append(photo)

        tk.Label(
            card,
            image=photo,
            bg="white"
        ).pack(pady=5)

    except FileNotFoundError:
        tk.Label(
            card,
            text="Image unavailable",
            bg="white",
            fg="red"
        ).pack(pady=15)

    # Food name

    tk.Label(
        card,
        text=item.title(),
        font=("Arial", 11, "bold"),
        bg="white",
        fg="#713F12"
    ).pack(pady=3)

    # Price

    tk.Label(
        card,
        text=f"Rs. {price}",
        font=("Arial", 10),
        bg="white"
    ).pack()

    # Add to cart button

    tk.Button(
        card,
        text="ADD TO CART",
        bg="#713F12",
        fg="white",
        command=lambda x=item: add_item(x)
    ).pack(pady=5)


# ---------------- RIGHT CART SECTION ----------------

cart_frame = tk.Frame(
    main_frame,
    bg="white",
    width=380,
    highlightbackground="#D6A77A",
    highlightthickness=1
)

cart_frame.pack(
    side="right",
    fill="y",
    padx=(15, 0)
)

cart_frame.pack_propagate(False)

tk.Label(
    cart_frame,
    text="YOUR SHOPPING CART",
    font=("Georgia", 16, "bold"),
    bg="white",
    fg="#713F12"
).pack(pady=15)

# Cart list

cart_list = tk.Listbox(
    cart_frame,
    font=("Arial", 10),
    width=43,
    height=18
)

cart_list.pack(padx=10, pady=10, fill="x")

# Quantity buttons

quantity_frame = tk.Frame(cart_frame, bg="white")
quantity_frame.pack(pady=8)

tk.Button(
    quantity_frame,
    text="+",
    width=5,
    bg="#166534",
    fg="white",
    command=increase_quantity
).pack(side="left", padx=4)

tk.Button(
    quantity_frame,
    text="-",
    width=5,
    bg="#B7791F",
    fg="white",
    command=decrease_quantity
).pack(side="left", padx=4)

tk.Button(
    quantity_frame,
    text="Remove",
    bg="#B91C1C",
    fg="white",
    command=remove_item
).pack(side="left", padx=4)

# Total

total_label = tk.Label(
    cart_frame,
    text="TOTAL: Rs. 0",
    font=("Arial", 17, "bold"),
    bg="white",
    fg="#166534"
)

total_label.pack(pady=15)

# Clear cart

tk.Button(
    cart_frame,
    text="CLEAR CART",
    bg="#B91C1C",
    fg="white",
    width=20,
    command=clear_cart
).pack(pady=5)


# ---------------- GENERATE RECEIPT ----------------

def generate_receipt():

    if not cart:
        messagebox.showwarning(
            "Empty Cart",
            "Please add items before generating a bill."
        )
        return

    customer = customer_entry.get().strip()

    if not customer:
        customer = "Walk-in Customer"

    table = table_entry.get().strip()

    if not table:
        table = "Not specified"

    total = sum(
        menu[item] * quantity
        for item, quantity in cart.items()
    )

    receipt = """
================================
       KAPPI KULTURE & DOSA
================================

Customer: {}
Table: {}
Date: {}

--------------------------------
ITEM              QTY       PRICE
--------------------------------
""".format(
        customer,
        table,
        datetime.now().strftime("%d-%m-%Y %H:%M")
    )

    for item, quantity in cart.items():

        price = menu[item] * quantity

        receipt += (
            f"{item.title():18} "
            f"{quantity:<5} "
            f"Rs. {price}\n"
        )

    receipt += f"""
--------------------------------
TOTAL AMOUNT: Rs. {total}
--------------------------------

       THANK YOU FOR VISITING!
================================
"""

    # Save receipt

    os.makedirs("receipts", exist_ok=True)

    filename = datetime.now().strftime(
        "receipts/receipt_%Y%m%d_%H%M%S.txt"
    )

    with open(filename, "w", encoding="utf-8") as file:
        file.write(receipt)

    messagebox.showinfo(
        "Final Receipt",
        receipt + f"\nSaved at: {filename}"
    )


tk.Button(
    cart_frame,
    text="GENERATE RECEIPT",
    font=("Arial", 11, "bold"),
    bg="#166534",
    fg="white",
    width=20,
    pady=8,
    command=generate_receipt
).pack(pady=15)


# ---------------- RUN APPLICATION ----------------

root.mainloop()
