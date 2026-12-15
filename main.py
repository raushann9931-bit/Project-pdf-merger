import tkinter as tk # built-in GUI library hai.to install it(Graphical User Interface), tkinter as tk likhne ka matlab hai ki tkinter module ko tk ke naam se refer karenge,short form me tk likh sakte hai
from tkinter import filedialog, messagebox, ttk #Modern-looking Tkinter widgets ke liye.

from pypdf import PdfWriter


class PdfMergerApp:
    def __init__(self, root): #root main window ko reference pass hoga
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("620x430")
        self.root.minsize(500, 350)

        self.pdfs = []
        self.status = tk.StringVar(value="Add two or more PDF files to begin.")
        self._build_ui()

    def _build_ui(self):
        container = ttk.Frame(self.root, padding=16)
        container.pack(fill="both", expand=True)

        ttk.Label(container, text="PDF Merger", font=("TkDefaultFont", 16, "bold")).pack(
            anchor="w"
        )
        ttk.Label(container, text="Choose the files in the order they should be merged.").pack(
            anchor="w", pady=(4, 12)
        )

        content = ttk.Frame(container)
        content.pack(fill="both", expand=True)

        self.file_list = tk.Listbox(content, selectmode=tk.SINGLE, exportselection=False)
        self.file_list.pack(side="left", fill="both", expand=True)
        scrollbar = ttk.Scrollbar(content, orient="vertical", command=self.file_list.yview)
        scrollbar.pack(side="left", fill="y")
        self.file_list.configure(yscrollcommand=scrollbar.set)

        controls = ttk.Frame(content, padding=(12, 0, 0, 0))
        controls.pack(side="left", fill="y")
        ttk.Button(controls, text="Add PDFs", command=self.add_pdfs).pack(fill="x") #buton widget create kiya aur usme text "Add PDFs" diya aur command me self.add_pdfs function call kiya 
        ttk.Button(controls, text="Remove Selected", command=self.remove_selected).pack(
            fill="x", pady=6
        )
        ttk.Button(controls, text="Move Up", command=lambda: self.move_selected(-1)).pack(
            fill="x"
        )
        ttk.Button(controls, text="Move Down", command=lambda: self.move_selected(1)).pack(
            fill="x", pady=6
        )

        bottom = ttk.Frame(container, padding=(0, 12, 0, 0))
        bottom.pack(fill="x")
        ttk.Label(bottom, textvariable=self.status).pack(side="left", fill="x", expand=True)
        ttk.Button(bottom, text="Merge PDFs", command=self.merge_pdfs).pack(side="right")

    def add_pdfs(self):
        selected = filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )
        for path in selected:
            if path not in self.pdfs:
                self.pdfs.append(path)
                self.file_list.insert(tk.END, path) #insert all selecte files
        self._update_status()

    def remove_selected(self):
        selection = self.file_list.curselection()
        if not selection:
            return
        index = selection[0]
        self.file_list.delete(index)
        self.pdfs.pop(index)
        self._update_status()

    def move_selected(self, direction):
        selection = self.file_list.curselection()
        if not selection:
            return
        old_index = selection[0]
        new_index = old_index + direction
        if not 0 <= new_index < len(self.pdfs):
            return
        self.pdfs[old_index], self.pdfs[new_index] = self.pdfs[new_index], self.pdfs[old_index]
        self.file_list.delete(old_index)
        self.file_list.insert(new_index, self.pdfs[new_index])
        self.file_list.selection_set(new_index)

    def merge_pdfs(self):
        if len(self.pdfs) < 2:
            messagebox.showwarning("Not enough files", "Select at least two PDF files.")
            return

        output_path = filedialog.asksaveasfilename(
            title="Save merged PDF",
            defaultextension=".pdf",
            initialfile="merged.pdf",
            filetypes=[("PDF files", "*.pdf")],
        )
        if not output_path:
            return

        try:
            merger = PdfWriter()
            for pdf in self.pdfs:
                merger.append(pdf)
            with open(output_path, "wb") as output_file:
                merger.write(output_file)
            merger.close()
        except Exception as error:
            messagebox.showerror("Merge failed", str(error))
            return

        self.status.set(f"Merged {len(self.pdfs)} files into {output_path}")
        messagebox.showinfo("Merge complete", "The PDF files were merged successfully.")

    def _update_status(self):
        count = len(self.pdfs)
        self.status.set(f"{count} PDF file{'s' if count != 1 else ''} selected.")


if __name__ == "__main__":
    root = tk.Tk()
    PdfMergerApp(root)
    root.mainloop() # run the GUI
