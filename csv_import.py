import pandas as pd
from tkinter import messagebox


class CSVImporter:

    def __init__(self):

        self.contacts = []

    def load_contacts(self, filename="contacts.csv"):

        try:

            df = pd.read_csv(filename)

            if "Phone" not in df.columns:
                messagebox.showerror(
                    "Error",
                    "CSV file must contain a 'Phone' column."
                )
                return []

            self.contacts = df["Phone"].astype(str).tolist()

            messagebox.showinfo(
                "Success",
                f"{len(self.contacts)} contacts imported successfully."
            )

            return self.contacts

        except FileNotFoundError:

            messagebox.showerror(
                "Error",
                f"{filename} not found."
            )

            return []

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

            return []