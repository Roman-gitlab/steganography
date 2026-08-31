import os
import customtkinter as ctk
from tkinter import filedialog, messagebox
import core

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class StegoApp(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("Steganography")
        self.geometry("540x300")
        self.resizable(False, False)


        self.switcher = ctk.CTkSegmentedButton(self, values=["Encode", "Decode"], command=self.switch_tab, height=32,)
        self.switcher.set("Encode")
        self.switcher.pack(fill="x", padx=15, pady=6)

        self.enc_img = ctk.StringVar()
        self.enc_sec = ctk.StringVar()
        self.dec_img = ctk.StringVar()
        self.tabs = {}

        self.build_tab("Encode", self.enc_img, self.enc_sec, self.run_encode)
        self.build_tab("Decode", self.dec_img, None, self.run_decode)
        self.tabs["Encode"].pack(fill="both", expand=True, padx=15, pady=8)

    def switch_tab(self, name):
        for tab_name, frame in self.tabs.items():
            frame.pack(fill="both", expand=True, padx=15, pady=8) if tab_name == name else frame.pack_forget()
            

    def build_tab(self, name, var1, var2, command):
        tab = self.tabs[name] = ctk.CTkFrame(self, corner_radius=10)

        self.create_picker(tab, "Image:", var1, [("Images", "*.png;*.jpg;*.jpeg")])

        if var2 is not None:
            self.create_picker(tab, "Secret file:", var2, [("All files", "*.*")])

        ctk.CTkButton(tab, text="Execute", fg_color="#2EA043", hover_color="#238636", height=40, command=command).pack(fill="x", padx=15, pady=25)

    def create_picker(self, parent, text, var, ftypes):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", padx=15, pady=10)

        ctk.CTkLabel(frame, text=text, font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 4))

        row = ctk.CTkFrame(frame, fg_color="transparent")
        row.pack(fill="x")

        ctk.CTkEntry(row, textvariable=var, placeholder_text="Select a file").pack(side="left", fill="x", expand=True, padx=(0, 8))

        ctk.CTkButton(row, text="Browse", width=80, command=lambda: var.set(filedialog.askopenfilename(filetypes=ftypes))).pack(side="right")

    def run_encode(self):
        if not self.enc_img.get() or not self.enc_sec.get():
            return messagebox.showwarning("Warning", "Please select both files!")
        out = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG", "*.png")])

        if out:
            try:
                core.encode(self.enc_img.get(), self.enc_sec.get(), out)
                messagebox.showinfo(
                    "Success", f"Saved to:\n{os.path.basename(out)}"
                )
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def run_decode(self):
        if not self.dec_img.get():
            return messagebox.showwarning("Warning", "Please select an image!")
        out = filedialog.asksaveasfilename(defaultextension=".*", filetypes=[("All files", "*.*")])

        if out:
            try:
                core.decode(self.dec_img.get(), out)
                messagebox.showinfo("Success", f"File restored to:\n{os.path.basename(out)}")
            except Exception as e:
                messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    StegoApp().mainloop()
