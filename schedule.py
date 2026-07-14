import customtkinter as ctk
from tkinter import messagebox
import pywhatkit
import datetime


class SchedulePage:

    def __init__(self, parent):

        self.parent = parent

    def show(self):

        ctk.CTkLabel(
            self.parent,
            text="Schedule WhatsApp Message",
            font=("Arial", 28, "bold")
        ).pack(pady=20)

        ctk.CTkLabel(
            self.parent,
            text="Phone Number (+91XXXXXXXXXX)"
        ).pack()

        self.phone = ctk.CTkEntry(
            self.parent,
            width=350,
            placeholder_text="+919876543210"
        )
        self.phone.pack(pady=10)

        ctk.CTkLabel(
            self.parent,
            text="Message"
        ).pack()

        self.message = ctk.CTkTextbox(
            self.parent,
            width=650,
            height=180
        )
        self.message.pack(pady=15)

        frame = ctk.CTkFrame(self.parent)
        frame.pack(pady=10)

        ctk.CTkLabel(
            frame,
            text="Hour"
        ).grid(row=0, column=0, padx=10)

        self.hour = ctk.CTkEntry(
            frame,
            width=80
        )
        self.hour.grid(row=1, column=0)

        ctk.CTkLabel(
            frame,
            text="Minute"
        ).grid(row=0, column=1, padx=10)

        self.minute = ctk.CTkEntry(
            frame,
            width=80
        )
        self.minute.grid(row=1, column=1)

        self.status = ctk.CTkLabel(
            self.parent,
            text="Ready",
            text_color="green"
        )
        self.status.pack(pady=10)

        ctk.CTkButton(
            self.parent,
            text="Schedule Message",
            width=220,
            command=self.schedule_message
        ).pack(pady=20)

    def schedule_message(self):

        phone = self.phone.get().strip()
        msg = self.message.get("1.0", "end").strip()

        if phone == "" or msg == "":
            messagebox.showerror(
                "Error",
                "Please Fill All Fields"
            )
            return

        try:

            hour = int(self.hour.get())
            minute = int(self.minute.get())

            self.status.configure(
                text="Scheduling...",
                text_color="orange"
            )

            pywhatkit.sendwhatmsg(
                phone,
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

            self.status.configure(
                text="Scheduled",
                text_color="green"
            )

            messagebox.showinfo(
                "Success",
                "Message Scheduled Successfully"
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Hour and Minute must be numbers."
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