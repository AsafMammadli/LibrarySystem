import tkinter as tk
from tkinter import ttk, messagebox
from library import Library

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("900x600")
        self.lib, self.is_dark = Library(), False
        self.setup_theme()
        self.create_widgets()
        self.refresh_books()
        self.refresh_members()

    def setup_theme(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.apply_theme()

    def apply_theme(self):
        if self.is_dark:
            bg, fg, field_bg, btn_bg = "#4a0000", "#ffffff", "#660000", "#800000"
        else:
            bg, fg, field_bg, btn_bg = "#ffffff", "#8b0000", "#fff0f0", "#d32f2f"

        self.root.configure(bg=bg)
        self.style.configure(".", background=bg, foreground=fg, fieldbackground=field_bg)
        self.style.configure("TButton", background=btn_bg, foreground="#ffffff", borderwidth=1)
        self.style.map("TButton", background=[("active", "#b71c1c")])
        self.style.configure("Treeview", background=field_bg, foreground=fg, fieldbackground=field_bg)
        self.style.configure("Treeview.Heading", background=btn_bg, foreground="#ffffff")
        self.style.configure("TNotebook", background=bg)
        self.style.configure("TNotebook.Tab", background=btn_bg, foreground="#ffffff")
        self.style.map("TNotebook.Tab", background=[("selected", "#8b0000" if not self.is_dark else "#2a0000")])

    def toggle_theme(self):
        target_mode = "Dark Red" if not self.is_dark else "Red & White"
        if messagebox.askyesno("Theme Change", f"Do you want to switch to {target_mode} Mode?"):
            self.is_dark = not self.is_dark
            self.apply_theme()

    def create_widgets(self):
        top_frame = ttk.Frame(self.root)
        top_frame.pack(fill="x", padx=10, pady=5)
        ttk.Button(top_frame, text="Toggle Theme", command=self.toggle_theme).pack(side="right")
        ttk.Label(top_frame, text="Library System", font=("Arial", 16, "bold")).pack(side="left")

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=5)

        for name, setup_fn in [("Books", self.setup_books_tab), ("Members", self.setup_members_tab), ("Borrow / Return", self.setup_borrow_tab)]:
            tab = ttk.Frame(notebook)
            notebook.add(tab, text=name)
            setup_fn(tab)

    def setup_books_tab(self, tab):
        form = ttk.Frame(tab)
        form.pack(fill="x", padx=10, pady=5)
        
        self.b_entries = {}
        fields = [("ID:", "id", 0, 0), ("Title:", "title", 0, 2), ("Author:", "author", 0, 4), ("Year:", "year", 1, 0), ("Category:", "cat", 1, 2)]
        for label, key, r, c in fields:
            ttk.Label(form, text=label).grid(row=r, column=c)
            ent = ttk.Entry(form, width=15 if c != 0 else 10)
            ent.grid(row=r, column=c+1)
            self.b_entries[key] = ent

        ttk.Button(form, text="Add Book", command=self.add_book_ui).grid(row=1, column=4, columnspan=2, sticky="we")

        ctrl = ttk.Frame(tab)
        ctrl.pack(fill="x", padx=10, pady=5)
        self.search_ent = ttk.Entry(ctrl)
        self.search_ent.pack(side="left", padx=5)
        ttk.Button(ctrl, text="Search", command=self.search_books_ui).pack(side="left")

        self.sort_var = tk.StringVar(value="title_az")
        ttk.Combobox(ctrl, textvariable=self.sort_var, values=["title_az", "author_az", "year_asc", "year_desc"], state="readonly", width=12).pack(side="right", padx=5)
        ttk.Button(ctrl, text="Sort", command=self.sort_books_ui).pack(side="right")

        cols = ("ID", "Title", "Author", "Year", "Category", "Status")
        self.book_tree = ttk.Treeview(tab, columns=cols, show="headings")
        for col in cols:
            self.book_tree.heading(col, text=col)
            self.book_tree.column(col, width=100)
        self.book_tree.pack(fill="both", expand=True, padx=10, pady=5)
        ttk.Button(tab, text="Delete Selected Book", command=self.delete_book_ui).pack(pady=5)

    def refresh_books(self, book_list=None):
        self.book_tree.delete(*self.book_tree.get_children())
        target = book_list if book_list is not None else self.lib.books
        for b in target:
            status = "Available" if b.is_available else "Borrowed"
            self.book_tree.insert("", "end", values=(b.book_id, b.title, b.author, b.year, b.category, status))

    def add_book_ui(self):
        try:
            e = self.b_entries
            self.lib.add_book(e["id"].get(), e["title"].get(), e["author"].get(), e["year"].get(), e["cat"].get())
            self.refresh_books()
            messagebox.showinfo("Success", "Book added successfully!")
        except Exception as err:
            messagebox.showerror("Error", str(err))

    def delete_book_ui(self):
        selected = self.book_tree.selection()
        if selected:
            try:
                self.lib.delete_book(self.book_tree.item(selected[0])["values"][0])
                self.refresh_books()
                messagebox.showinfo("Success", "Book deleted!")
            except Exception as err:
                messagebox.showerror("Error", str(err))

    def search_books_ui(self):
        self.refresh_books(self.lib.search_books(self.search_ent.get()))

    def sort_books_ui(self):
        self.refresh_books(self.lib.sort_books(self.sort_var.get()))

    def setup_members_tab(self, tab):
        form = ttk.Frame(tab)
        form.pack(fill="x", padx=10, pady=5)
        
        self.m_entries = {}
        fields = [("ID:", "id", 0, 0), ("Name:", "name", 0, 2), ("Phone:", "phone", 0, 4), ("Email:", "email", 1, 0)]
        for label, key, r, c in fields:
            ttk.Label(form, text=label).grid(row=r, column=c)
            ent = ttk.Entry(form, width=15)
            ent.grid(row=r, column=c+1)
            self.m_entries[key] = ent

        ttk.Button(form, text="Add Member", command=self.add_member_ui).grid(row=1, column=4, columnspan=2, sticky="we")

        cols = ("ID", "Name", "Phone", "Email", "Borrowed")
        self.mem_tree = ttk.Treeview(tab, columns=cols, show="headings")
        for col in cols:
            self.mem_tree.heading(col, text=col)
            self.mem_tree.column(col, width=120)
        self.mem_tree.pack(fill="both", expand=True, padx=10, pady=5)
        ttk.Button(tab, text="Delete Selected Member", command=self.delete_member_ui).pack(pady=5)

    def refresh_members(self):
        self.mem_tree.delete(*self.mem_tree.get_children())
        for m in self.lib.members:
            borrowed_str = ", ".join(m.borrowed_books) if m.borrowed_books else "None"
            self.mem_tree.insert("", "end", values=(m.member_id, m.name, m.phone, m.email, borrowed_str))

    def add_member_ui(self):
        try:
            e = self.m_entries
            self.lib.add_member(e["id"].get(), e["name"].get(), e["phone"].get(), e["email"].get())
            self.refresh_members()
            messagebox.showinfo("Success", "Member added!")
        except Exception as err:
            messagebox.showerror("Error", str(err))

    def delete_member_ui(self):
        selected = self.mem_tree.selection()
        if selected:
            try:
                self.lib.delete_member(self.mem_tree.item(selected[0])["values"][0])
                self.refresh_members()
                messagebox.showinfo("Success", "Member deleted!")
            except Exception as err:
                messagebox.showerror("Error", str(err))

    def setup_borrow_tab(self, tab):
        form = ttk.Frame(tab)
        form.pack(padx=20, pady=20)

        ttk.Label(form, text="Member ID:").grid(row=0, column=0, padx=5, pady=5)
        self.br_mid = ttk.Entry(form)
        self.br_mid.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form, text="Book ID:").grid(row=1, column=0, padx=5, pady=5)
        self.br_bid = ttk.Entry(form)
        self.br_bid.grid(row=1, column=1, padx=5, pady=5)

        ttk.Button(form, text="Borrow Book", command=self.borrow_ui).grid(row=2, column=0, pady=10)
        ttk.Button(form, text="Return Book", command=self.return_ui).grid(row=2, column=1, pady=10)

    def borrow_ui(self):
        try:
            self.lib.borrow_book(self.br_mid.get(), self.br_bid.get())
            self.refresh_books()
            self.refresh_members()
            messagebox.showinfo("Success", "Book borrowed successfully!")
        except Exception as err:
            messagebox.showerror("Error", str(err))

    def return_ui(self):
        try:
            self.lib.return_book(self.br_mid.get(), self.br_bid.get())
            self.refresh_books()
            self.refresh_members()
            messagebox.showinfo("Success", "Book returned successfully!")
        except Exception as err:
            messagebox.showerror("Error", str(err))

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()