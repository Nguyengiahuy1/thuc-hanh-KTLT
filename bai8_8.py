print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
import tkinter as tk
from tkinter import messagebox

# Ham xu ly khi bam nut Click Me
def show_choice():
    choice = radio_var.get()
    if choice == 1:
        message = "Ban chon: First"
    elif choice == 2:
        message = "Ban chon: Second"
    elif choice == 3:
        message = "Ban chon: Third"
    else:
        message = "Ban chua chon gi"
    messagebox.showinfo("Thong bao", message)

# Tao cua so chinh
root = tk.Tk()
root.title("Form thong tin va Radio Button")

# ----- Phan a: Form nhap thong tin ca nhan -----
frame_info = tk.LabelFrame(root, text="Thong tin ca nhan")
frame_info.pack(padx=10, pady=10, fill="x")

# Ho ten
tk.Label(frame_info, text="Ho ten:").grid(row=0, column=0, sticky="w")
entry_name = tk.Entry(frame_info, width=40)
entry_name.grid(row=0, column=1, pady=2)

# Ngay thang nam sinh
tk.Label(frame_info, text="Ngay thang nam sinh:").grid(row=1, column=0, sticky="w")
entry_dob = tk.Entry(frame_info, width=40)
entry_dob.grid(row=1, column=1, pady=2)

# MSSV
tk.Label(frame_info, text="MSSV:").grid(row=2, column=0, sticky="w")
entry_mssv = tk.Entry(frame_info, width=40)
entry_mssv.grid(row=2, column=1, pady=2)

# Nganh hoc
tk.Label(frame_info, text="Nganh hoc:").grid(row=3, column=0, sticky="w")
entry_major = tk.Entry(frame_info, width=40)
entry_major.grid(row=3, column=1, pady=2)

# ----- Phan b: Radio button va nut Click Me -----
frame_radio = tk.LabelFrame(root, text="Lua chon")
frame_radio.pack(padx=10, pady=10, fill="x")

radio_var = tk.IntVar()

rb1 = tk.Radiobutton(frame_radio, text="First", variable=radio_var, value=1)
rb1.pack(side="left", padx=5, pady=5)

rb2 = tk.Radiobutton(frame_radio, text="Second", variable=radio_var, value=2)
rb2.pack(side="left", padx=5, pady=5)

rb3 = tk.Radiobutton(frame_radio, text="Third", variable=radio_var, value=3)
rb3.pack(side="left", padx=5, pady=5)

btn_click = tk.Button(frame_radio, text="Click Me", command=show_choice)
btn_click.pack(side="left", padx=10)

root.mainloop()
