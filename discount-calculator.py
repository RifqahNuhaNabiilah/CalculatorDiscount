import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# Function
def calculate_discount():
    try:
        price = float(entry_price.get())
        discount = float(entry_discount.get())
        quantity = int(entry_quantity.get())

        total_before = price * quantity
        discount_amount = total_before * (discount / 100)
        total_after = total_before - discount_amount

        label_result.config(
            text=f"Total Before Discount : Rp. {total_before:,.2f}\n"
                 f"Discount              : Rp. {discount_amount:,.2f}\n"
                 f"Total After Discount  : Rp. {total_after:,.2f}",
            fg="#9a4d62",  
            font=("Arial", 12, "bold"),
            justify="center",
            bg="#f8f0f2"  
        )
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for price, discount, and quantity!")

window = tk.Tk()
window.title("Discount Calculator")
window.geometry("480x450")
window.resizable(False, False)

canvas = tk.Canvas(window, width=500, height=450, highlightthickness=0)
canvas.pack(fill="both", expand=True)
start_color = (255, 182, 193)  
end_color = (154, 77, 98)      
height = 450
width = 500

def rgb_to_hex(rgb):
    return f'#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}'

for i in range(height):
    r = int(start_color[0] + (end_color[0]-start_color[0])*i/height)
    g = int(start_color[1] + (end_color[1]-start_color[1])*i/height)
    b = int(start_color[2] + (end_color[2]-start_color[2])*i/height)
    canvas.create_line(0, i, width, i, fill=rgb_to_hex((r,g,b)))

# Main Frame
frame_main = tk.Frame(window, bg="#f8f0f2")  
frame_main.place(relx=0.5, rely=0.5, anchor="center")

# Eentry Price Section
tk.Label(frame_main, text="Unit Price (Rp):", font=("Arial", 12), bg="#f8f0f2").pack(pady=(20,5))
entry_price = tk.Entry(frame_main, font=("Arial", 12), width=25, bg="#ffffff")
entry_price.pack(pady=5)

# Entry Discount Section
tk.Label(frame_main, text="Discount (%):", font=("Arial", 12), bg="#f8f0f2").pack(pady=5)
entry_discount = tk.Entry(frame_main, font=("Arial", 12), width=25, bg="#ffffff")
entry_discount.pack(pady=5)

# Entry Quantity Section
tk.Label(frame_main, text="Quantity:", font=("Arial", 12), bg="#f8f0f2").pack(pady=5)
entry_quantity = tk.Entry(frame_main, font=("Arial", 12), width=25, bg="#ffffff")
entry_quantity.pack(pady=5)

# Button
style = ttk.Style()
style.theme_use('clam')
style.configure('Custom.TButton',
                background="#c7547f",  
                foreground="white",
                font=("Arial", 12, "bold"),
                padding=10)

frame_button = tk.Frame(frame_main, bg="#f8f0f2", bd=0)
frame_button.pack(pady=20)
button_calculate = ttk.Button(frame_button, text="Calculate Total", style='Custom.TButton', command=calculate_discount)
button_calculate.pack()

# Result
label_result = tk.Label(frame_main, text="Total After Discount: Rp. 0.00", font=("Arial", 12, "bold"),
                        fg="#9a4d62", bg="#f8f0f2")
label_result.pack(pady=10)

window.mainloop()
