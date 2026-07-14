import customtkinter as ctk
from tkinter import messagebox
import pandas as pd
import pywhatkit
import datetime


class BulkMessagePage:

    def __init__(self, parent):
        self.parent = parent

    def show(self):

        ctk.CTkLabel(
            self.parent,
            text="Bulk WhatsApp Message",
            font=("Arial", 28, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(
            self.parent,
            text="CSV File should contain a column named 'Phone'"
        ).pack()

        self.message = ctk.CTkTextbox(
            self.parent,
            width=650,
            height=220
        )

        self.message.pack(pady=20)

        self.status = ctk.CTkLabel(
            self.parent,
            text="Ready",
            text_color="green"
        )

        self.status.pack(pady=10)

        ctk.CTkButton(
            self.parent,
            text="Send Bulk Message",
            width=220,
            command=self.bulk_send
        ).pack(pady=20)

    def bulk_send(self):

        msg = self.message.get(
            "1.0",
            "end"
        ).strip()

        if msg == "":
            messagebox.showerror(
                "Error",
                "Please Enter Message"
            )
            return

        try:

            df = pd.read_csv("contacts.csv")

            total = 0

            for phone in df["Phone"]:

                now = datetime.datetime.now()

                minute = now.minute + 2
                hour = now.hour

                if minute >= 60:
                    minute -= 60
                    hour += 1

                if hour >= 24:
                    hour = 0

                pywhatkit.sendwhatmsg(
                    str(phone),
                    msg,
                    hour,
                    minute,
                    wait_time=15,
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

                total += 1

            self.status.configure(
                text="Completed",
                text_color="green"
            )

            messagebox.showinfo(
                "Success",
                f"{total} Messages Scheduled Successfully."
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