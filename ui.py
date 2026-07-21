import customtkinter as ctk
from tkinter import filedialog
from search_engine import search_images


class DocumentFinderApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("Document Finder")
        self.geometry("900x650")

        self.folder = ""

        title = ctk.CTkLabel(
            self,
            text="Пошук тексту на фотографіях",
            font=("Segoe UI", 26, "bold")
        )
        title.pack(pady=20)

        self.folder_label = ctk.CTkLabel(
            self,
            text="Папку не вибрано"
        )
        self.folder_label.pack(pady=5)

        ctk.CTkButton(
            self,
            text="📂 Обрати папку",
            command=self.choose_folder,
            width=250
        ).pack(pady=10)

        ctk.CTkLabel(
            self,
            text="Текст для пошуку:"
        ).pack()

        self.search_entry = ctk.CTkEntry(
            self,
            width=400,
            placeholder_text="Наприклад: наказ"
        )
        self.search_entry.pack(pady=10)

        self.progress = ctk.CTkProgressBar(
            self,
            width=500
        )
        self.progress.pack(pady=20)
        self.progress.set(0)

        self.log = ctk.CTkTextbox(
            self,
            width=700,
            height=220
        )
        self.log.pack(pady=15)

        ctk.CTkButton(
            self,
            text="🔍 Почати пошук",
            command=self.start_search,
            width=250,
            height=40
        ).pack(pady=10)

    def choose_folder(self):
        folder = filedialog.askdirectory()

        if folder:
            self.folder = folder
            self.folder_label.configure(text=folder)

    def start_search(self):

        if self.folder == "":
            self.log.insert("end", "❌ Спочатку виберіть папку\n")
            return

        search_text = self.search_entry.get().strip()

        if search_text == "":
            self.log.insert("end", "❌ Введіть текст для пошуку\n")
            return

        self.log.delete("1.0", "end")
        self.progress.set(0)

        self.log.insert("end", "🔍 Починаю пошук...\n\n")

        found = search_images(self.folder, search_text)

        if len(found) == 0:
            self.log.insert("end", "❌ Нічого не знайдено.")
        else:
            self.log.insert(
                "end",
                f"✅ Знайдено {len(found)} фотографій:\n\n"
            )

            for image in found:
                self.log.insert("end", image + "\n")

        self.progress.set(1)