import customtkinter as ctk
from tkinter import messagebox
import pywhatkit
import datetime


class SendMessagePage:

    def __init__(self, parent):

        self.parent = parent

    def show(self):

        title = ctk.CTkLabel(
            self.parent,
            text="Send WhatsApp Message",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        phone_label = ctk.CTkLabel(
            self.parent,
            text="Phone Number (+91XXXXXXXXXX)"
        )
        phone_label.pack(pady=5)

        self.phone = ctk.CTkEntry(
            self.parent,
            width=350,
            placeholder_text="+919876543210"
        )
        self.phone.pack(pady=10)

        message_label = ctk.CTkLabel(
            self.parent,
            text="Message"
        )
        message_label.pack()

        self.message = ctk.CTkTextbox(
            self.parent,
            width=650,
            height=220
        )
        self.message.pack(pady=15)

        self.status = ctk.CTkLabel(
            self.parent,
            text="Ready",
            text_color="green",
            font=("Arial",16)
        )
        self.status.pack()

        send_btn = ctk.CTkButton(
            self.parent,
            text="📤 Send Message",
            width=220,
            height=40,
            command=self.send_message
        )
        send_btn.pack(pady=20)

    def send_message(self):

        phone = self.phone.get().strip()
        msg = self.message.get("1.0", "end").strip()

        if phone == "" or msg == "":
            messagebox.showerror(
                "Error",
                "Please Fill All Fields"
            )
            return

        if not phone.startswith("+"):
            messagebox.showerror(
                "Error",
                "Phone number must start with country code.\nExample: +919876543210"
            )
            return

        try:

            self.status.configure(
                text="Opening WhatsApp...",
                text_color="orange"
            )

            now = datetime.datetime.now()

            minute = now.minute + 1
            hour = now.hour

            if minute >= 60:
                minute -= 60
                hour += 1

            if hour >= 24:
                hour = 0

            pywhatkit.sendwhatmsg(
                phone,
                msg,
                hour,
                minute,
                wait_time=8,
                tab_close=False,
                close_time=3
            )

            with open(
                "history.txt",
                "a",
                encoding="utf-8"
            ) as file:

                file.write(
                    f"{datetime.datetime.now()} | {phone} | {msg}\n"
                )

            self.status.configure(
                text="Message Scheduled Successfully",
                text_color="green"
            )

            messagebox.showinfo(
                "Success",
                "WhatsApp Message Scheduled Successfully."
            )

        except Exception as e:

            self.status.configure(
                text="Failed",
                text_color="red"
            )

            messagebox.showerror(
                "Error",
                str(e)
            )