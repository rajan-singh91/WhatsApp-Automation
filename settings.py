import customtkinter as ctk


class SettingsPage:

    def __init__(self, parent):

        self.parent = parent

    def show(self):

        ctk.CTkLabel(
            self.parent,
            text="Settings",
            font=("Arial", 28, "bold")
        ).pack(pady=30)

        ctk.CTkButton(
            self.parent,
            text="🌙 Dark Mode",
            width=250,
            command=self.dark_mode
        ).pack(pady=15)

        ctk.CTkButton(
            self.parent,
            text="☀ Light Mode",
            width=250,
            command=self.light_mode
        ).pack(pady=15)

    def dark_mode(self):

        ctk.set_appearance_mode("dark")

    def light_mode(self):

        ctk.set_appearance_mode("light")