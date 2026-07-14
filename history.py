import customtkinter as ctk
import os


class HistoryPage:

    def __init__(self, parent):

        self.parent = parent

    def show(self):

        ctk.CTkLabel(
            self.parent,
            text="Message History",
            font=("Arial", 28, "bold")
        ).pack(pady=20)

        self.history_box = ctk.CTkTextbox(
            self.parent,
            width=850,
            height=450
        )

        self.history_box.pack(pady=20)

        self.load_history()

    def load_history(self):

        self.history_box.delete("1.0", "end")

        if not os.path.exists("history.txt"):

            self.history_box.insert(
                "end",
                "No History Found."
            )

            return

        with open(
            "history.txt",
            "r",
            encoding="utf-8"
        ) as file:

            data = file.read()

        if data.strip() == "":

            self.history_box.insert(
                "end",
                "No History Available."
            )

        else:

            self.history_box.insert(
                "end",
                data
            )

        self.history_box.configure(
            state="disabled"
        )