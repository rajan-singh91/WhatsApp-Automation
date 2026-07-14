import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class LoginWindow:

    def __init__(self):

        self.app = ctk.CTk()
        self.app.title("WhatsApp Automation Pro - Login")
        self.app.geometry("500x500")
        self.app.resizable(False, False)

        self.create_widgets()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self.app,
            text="WhatsApp Automation",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=40)

        subtitle = ctk.CTkLabel(
            self.app,
            text="Login",
            font=("Arial", 20)
        )
        subtitle.pack(pady=10)

        self.username = ctk.CTkEntry(
            self.app,
            width=300,
            placeholder_text="Username"
        )
        self.username.pack(pady=15)

        self.password = ctk.CTkEntry(
            self.app,
            width=300,
            placeholder_text="Password",
            show="*"
        )
        self.password.pack(pady=15)

        login_btn = ctk.CTkButton(
            self.app,
            text="Login",
            width=250,
            height=40,
            command=self.login
        )
        login_btn.pack(pady=30)

        exit_btn = ctk.CTkButton(
            self.app,
            text="Exit",
            fg_color="red",
            width=250,
            command=self.app.destroy
        )
        exit_btn.pack()

    def login(self):

        user = self.username.get().strip()
        password = self.password.get().strip()

        if user == "" or password == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        if user == "admin" and password == "1234":

            messagebox.showinfo("Success", "Login Successful")

            self.app.destroy()

            from dashboard import Dashboard

            dashboard = Dashboard()
            dashboard.run()

        else:

            messagebox.showerror(
                "Login Failed",
                "Invalid Username or Password"
            )

    def run(self):
        self.app.mainloop()