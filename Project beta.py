import random
import pandas as pd
import tkinter as tk
from tkinter import messagebox, filedialog
from openpyxl import Workbook

# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()
root.title("Automatic Group Maker")
root.geometry("700x700")

students_data = {}
groups_data = []
topics = []

# ---------------- FUNCTIONS ---------------- #

def generate_groups():
    global groups_data, topics

    output_text.delete("1.0", tk.END)

    try:
        total_students = int(entry_students.get())
        group_size = int(entry_group_size.get())

        students = list(range(1, total_students + 1))

        students_data.clear()

        # Student names
        if names_var.get() == 1:
            names = text_names.get("1.0", tk.END).strip().split("\n")

            if len(names) != total_students:
                messagebox.showerror(
                    "Error",
                    "Number of names must match total students"
                )
                return

            for roll in students:
                students_data[roll] = names[roll - 1]

        else:
            for roll in students:
                students_data[roll] = f"Student_{roll}"

        # Topics
        topics = []

        if topics_var.get() == 1:
            topics = text_topics.get("1.0", tk.END).strip().split("\n")
            topics = [t for t in topics if t.strip() != ""]

        # Shuffle students
        random.shuffle(students)

        # Create groups
        groups = []

        for i in range(0, total_students, group_size):
            group = students[i:i + group_size]
            groups.append(group)

        # Balance groups
        if len(groups) > 1 and len(groups[-1]) == 1:
            extra_student = groups[-1][0]
            groups[-2].append(extra_student)
            groups.pop()

        groups_data = []

        # Display Output
        output_text.insert(tk.END, "\n===== GROUPS =====\n\n")

        for i, group in enumerate(groups):

            output_text.insert(tk.END, f"Group {i + 1}\n")

            topic_name = ""

            if len(topics) > 0:
                topic_name = topics[i % len(topics)]
                output_text.insert(
                    tk.END,
                    f"Assigned Topic: {topic_name}\n"
                )

            for roll in group:
                name = students_data[roll]

                output_text.insert(
                    tk.END,
                    f"Roll No {roll} - {name}\n"
                )

                groups_data.append([
                    f"Group {i + 1}",
                    roll,
                    name,
                    topic_name
                ])

            output_text.insert(tk.END, "\n")

    except:
        messagebox.showerror("Error", "Enter valid inputs")


def export_excel():

    if len(groups_data) == 0:
        messagebox.showwarning(
            "Warning",
            "Generate groups first"
        )
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel File", "*.xlsx")]
    )

    if file_path:

        df = pd.DataFrame(
            groups_data,
            columns=["Group", "Roll No", "Student Name", "Topic"]
        )

        df.to_excel(file_path, index=False)

        messagebox.showinfo(
            "Success",
            "Excel file saved successfully"
        )

# ---------------- UI ---------------- #

title = tk.Label(
    root,
    text="AUTOMATIC GROUP MAKER",
    font=("Arial", 18, "bold")
)

title.pack(pady=10)

# Total students

tk.Label(root, text="Total Students").pack()

entry_students = tk.Entry(root)
entry_students.pack()

# Group size

tk.Label(root, text="Members Per Group").pack()

entry_group_size = tk.Entry(root)
entry_group_size.pack()

# Student names option

names_var = tk.IntVar()

tk.Checkbutton(
    root,
    text="Enter Student Names",
    variable=names_var
).pack(pady=5)

text_names = tk.Text(root, height=8, width=40)
text_names.pack()

tk.Label(
    root,
    text="Enter one student name per line"
).pack()

# Topics option

topics_var = tk.IntVar()

tk.Checkbutton(
    root,
    text="Enter Topics",
    variable=topics_var
).pack(pady=5)

text_topics = tk.Text(root, height=5, width=40)
text_topics.pack()

tk.Label(
    root,
    text="Enter one topic per line"
).pack()

# Buttons

btn_generate = tk.Button(
    root,
    text="Generate Groups",
    command=generate_groups,
    bg="lightgreen",
    font=("Arial", 12, "bold")
)

btn_generate.pack(pady=10)

btn_export = tk.Button(
    root,
    text="Download Excel",
    command=export_excel,
    bg="lightblue",
    font=("Arial", 12, "bold")
)

btn_export.pack(pady=5)

# Output area

output_text = tk.Text(root, height=18, width=70)
output_text.pack(pady=10)

# Run app

root.mainloop()