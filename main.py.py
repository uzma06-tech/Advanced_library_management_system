import tkinter as tk
from tkinter import messagebox
import json
import os
from datetime import datetime

FILE_NAME = "library_data.json"


# ---------- DATA ----------
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(library, file, indent=4)


library = load_data()


# ---------- FUNCTIONS ----------
def add_book():
    book_id = entry_id.get()
    title = entry_title.get()
    author = entry_author.get()

    if not book_id or not title or not author:
        messagebox.showerror("Error", "All fields are required")
        return

    for book in library:
        if book["id"] == book_id:
            messagebox.showerror("Error", "Book ID already exists")
            return

    library.append({
        "id": book_id,
        "title": title,
        "author": author,
        "available": True,
        "issued_to": "",
        "issue_date": ""
    })

    save_data()
    messagebox.showinfo("Success", "Book added successfully")
    clear_fields()
    view_books()


def view_books():
    text_box.delete("1.0", tk.END)

    if not library:
        text_box.insert(tk.END, "No books available\n")
        return

    for book in library:
        status = "Available" if book["available"] else f"Issued to {book['issued_to']}"

        text_box.insert(tk.END, f"ID: {book['id']}\n")
        text_box.insert(tk.END, f"Title: {book['title']}\n")
        text_box.insert(tk.END, f"Author: {book['author']}\n")
        text_box.insert(tk.END, f"Status: {status}\n")

        if book["issue_date"]:
            text_box.insert(tk.END, f"Issue Date: {book['issue_date']}\n")

        text_box.insert(tk.END, "----------------------\n")


def issue_book():
    book_id = entry_id.get()
    student = entry_student.get()

    if not book_id or not student:
        messagebox.showerror("Error", "Enter Book ID and Student Name")
        return

    for book in library:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                book["issued_to"] = student
                book["issue_date"] = datetime.now().strftime("%d-%m-%Y")
                save_data()
                messagebox.showinfo("Success", "Book issued")
                view_books()
                return
            else:
                messagebox.showerror("Error", "Book already issued")
                return

    messagebox.showerror("Error", "Book not found")


def return_book():
    book_id = entry_id.get()

    for book in library:
        if book["id"] == book_id:
            if not book["available"]:
                book["available"] = True
                book["issued_to"] = ""
                book["issue_date"] = ""
                save_data()
                messagebox.showinfo("Success", "Book returned")
                view_books()
                return
            else:
                messagebox.showerror("Error", "Book was not issued")
                return

    messagebox.showerror("Error", "Book not found")


def search_book():
    keyword = entry_search.get().lower()
    text_box.delete("1.0", tk.END)

    found = False

    for book in library:
        if (keyword in book["id"].lower() or
                keyword in book["title"].lower() or
                keyword in book["author"].lower()):

            status = "Available" if book["available"] else f"Issued to {book['issued_to']}"

            text_box.insert(tk.END, f"ID: {book['id']}\n")
            text_box.insert(tk.END, f"Title: {book['title']}\n")
            text_box.insert(tk.END, f"Author: {book['author']}\n")
            text_box.insert(tk.END, f"Status: {status}\n")

            if book["issue_date"]:
                text_box.insert(tk.END, f"Issue Date: {book['issue_date']}\n")

            text_box.insert(tk.END, "----------------------\n")
            found = True

    if not found:
        messagebox.showerror("Error", "No matching book found")


def delete_book():
    book_id = entry_id.get()

    for book in library:
        if book["id"] == book_id:
            library.remove(book)
            save_data()
            messagebox.showinfo("Success", "Book deleted")
            view_books()
            return

    messagebox.showerror("Error", "Book not found")


def clear_fields():
    entry_id.delete(0, tk.END)
    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)
    entry_student.delete(0, tk.END)
    entry_search.delete(0, tk.END)


# ---------- UI ----------
root = tk.Tk()
root.title("Advanced Library Management System")
root.geometry("750x750")


# Labels
tk.Label(root, text="Book ID").pack()
entry_id = tk.Entry(root, width=40)
entry_id.pack()

tk.Label(root, text="Title").pack()
entry_title = tk.Entry(root, width=40)
entry_title.pack()

tk.Label(root, text="Author").pack()
entry_author = tk.Entry(root, width=40)
entry_author.pack()

tk.Label(root, text="Student Name (For Issue)").pack()
entry_student = tk.Entry(root, width=40)
entry_student.pack()

tk.Label(root, text="Search (ID / Title / Author)").pack()
entry_search = tk.Entry(root, width=40)
entry_search.pack()


# Buttons
tk.Button(root, text="Add Book", width=20, command=add_book).pack(pady=3)
tk.Button(root, text="View Books", width=20, command=view_books).pack(pady=3)
tk.Button(root, text="Issue Book", width=20, command=issue_book).pack(pady=3)
tk.Button(root, text="Return Book", width=20, command=return_book).pack(pady=3)
tk.Button(root, text="Search Book", width=20, command=search_book).pack(pady=3)
tk.Button(root, text="Delete Book", width=20, command=delete_book).pack(pady=3)
tk.Button(root, text="Clear Fields", width=20, command=clear_fields).pack(pady=3)


# Text Box + Scrollbar
frame = tk.Frame(root)
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

text_box = tk.Text(frame, height=20, width=85, yscrollcommand=scrollbar.set)
text_box.pack(side=tk.LEFT)

scrollbar.config(command=text_box.yview)


root.mainloop()
