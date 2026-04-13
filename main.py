import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class HotelSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("BlueWave Hotel System")
        self.root.geometry("800x500")

        # Room Data
        self.rooms = {i: None for i in range(101, 111)}
        self.revenue = 0

        self.create_dashboard()

    def create_dashboard(self):
        self.clear_screen()

        title = ctk.CTkLabel(self.root, text="Hotel Dashboard", font=("Arial", 24))
        title.pack(pady=10)

        # Room Status
        frame = ctk.CTkFrame(self.root)
        frame.pack(pady=10)

        for room, data in self.rooms.items():
            status = "Available" if data is None else "Booked"
            color = "green" if data is None else "red"
            btn = ctk.CTkButton(frame, text=f"Room {room}\n{status}", fg_color=color)
            btn.pack(side="left", padx=5, pady=5)

        # Buttons
        ctk.CTkButton(self.root, text="Book Room", command=self.book_screen).pack(pady=5)
        ctk.CTkButton(self.root, text="Cancel Booking", command=self.cancel_screen).pack(pady=5)
        ctk.CTkButton(self.root, text="Search Booking", command=self.search_screen).pack(pady=5)
        ctk.CTkButton(self.root, text="View Bookings", command=self.view_bookings).pack(pady=5)
        ctk.CTkButton(self.root, text=f"Revenue: ₹{self.revenue}").pack(pady=5)

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------------- BOOK ROOM ----------------
    def book_screen(self):
        self.clear_screen()

        ctk.CTkLabel(self.root, text="Book Room", font=("Arial", 20)).pack(pady=10)

        name_entry = ctk.CTkEntry(self.root, placeholder_text="Customer Name")
        name_entry.pack(pady=5)

        room_entry = ctk.CTkEntry(self.root, placeholder_text="Room Number")
        room_entry.pack(pady=5)

        days_entry = ctk.CTkEntry(self.root, placeholder_text="Days")
        days_entry.pack(pady=5)

        def book():
            name = name_entry.get()
            room = int(room_entry.get())
            days = int(days_entry.get())

            if self.rooms.get(room) is None:
                amount = days * 1000
                self.rooms[room] = (name, days, amount)
                self.revenue += amount

                messagebox.showinfo("Success", f"Booked!\nAmount: ₹{amount}")
                self.create_dashboard()
            else:
                messagebox.showerror("Error", "Room already booked!")

        ctk.CTkButton(self.root, text="Confirm Booking", command=book).pack(pady=10)
        ctk.CTkButton(self.root, text="Back", command=self.create_dashboard).pack()

    # ---------------- CANCEL ----------------
    def cancel_screen(self):
        self.clear_screen()

        ctk.CTkLabel(self.root, text="Cancel Booking", font=("Arial", 20)).pack(pady=10)

        room_entry = ctk.CTkEntry(self.root, placeholder_text="Room Number")
        room_entry.pack(pady=5)

        def cancel():
            room = int(room_entry.get())

            if self.rooms.get(room):
                self.rooms[room] = None
                messagebox.showinfo("Cancelled", "Booking Cancelled")
                self.create_dashboard()
            else:
                messagebox.showerror("Error", "Room already empty")

        ctk.CTkButton(self.root, text="Cancel", command=cancel).pack(pady=10)
        ctk.CTkButton(self.root, text="Back", command=self.create_dashboard).pack()

    # ---------------- SEARCH ----------------
    def search_screen(self):
        self.clear_screen()

        ctk.CTkLabel(self.root, text="Search Booking", font=("Arial", 20)).pack(pady=10)

        search_entry = ctk.CTkEntry(self.root, placeholder_text="Enter Name or Room")
        search_entry.pack(pady=5)

        def search():
            query = search_entry.get()

            for room, data in self.rooms.items():
                if data:
                    name, days, amount = data
                    if query == str(room) or query.lower() == name.lower():
                        messagebox.showinfo("Found",
                                            f"Room: {room}\nName: {name}\nDays: {days}\nAmount: ₹{amount}")
                        return

            messagebox.showerror("Not Found", "No booking found")

        ctk.CTkButton(self.root, text="Search", command=search).pack(pady=10)
        ctk.CTkButton(self.root, text="Back", command=self.create_dashboard).pack()

    # ---------------- VIEW BOOKINGS ----------------
    def view_bookings(self):
        self.clear_screen()

        ctk.CTkLabel(self.root, text="All Bookings", font=("Arial", 20)).pack(pady=10)

        for room, data in self.rooms.items():
            if data:
                name, days, amount = data
                ctk.CTkLabel(self.root,
                             text=f"Room {room} - {name} - {days} days - ₹{amount}").pack()

        ctk.CTkButton(self.root, text="Back", command=self.create_dashboard).pack(pady=10)


# Run App
root = ctk.CTk()
app = HotelSystem(root)
root.mainloop()