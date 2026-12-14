
import tkinter as tk
from tkinter import filedialog, messagebox
import re
import os

# Main Window
root = tk.Tk()
root.title("Email Extractor Pro")
root.geometry("850x600")
root.configure(bg="#f1f5f9")
root.minsize(700, 500)

emails = []

# Extract Emails
def extract_emails():

    global emails

    file_path = filedialog.askopenfilename(
        title="Select Text File",
        filetypes=[("Text Files", "*.txt")]
    )

    if not file_path:
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

        found = re.findall(pattern, content)

        # Remove duplicate emails
        emails = list(dict.fromkeys(
            email.lower() for email in found
        ))

        display_emails(emails)

        count_label.config(
            text=f"Total Unique Emails: {len(emails)}"
        )

        status_label.config(
            text="Email extraction completed successfully!"
        )

        messagebox.showinfo(
            "Success",
            f"{len(emails)} unique emails extracted!"
        )

    except (OSError, UnicodeError) as error:
        messagebox.showerror("File Error", str(error))


# Display Emails
def display_emails(data):

    result_box.delete("1.0", tk.END)

    for number, email in enumerate(data, start=1):
        result_box.insert(
            tk.END,
            f"{number}.  {email}\n"
        )


# Search Email
def search_email():

    keyword = search_entry.get().strip().lower()

    if not keyword:
        display_emails(emails)
        return

    filtered = [
        email for email in emails
        if keyword in email
    ]

    display_emails(filtered)

    status_label.config(
        text=f"{len(filtered)} matching emails found."
    )


# Export Emails
def export_emails():

    if not emails:
        messagebox.showwarning(
            "Warning", "Extract emails first!"
        )
        return

    save_path = filedialog.asksaveasfilename(
        title="Save Extracted Emails",
        defaultextension=".txt",
        initialfile="extracted_emails.txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if not save_path:
        return

    try:
        with open(save_path, "w", encoding="utf-8") as file:
            for email in emails:
                file.write(email + "\n")

        status_label.config(
            text="Emails exported successfully!"
        )

        messagebox.showinfo(
            "Export Complete",
            f"Emails saved successfully!\n{save_path}"
        )

    except OSError as error:
        messagebox.showerror("Save Error", str(error))


# Clear Results
def clear_results():

    global emails

    emails = []
    result_box.delete("1.0", tk.END)
    search_entry.delete(0, tk.END)

    count_label.config(text="Total Unique Emails: 0")
    status_label.config(text="Ready to extract emails.")


# Header
header = tk.Frame(root, bg="#1e40af", height=100)
header.pack(fill="x")

tk.Label(
    header,
    text="EMAIL EXTRACTOR PRO",
    font=("Arial", 24, "bold"),
    bg="#1e40af",
    fg="white"
).pack(pady=(18, 5))

tk.Label(
    header,
    text="Smart Email Extraction & Management Tool",
    font=("Arial", 11),
    bg="#1e40af",
    fg="#dbeafe"
).pack()

# Main Container
main = tk.Frame(root, bg="#f1f5f9")
main.pack(fill="both", expand=True, padx=25, pady=20)

tk.Label(
    main,
    text="Extract Emails from Text Files",
    font=("Arial", 17, "bold"),
    bg="#f1f5f9",
    fg="#1e293b"
).pack(anchor="w")

tk.Label(
    main,
    text="Select a TXT file to find and collect unique email addresses.",
    font=("Arial", 10),
    bg="#f1f5f9",
    fg="#64748b"
).pack(anchor="w", pady=5)

# Buttons
button_frame = tk.Frame(main, bg="#f1f5f9")
button_frame.pack(fill="x", pady=15)

def create_button(text, command, color):
    return tk.Button(
        button_frame,
        text=text,
        command=command,
        bg=color,
        fg="white",
        font=("Arial", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=11
    )

create_button(
    "📂 Browse & Extract",
    extract_emails,
    "#2563eb"
).pack(side="left", padx=4)

create_button(
    "💾 Export TXT",
    export_emails,
    "#059669"
).pack(side="left", padx=4)

create_button(
    "🗑 Clear",
    clear_results,
    "#dc2626"
).pack(side="left", padx=4)


# Search
search_frame = tk.Frame(main, bg="#f1f5f9")
search_frame.pack(fill="x", pady=8)

search_entry = tk.Entry(
    search_frame,
    font=("Arial", 11),
    relief="solid",
    bd=1
)
search_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=9
)

search_button = tk.Button(
    search_frame,
    text="Search",
    command=search_email,
    bg="#475569",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=11
)
search_button.pack(side="right", padx=5)

# Counter
count_label = tk.Label(
    main,
    text="Total Unique Emails: 0",
    font=("Arial", 13, "bold"),
    bg="#dbeafe",
    fg="#1e40af",
    padx=12,
    pady=10
)
count_label.pack(fill="x", pady=10)

# Results
tk.Label(
    main,
    text="Extracted Email Addresses",
    font=("Arial", 12, "bold"),
    bg="#f1f5f9",
    fg="#1e293b"
).pack(anchor="w", pady=5)

result_box = tk.Text(
    main,
    font=("Consolas", 11),
    bg="white",
    fg="#334155",
    height=12,
    relief="solid",
    bd=1
)
result_box.pack(fill="both", expand=True)

# Status
status_label = tk.Label(
    root,
    text="Ready to extract emails.",
    bg="#e2e8f0",
    fg="#334155",
    anchor="w",
    padx=15,
    pady=10
)
status_label.pack(fill="x", side="bottom")

# Run Application
root.mainloop()
