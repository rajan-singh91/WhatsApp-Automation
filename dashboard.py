import customtkinter as ctk

from send_message import SendMessagePage
from bulk_message import BulkMessagePage
from schedule import SchedulePage
from history import HistoryPage
from settings import SettingsPage
from csv_import import CSVImporter


class Dashboard:

    def __init__(self):

        self.app = ctk.CTk()
        self.app.title("WhatsApp Automation Pro")
        self.app.geometry("1200x700")
        self.app.resizable(False, False)

        self.sidebar = ctk.CTkFrame(self.app, width=220)
        self.sidebar.pack(side="left", fill="y")

        self.main = ctk.CTkFrame(self.app)
        self.main.pack(side="right", fill="both", expand=True)

        self.create_sidebar()

        self.home()

    # ---------------- Sidebar ---------------- #

    def create_sidebar(self):

        ctk.CTkLabel(
            self.sidebar,
            text="WhatsApp\nAutomation",
            font=("Arial", 28, "bold")
        ).pack(pady=25)

        ctk.CTkButton(
            self.sidebar,
            text="🏠 Dashboard",
            width=180,
            command=self.home
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="📤 Send Message",
            width=180,
            command=self.send_page
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="👥 Bulk Message",
            width=180,
            command=self.bulk_page
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="⏰ Schedule",
            width=180,
            command=self.schedule_page
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="📜 History",
            width=180,
            command=self.history_page
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="⚙ Settings",
            width=180,
            command=self.settings_page
        ).pack(pady=8)

        ctk.CTkButton(
            self.sidebar,
            text="📂 Import CSV",
            width=180,
            command=self.import_csv
        ).pack(pady=8)


        ctk.CTkButton(
            self.sidebar,
            text="Exit",
            fg_color="red",
            width=180,
            command=self.app.destroy
        ).pack(side="bottom", pady=20)


    # ---------------- Utility ---------------- #

    def clear(self):

        for widget in self.main.winfo_children():
            widget.destroy()

    # ---------------- Home ---------------- #

    def home(self):

        self.clear()

        ctk.CTkLabel(
            self.main,
            text="WhatsApp Automation Dashboard",
            font=("Arial", 30, "bold")
        ).pack(pady=40)

        card = ctk.CTkFrame(self.main)

        card.pack(pady=20)

        ctk.CTkLabel(
            card,
            text="Welcome",
            font=("Arial", 24, "bold")
        ).pack(padx=40, pady=20)

        ctk.CTkLabel(
            card,
            text="Use the left menu to access all features.",
            font=("Arial", 18)
        ).pack(pady=10)

    # ---------------- Navigation ---------------- #

    def send_page(self):

        self.clear()

        page = SendMessagePage(self.main)

        page.show()

    def bulk_page(self):

        self.clear()

        page = BulkMessagePage(self.main)

        page.show()

    def schedule_page(self):

        self.clear()

        page = SchedulePage(self.main)

        page.show()

    def history_page(self):

        self.clear()

        page = HistoryPage(self.main)

        page.show()

    def settings_page(self):

        self.clear()

        page = SettingsPage(self.main)

        page.show()

    
    def import_csv(self):

        importer = CSVImporter()

        contacts = importer.load_contacts()

        if contacts:
            print("Contacts Imported:", contacts)

    def run(self):

        self.app.mainloop() 