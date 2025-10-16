import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# ===================== ADMIN LOGIN DETAILS =====================
ADMIN_CREDENTIALS = {
    "admin": "12345",
    "zahid": "786"
}

# ===================== SUBJECTS AND MARKS =====================
MAX_MARKS = {
    "11": {
        "Computer": {"Eng": 75, "Urd": 75, "Math": 75, "Phy": 75, "Comp": 75, "Isl": 50, "Pak": 50},
        "Science": {"Eng": 75, "Urd": 75, "Math": 75, "Bio": 75, "Chem": 75, "Isl": 50, "Pak": 50},
        "Engineering": {"Eng": 75, "Urd": 75, "Math": 75, "Phy": 75, "Chem": 75, "Isl": 50, "Pak": 50},
        "Arts": {"Eng": 75, "Urd": 75, "Pak": 75, "Soc": 75, "Isl": 50, "IslEd": 50},
        "Biology": {"Eng": 75, "Urd": 75, "Bio": 75, "Chem": 75, "Phy": 75, "Isl": 50, "Pak": 50}
    },
    "12": {
        "Computer": {"Eng": 75, "Urd": 75, "Math": 75, "Phy": 75, "Comp": 75, "Isl": 50, "Pak": 50},
        "Science": {"Eng": 75, "Urd": 75, "Math": 75, "Bio": 75, "Chem": 75, "Isl": 50, "Pak": 50},
        "Engineering": {"Eng": 75, "Urd": 75, "Math": 75, "Phy": 75, "Chem": 75, "Isl": 50, "Pak": 50},
        "Arts": {"Eng": 75, "Urd": 75, "Pak": 75, "Soc": 75, "Isl": 50, "IslEd": 50},
        "Biology": {"Eng": 75, "Urd": 75, "Bio": 75, "Chem": 75, "Phy": 75, "Isl": 50, "Pak": 50}
    }
}

# ===================== FUNCTIONS =====================
def calculate_grade(percentage):
    if percentage >= 80:
        return "A+"
    elif percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "Fail"


def show_subjects(event=None):
    for widget in subject_frame.winfo_children():
        widget.destroy()

    class_section = class_section_var.get()
    group = group_var.get()

    if not class_section or not group:
        return

    student_class = class_section.split("-")[0]
    subjects = MAX_MARKS.get(student_class, {}).get(group, {})

    tk.Label(subject_frame, text="Subject", width=20, font=("Arial", 11, "bold"), bg="#dfe6e9").grid(row=0, column=0)
    tk.Label(subject_frame, text="Max Marks", width=12, font=("Arial", 11, "bold"), bg="#dfe6e9").grid(row=0, column=1)
    tk.Label(subject_frame, text="Obtained", width=15, font=("Arial", 11, "bold"), bg="#dfe6e9").grid(row=0, column=2)

    subject_entries.clear()

    for i, (sub, maxm) in enumerate(subjects.items(), start=1):
        tk.Label(subject_frame, text=sub, width=20, bg="white").grid(row=i, column=0)
        tk.Label(subject_frame, text=maxm, width=12, bg="white").grid(row=i, column=1)
        entry = tk.Entry(subject_frame, width=10)
        entry.grid(row=i, column=2)
        subject_entries[sub] = (entry, maxm)


def show_result():
    name = name_var.get().strip()
    class_section = class_section_var.get()
    group = group_var.get()

    if not name or not class_section or not group:
        messagebox.showerror("Error", "Please fill all details (Name, Class-Section, Group).")
        return

    student_class, section = class_section.split("-")

    total = 0
    max_total = 0
    marks = {}

    for subject, (entry, maxm) in subject_entries.items():
        try:
            mark = int(entry.get())
            if 0 <= mark <= maxm:
                marks[subject] = mark
                total += mark
                max_total += maxm
            else:
                messagebox.showerror("Invalid Marks", f"{subject}: 0 - {maxm}")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", f"Enter valid marks for {subject}")
            return

    percentage = (total / max_total) * 100
    grade = calculate_grade(percentage)

    save_result(name, student_class, section, group, marks, total, max_total, percentage, grade)
    display_result(name, student_class, section, group, total, max_total, percentage, grade)


def display_result(name, student_class, section, group, total, max_total, percentage, grade):
    for widget in result_frame.winfo_children():
        widget.destroy()

    tk.Label(result_frame, text="AL HIJRAH SCHOOL AND COLLEGE", font=("Arial", 15, "bold"), bg="#ecf0f1").pack(pady=5)
    tk.Label(result_frame, text="Student Result Summary", font=("Arial", 12, "italic"), bg="#ecf0f1").pack(pady=5)

    tk.Label(result_frame, text=f"Name: {name}", bg="#ecf0f1", font=("Arial", 11)).pack()
    tk.Label(result_frame, text=f"Class: {student_class}   Section: {section}   Group: {group}", bg="#ecf0f1", font=("Arial", 11)).pack(pady=5)

    table_frame = tk.Frame(result_frame, bg="white", bd=2, relief="solid")
    table_frame.pack(pady=5)

    tk.Label(table_frame, text="Subject", width=18, bg="#dfe6e9", font=("Arial", 10, "bold"), bd=1, relief="solid").grid(row=0, column=0)
    tk.Label(table_frame, text="Obtained Marks", width=15, bg="#dfe6e9", font=("Arial", 10, "bold"), bd=1, relief="solid").grid(row=0, column=1)
    tk.Label(table_frame, text="Max Marks", width=15, bg="#dfe6e9", font=("Arial", 10, "bold"), bd=1, relief="solid").grid(row=0, column=2)

    row = 1
    for subject, (entry, maxm) in subject_entries.items():
        try:
            mark = int(entry.get())
        except:
            mark = 0
        tk.Label(table_frame, text=subject, width=18, bg="white", bd=1, relief="solid").grid(row=row, column=0)
        tk.Label(table_frame, text=mark, width=15, bg="white", bd=1, relief="solid").grid(row=row, column=1)
        tk.Label(table_frame, text=maxm, width=15, bg="white", bd=1, relief="solid").grid(row=row, column=2)
        row += 1

    tk.Label(result_frame, text=f"Total Marks: {total} / {max_total}", bg="#ecf0f1", font=("Arial", 11, "bold")).pack(pady=2)
    tk.Label(result_frame, text=f"Percentage: {percentage:.2f}%", bg="#ecf0f1", font=("Arial", 11, "bold")).pack(pady=2)
    tk.Label(result_frame, text=f"Grade: {grade}", bg="#ecf0f1", fg="blue", font=("Arial", 12, "bold")).pack(pady=5)

    tk.Button(result_frame, text="Print Result", command=lambda: print_result_window(name, student_class, section, group, total, max_total, percentage, grade), bg="#0984e3", fg="white", width=15).pack(pady=10)


def print_result_window(name, student_class, section, group, total, max_total, percentage, grade):
    print_win = tk.Toplevel(root)
    print_win.title("Print Result")
    print_win.geometry("400x500")
    print_win.config(bg="white")

    tk.Label(print_win, text="AL HIJRAH SCHOOL AND COLLEGE", font=("Arial", 14, "bold"), bg="white").pack(pady=10)
    tk.Label(print_win, text="STUDENT RESULT SHEET", font=("Arial", 11, "bold"), bg="white").pack(pady=5)

    tk.Label(print_win, text=f"Name: {name}", bg="white").pack()
    tk.Label(print_win, text=f"Class: {student_class} | Section: {section}", bg="white").pack()
    tk.Label(print_win, text=f"Group: {group}", bg="white").pack(pady=5)

    frame = tk.Frame(print_win, bg="white")
    frame.pack(pady=10)

    tk.Label(frame, text="Subject", width=15, font=("Arial", 10, "bold"), bg="white").grid(row=0, column=0)
    tk.Label(frame, text="Marks", width=10, font=("Arial", 10, "bold"), bg="white").grid(row=0, column=1)

    for i, (subject, (entry, maxm)) in enumerate(subject_entries.items(), start=1):
        try:
            mark = int(entry.get())
        except:
            mark = "-"
        tk.Label(frame, text=subject, bg="white").grid(row=i, column=0)
        tk.Label(frame, text=f"{mark}/{maxm}", bg="white").grid(row=i, column=1)

    tk.Label(print_win, text=f"Total: {total}/{max_total}", bg="white", font=("Arial", 10, "bold")).pack(pady=5)
    tk.Label(print_win, text=f"Percentage: {percentage:.2f}%", bg="white", font=("Arial", 10, "bold")).pack()
    tk.Label(print_win, text=f"Grade: {grade}", bg="white", font=("Arial", 10, "bold"), fg="blue").pack(pady=5)

    tk.Label(print_win, text="(Press Ctrl+P to print this window)", bg="white", fg="gray").pack(pady=10)


def save_result(name, student_class, section, group, marks, total, max_total, percentage, grade):
    file_exists = os.path.exists("results.csv")
    fieldnames = ["Name", "Class", "Section", "Group", "Total", "Max Total", "Percentage", "Grade"] + list(marks.keys())

    with open("results.csv", "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        data = {"Name": name, "Class": student_class, "Section": section, "Group": group,
                "Total": total, "Max Total": max_total, "Percentage": f"{percentage:.2f}", "Grade": grade}
        data.update(marks)
        writer.writerow(data)

    messagebox.showinfo("Saved", f"Result for {name} saved successfully!")


def view_all_results():
    if not os.path.exists("results.csv"):
        messagebox.showerror("Error", "No results found!")
        return

    view_win = tk.Toplevel(root)
    view_win.title("All Stored Results")
    view_win.geometry("950x500")
    view_win.config(bg="#ecf0f1")

    tk.Label(view_win, text="All Student Results", font=("Arial", 16, "bold"), bg="#ecf0f1").pack(pady=10)

    # Search Feature
    search_frame = tk.Frame(view_win, bg="#ecf0f1")
    search_frame.pack(pady=5)
    tk.Label(search_frame, text="Search by Name:", bg="#ecf0f1").pack(side="left", padx=5)
    search_entry = tk.Entry(search_frame, width=25)
    search_entry.pack(side="left", padx=5)
    tk.Button(search_frame, text="Search", command=lambda: search_student(tree, search_entry.get()), bg="#0984e3", fg="white").pack(side="left")

    frame = tk.Frame(view_win)
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    tree = ttk.Treeview(frame, show="headings")
    tree.pack(side="left", fill="both", expand=True)

    scroll_y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    scroll_y.pack(side="right", fill="y")
    tree.configure(yscroll=scroll_y.set)

    with open("results.csv", newline="") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames
        tree["columns"] = columns

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=90, anchor="center")

        for i, row in enumerate(reader):
            tag = "even" if i % 2 == 0 else "odd"
            tree.insert("", "end", values=list(row.values()), tags=(tag,))

    tree.tag_configure("even", background="white")
    tree.tag_configure("odd", background="#f1f2f6")


def search_student(tree, search_name):
    for item in tree.get_children():
        tree.delete(item)
    if not search_name:
        messagebox.showwarning("Empty Search", "Enter a name to search.")
        return

    with open("results.csv", newline="") as f:
        reader = csv.DictReader(f)
        results = [row for row in reader if search_name.lower() in row["Name"].lower()]

    if not results:
        messagebox.showinfo("No Match", "No student found with that name.")
        return

    for i, row in enumerate(results):
        tag = "even" if i % 2 == 0 else "odd"
        tree.insert("", "end", values=list(row.values()), tags=(tag,))


# ===================== LOGIN SCREEN =====================
def login_screen():
    login = tk.Toplevel()
    login.title("Admin Login")
    login.geometry("350x220")
    login.config(bg="#ecf0f1")
    login.resizable(False, False)

    tk.Label(login, text="Admin Login", font=("Arial", 16, "bold"), bg="#ecf0f1").pack(pady=10)

    tk.Label(login, text="Username:", bg="#ecf0f1").pack(pady=5)
    user_entry = tk.Entry(login, width=25)
    user_entry.pack()

    tk.Label(login, text="Password:", bg="#ecf0f1").pack(pady=5)
    pass_entry = tk.Entry(login, show="*", width=25)
    pass_entry.pack()

    def verify_login():
        username = user_entry.get().strip()
        password = pass_entry.get().strip()
        if username in ADMIN_CREDENTIALS and ADMIN_CREDENTIALS[username] == password:
            messagebox.showinfo("Login Success", f"Welcome, {username}!")
            login.destroy()
            build_main_ui()
        else:
            messagebox.showerror("Access Denied", "Invalid username or password!")

    tk.Button(login, text="Login", command=verify_login, bg="#27ae60", fg="white", width=15).pack(pady=15)
    tk.Button(login, text="Exit", command=root.destroy, bg="#d63031", fg="white", width=15).pack()


# ===================== MAIN INTERFACE =====================
def build_main_ui():
    global subject_frame, result_frame, subject_entries
    for widget in root.winfo_children():
        widget.destroy()

    root.geometry("800x700")
    root.config(bg="#ecf0f1")

    tk.Label(root, text="AL HIJRAH SCHOOL AND COLLEGE", font=("Arial", 18, "bold"), bg="#ecf0f1").pack(pady=10)
    tk.Label(root, text="Result Management System", font=("Arial", 13, "italic"), bg="#ecf0f1").pack(pady=5)

    info_frame = tk.Frame(root, bg="#ecf0f1")
    info_frame.pack(pady=10)

    tk.Label(info_frame, text="Name:", bg="#ecf0f1").grid(row=0, column=0, padx=5, pady=5)
    tk.Entry(info_frame, textvariable=name_var, width=25).grid(row=0, column=1, padx=5, pady=5)

    tk.Label(info_frame, text="Class & Section:", bg="#ecf0f1").grid(row=0, column=2, padx=5, pady=5)
    class_section_combo = ttk.Combobox(
        info_frame, textvariable=class_section_var,
        values=["11-A", "11-B", "12-A", "12-B"], state="readonly", width=12
    )
    class_section_combo.grid(row=0, column=3, padx=5, pady=5)
    class_section_combo.bind("<<ComboboxSelected>>", show_subjects)

    tk.Label(info_frame, text="Group:", bg="#ecf0f1").grid(row=1, column=0, padx=5, pady=5)
    group_combo = ttk.Combobox(
        info_frame, textvariable=group_var,
        values=["Computer", "Science", "Engineering", "Arts", "Biology"],
        state="readonly", width=12
    )
    group_combo.grid(row=1, column=1, padx=5, pady=5)
    group_combo.bind("<<ComboboxSelected>>", show_subjects)

    tk.Button(info_frame, text="Show Subjects", command=show_subjects, bg="#0984e3", fg="white", width=15).grid(row=1, column=3, padx=5, pady=5)

    subject_frame = tk.Frame(root, bg="#ecf0f1")
    subject_frame.pack(pady=10)

    tk.Button(root, text="Generate Result", command=show_result, bg="#27ae60", fg="white", width=18).pack(pady=10)
    tk.Button(root, text="View All Results", command=view_all_results, bg="#6c5ce7", fg="white", width=18).pack(pady=5)
    tk.Button(root, text="Logout", command=lambda: [root.destroy(), main()], bg="#d63031", fg="white", width=18).pack(pady=5)

    result_frame = tk.Frame(root, bg="#ecf0f1")
    result_frame.pack(pady=10, fill="both", expand=True)


# ===================== MAIN EXECUTION =====================
def main():
    global root, name_var, class_section_var, group_var, subject_entries
    root = tk.Tk()
    root.title("Result Management System")
    root.geometry("400x300")
    root.config(bg="#ecf0f1")

    name_var = tk.StringVar()
    class_section_var = tk.StringVar()
    group_var = tk.StringVar()
    subject_entries = {}

    login_screen()
    root.mainloop()


if __name__ == "__main__":
    main()
