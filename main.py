import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkmacosx import Button
all_items = []

#creating a product catalog
product_catalog = {
    "Apple(1kg)": 3,
    "Bannana(1kg)": 5,
    "Milk(1L)": 3,
    "Orange(1kg)": 4,
    "Grapes(1kg)": 6,
    "Mango(1kg)": 8,
    "Potato(1kg)": 2,
    "Tomato(1kg)": 2.5,
    "Onion(1kg)": 2.2,
    "Carrot(1kg)": 3,
    "Chicken(1kg)": 10,
    "Beef(1kg)": 12,
    "Rice(5kg)": 7,
    "Wheat_flour(5kg)": 6.5,
    "Sugar(1kg)": 2,
    "Salt(1kg)": 1,
    "Eggs(12pcs)": 4,
    "Oil(1L)": 5
}
#clears all items
def clear_all():
    if not all_items:
        return

    if not messagebox.askyesno("Confirm", "Clear entire invoice?"):
        return

    all_items.clear()
    invoice_table.delete(*invoice_table.get_children())
    total_label.config(text="Grand Total: $0.00")



#deletes the last item entered
def delete_item():
    if not all_items:
        messagebox.showwarning("Empty", "No items to delete")
        return

    all_items.pop()

    rows = invoice_table.get_children()
    if rows:
        invoice_table.delete(rows[-1])

    update_ui()







#inserts a price, in the price entry box, when a product is selected
def on_product_select(event):
    selected_product = product_dropdown.get()
    if selected_product in product_catalog:
        price = product_catalog[selected_product]
        price_entry.delete( 0 ,tk.END)
        price_entry.insert(0,f"{price:.2f}")

#adds all information to the invoice table
def add_item(event=None):
    try:
        name = product_dropdown.get()
        q = int(qty_entry.get())
        p = float(price_entry.get())
        t = q * p
        
        if not name:
            messagebox.showwarning("Error", "Please enter an item name")
            return

        all_items.append({"name": name, "qty": q, "price": p, "total": t})
        invoice_table.insert("", tk.END, values=(name, q, f"${p:.2f}", f"${t:.2f}","","",""))
        
        update_ui()
        
        # Clear entries
        product_dropdown.set("")
        qty_entry.delete(0, tk.END)
        price_entry.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Error", "Quantity must be a number and Price must be a decimal")


#to update tax and discount
def update_ui():
    grand_total = sum(item['total'] for item in all_items)
    try:
        discount=float(discount_entry.get())
    except:
        discount=0
    try:
        tax=float(tax_entry.get())
    except:
        tax=0
    discount_amount= grand_total * (discount/100)
    taxable_amount=grand_total-discount_amount
    tax_amount=taxable_amount*(tax/100)
    final_total=tax_amount+taxable_amount

    total_label.config(text=f"Grand Total: ${final_total:.2f}")

    rows = invoice_table.get_children()
    if rows:
        last_row=rows[-1]
        invoice_table.set(last_row, "5", f"${discount_amount:.2f}")
        invoice_table.set(last_row, "6", f"${tax_amount:.2f}")
        invoice_table.set(last_row, "7", f"${final_total:.2f}")

#saves the invoice table as a file in local memory
def save_invoice(event=None):
    if not all_items:
        messagebox.showwarning("Empty", "No items to save!")
        return
    file_path = filedialog.asksaveasfilename(defaultextension=".txt")
    if file_path:
        with open(file_path, "w") as f:
            f.write("INVOICE\n" + "="*20 + "\n")
            for item in all_items:
                f.write(f"{item['name']} | Qty: {item['qty']} | Total: ${item['total']:.2f}\n")
            f.write("="*20 + f"\nFINAL TOTAL: ${sum(item['total'] for item in all_items):.2f}")
        messagebox.showinfo("Success", "Invoice downloaded!")

#creating the window
window = tk.Tk()
window.title("Invoice Generator")
window.geometry("800x1000")
window.configure(bg="white")

#creating widgets



logo_img = tk.PhotoImage(file="b.png")
logo_label=tk.Label(window,image=logo_img,bg="white")
logo_label.pack(side="top", padx=3)

tk.Label(window,text="Bhavya's Mart",font=("Arial", 20, "bold")).pack(side = "top")

input_frame = tk.Frame(window, bg="white")
input_frame.pack(pady=3)


tk.Label(input_frame, text="Item Name:", bg="white", fg="black", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=10, pady=5, sticky="e")

product_dropdown = ttk.Combobox(input_frame, values= list(product_catalog.keys()), state="readonly")
product_dropdown.grid(row = 0, column=1, pady = 2)
product_dropdown.bind("<<ComboboxSelected>>", on_product_select)

tk.Label(input_frame, text="Quantity:", bg="white", fg="black", font=("Arial", 12, "bold")).grid(row=1, column=0, padx=10, pady=5, sticky="e")
qty_entry = tk.Entry(input_frame, highlightbackground="white", width=20)
qty_entry.grid(row=1, column=1, pady=4)

tk.Label(input_frame, text="Price per Item:", bg="white", fg="black", font=("Arial", 12, "bold")).grid(row=2, column=0, padx=10, pady=5, sticky="e")
price_entry = tk.Entry(input_frame, highlightbackground="white", width=20)
price_entry.grid(row=2, column=1, pady=4)

tk.Label(input_frame, text="Discount (%)", bg="white", fg="black", font=("Arial", 12, "bold")).grid(row=3, column=0, padx=10, pady=5, sticky="e")
discount_entry = tk.Entry(input_frame, width=20)
discount_entry.grid(row=3, column=1, pady=4)
discount_entry.bind("<KeyRelease>", lambda e: update_ui())

tk.Label(input_frame, text="Tax (%)", bg="white", fg="black", font=("Arial", 12, "bold")).grid(row=4, column=0, padx=10, pady=5, sticky="e")
tax_entry = tk.Entry(input_frame, width=20)
tax_entry.grid(row=4, column=1, pady=4)
tax_entry.bind("<KeyRelease>", lambda e: update_ui())

add_btn = tk.Label(window, text="ADD ITEM", bg="#27ae60", fg="white", 
                   font=("Arial", 12, "bold"), width=25, height=2, cursor="pointinghand")
add_btn.pack(pady=4)
add_btn.bind("<Button-1>", add_item)

btn_frame = tk.Frame(window, bg="white")
btn_frame.pack(pady=4)

delete_btn = Button(btn_frame, text="Delete Last",command=delete_item,fg = "red",bg = "pink" ,
                   font=("Arial", 12, "bold"), width=100, height=50, cursor="pointinghand")
delete_btn.grid(row=0, column=0, padx=10)

clear_btn = Button(btn_frame, text="Delete All",command=clear_all,fg = "red",bg = "pink", 
                   font=("Arial", 12, "bold"), width=100, height=50, cursor="pointinghand")
clear_btn.grid(row=0, column=1, padx=10)

#creating invoice table

invoice_table = ttk.Treeview(window, columns=("1", "2", "3", "4","5","6","7"), show="headings")
invoice_table.heading("1", text="Item")
invoice_table.heading("2", text="Qty")
invoice_table.heading("3", text="Price")
invoice_table.heading("4", text="Total")
invoice_table.heading("5", text="Discount")
invoice_table.heading("6", text="Tax")
invoice_table.heading("7", text="Grand Total")
invoice_table.column("1", width=150)
invoice_table.column("2", width=60)
invoice_table.column("3", width=80)
invoice_table.column("4", width=80)
invoice_table.column("5", width=80)
invoice_table.column("6", width=80)
invoice_table.column("7", width=80)
invoice_table.pack(pady=5, padx=20)


total_label = tk.Label(window, text="Grand Total: $0.00", font=("Arial", 20, "bold"), bg="white", fg="black")
total_label.pack(pady=4)
#creating save btn to download invoice
save_btn = tk.Label(window, text="DOWNLOAD INVOICE", bg="#2980b9", fg="white", 
                    font=("Arial", 12, "bold"), width=25, height=2, cursor="pointinghand")
save_btn.pack(pady=2)
save_btn.bind("<Button-1>", save_invoice)

window.mainloop()