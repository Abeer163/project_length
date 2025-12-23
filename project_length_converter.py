import tkinter as tk

def convert_to_cm():
    try:
        inches = float(entry_inches.get())
        cm = inches * 2.54
        result_label.config(text=f"Length in cm: {cm:.2f}")
    except ValueError:
        result_label.config(text="Please enter a valid number")

root = tk.Tk()
root.title("Inches to Centimetres Converter")
root.geometry("300x200")

label_inches = tk.Label(root, text="Enter length in inches:")
label_inches.pack(pady=10)

entry_inches = tk.Entry(root)
entry_inches.pack(pady=5)

convert_button = tk.Button(root, text="Convert", command=convert_to_cm)
convert_button.pack(pady=10)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
