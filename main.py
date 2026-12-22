import calendar
from datetime import date
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
from database import init_db
from login import login_screen
from contacts import add_contact, get_contacts, delete_contact
from meetings import add_meeting, get_meetings, delete_meeting, check_reminders


def open_dashboard():
    root = tk.Tk()
    root.title("Contact Meeting Scheduler")
    root.geometry("850x500")
    tabs = ttk.Notebook(root)
    tabs.pack(fill="both", expand=True, padx=12, pady=12)
    contacts_tab = ttk.Frame(tabs, padding=10)
    meetings_tab = ttk.Frame(tabs, padding=10)
    calendar_tab = ttk.Frame(tabs, padding=10)
    for pane, title in ((contacts_tab, "Contacts"), (meetings_tab, "Meetings"),
                        (calendar_tab, "Calendar")):
        tabs.add(pane, text=title)

    def make_table(parent, columns):
        table = ttk.Treeview(parent, columns=columns, show="headings", selectmode="browse")
        for column in columns:
            table.heading(column, text=column)
            table.column(column, width=130)
        table.pack(fill="both", expand=True)
        return table

    contacts_table = make_table(contacts_tab, ("ID", "Name", "Phone", "Email", "Address"))
    contacts_buttons = ttk.Frame(contacts_tab)
    contacts_buttons.pack(fill="x", pady=8)
    meetings_table = make_table(meetings_tab, ("ID", "Title", "Contact", "Date", "Time"))
    meetings_buttons = ttk.Frame(meetings_tab)
    meetings_buttons.pack(fill="x", pady=8)
    calendar_header = ttk.Frame(calendar_tab)
    calendar_header.pack(fill="x")
    calendar_view = tk.Text(calendar_tab, font=("Courier New", 11), height=15, wrap="word")
    calendar_view.pack(fill="both", expand=True, pady=8)
    month = [date.today().year, date.today().month]
    month_label = ttk.Label(calendar_header)

    def refresh_calendar():
        year, number = month
        month_label.config(text=f"{calendar.month_name[number]} {year}")
        content = calendar.month(year, number)
        content += "\nMeetings\n"
        prefix = f"{year:04d}-{number:02d}-"
        for _, title, contact, day, time in get_meetings():
            if day.startswith(prefix):
                content += f"{day} {time}  {title} ({contact})\n"
        calendar_view.config(state="normal")
        calendar_view.delete("1.0", "end")
        calendar_view.insert("1.0", content)
        calendar_view.config(state="disabled")

    def shift_month(offset):
        total = month[0] * 12 + month[1] - 1 + offset
        month[:] = [total // 12, total % 12 + 1]
        refresh_calendar()

    ttk.Button(calendar_header, text="Previous", command=lambda: shift_month(-1)).pack(side="left")
    month_label.pack(side="left", padx=20)
    ttk.Button(calendar_header, text="Next", command=lambda: shift_month(1)).pack(side="left")

    def refresh():
        for table, rows in ((contacts_table, get_contacts()), (meetings_table, get_meetings())):
            table.delete(*table.get_children())
            for row in rows:
                table.insert("", "end", iid=str(row[0]), values=row)
        refresh_calendar()

    def ask(label):
        return simpledialog.askstring("Contact Meeting Scheduler", label, parent=root)

    def new_contact():
        values = []
        for label in ("Name", "Phone", "Email", "Address"):
            value = ask(label)
            if value is None:
                return
            values.append(value)
        try:
            add_contact(*values)
            refresh()
        except ValueError as error:
            messagebox.showerror("Contact", str(error), parent=root)

    def new_meeting():
        if not get_contacts():
            messagebox.showinfo("Meetings", "Add a contact first.", parent=root)
            return
        title = ask("Meeting title")
        if title is None:
            return
        contact_id = simpledialog.askinteger("Meeting", "Contact ID (see Contacts tab)",
                                             parent=root, minvalue=1)
        if contact_id is None:
            return
        if contact_id not in {row[0] for row in get_contacts()}:
            messagebox.showerror("Meeting", "Contact ID not found.", parent=root)
            return
        day = ask("Date (YYYY-MM-DD)")
        if day is None:
            return
        time = ask("Time (HH:MM, 24-hour)")
        if time is None:
            return
        try:
            add_meeting(title, contact_id, day, time)
            refresh()
        except ValueError as error:
            messagebox.showerror("Meeting", str(error), parent=root)

    def remove(table, operation, label):
        selected = table.selection()
        if selected and messagebox.askyesno("Confirm", f"Delete selected {label}?", parent=root):
            operation(int(selected[0]))
            refresh()

    ttk.Button(contacts_buttons, text="Add contact", command=new_contact).pack(side="left")
    ttk.Button(contacts_buttons, text="Delete contact",
               command=lambda: remove(contacts_table, delete_contact, "contact and its meetings")).pack(side="left", padx=8)
    ttk.Button(meetings_buttons, text="Add meeting", command=new_meeting).pack(side="left")
    ttk.Button(meetings_buttons, text="Delete meeting",
               command=lambda: remove(meetings_table, delete_meeting, "meeting")).pack(side="left", padx=8)

    def poll_reminders():
        check_reminders()
        root.after(60000, poll_reminders)

    refresh()
    root.after(1000, poll_reminders)
    root.mainloop()


if __name__ == "__main__":
    init_db()
    login_screen()

