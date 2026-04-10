import tkinter as tk
from tkinter import messagebox
from tkinter import *

class GymManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gym Management System")
        self.root.geometry("800x400")

        # Sample image paths, replace with actual image paths if available
        self.logo = tk.PhotoImage(file="pngegg (1).png")
        self.s_label = tk.Label(image=self.logo)
        self.s_label.place(relheight=1,relwidth=1)

        self.members = []

        self.create_widgets()

    def create_widgets(self):

        # Member Form
        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()
        self.gender_var = tk.StringVar()
        self.contact_var = tk.StringVar()

        form_frame = tk.Frame(self.root)
        form_frame.pack(anchor="nw",pady=20,padx=89)

        tk.Label(form_frame, text="Name:",font=("Geogia",12)).grid(row=0, column=0, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.name_var,font=("Geogia",12)).grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Age:",font=("Geogia",12)).grid(row=1, column=0, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.age_var,font=("Geogia",12)).grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Gender:",font=("Geogia",12)).grid(row=2, column=0, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.gender_var,font=("Geogia",12)).grid(row=2, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Contact:",font=("Geogia",12)).grid(row=3, column=0, padx=5, pady=5)
        tk.Entry(form_frame, textvariable=self.contact_var,font=("Geogia",12)).grid(row=3, column=1, padx=5, pady=5)

        add_button = tk.Button(form_frame, text="Add Member", command=self.add_member,bg="yellow",activebackground="red")
        add_button.grid(row=4, columnspan=2, pady=10)

        # Member List
        self.member_listbox = tk.Listbox(self.root,width=80,height=25)
        self.member_listbox.pack(anchor="nw",pady=20,fill=None)

        remove_button = tk.Button(self.root, text="Remove Selected Member", command=self.remove_member,bg="red",activebackground="red")
        remove_button.pack(side=LEFT,padx=90)

    

    def add_member(self):
        name = self.name_var.get()
        age = self.age_var.get()
        gender = self.gender_var.get()
        contact = self.contact_var.get()

        if name and age and gender and contact:
            member_info = f"{name} | {age} | {gender} | {contact}"
            self.members.append(member_info)
            self.member_listbox.insert(tk.END, member_info)

            self.name_var.set("")
            self.age_var.set("")
            self.gender_var.set("")
            self.contact_var.set("")
        else:
            messagebox.showwarning("Input Error", "Please fill all fields")

    def remove_member(self):
        selected_index = self.member_listbox.curselection()
        if selected_index:
            self.member_listbox.delete(selected_index)
            del self.members[selected_index[0]]
        else:
            messagebox.showwarning("Selection Error", "Please select a member to remove")


root = tk.Tk()
app = GymManagementApp(root)
root.mainloop()